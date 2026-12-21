"""Exercise the commit checks against a disposable Git repository."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[2] / ".lefthook/check-commits.py"


class CommitChecks(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        local_vars = subprocess.check_output(
            ["git", "rev-parse", "--local-env-vars"], text=True,
        ).splitlines()
        self.env = {key: value for key, value in os.environ.items() if key not in local_vars}
        self.env.update(
            GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="file",
        )
        self.git("init", "-q", "--template=", "--initial-branch=main")
        self.base = self.commit("historical base message")
        self.git("update-ref", "refs/remotes/origin/main", self.base)

    def git(self, *args):
        return subprocess.check_output(
            ["git", *args], cwd=self.root, text=True, env=self.env,
        ).strip()

    def commit(self, message):
        self.git(
            "-c", "user.email=fixture@example.invalid",
            "-c", "user.name=Fixture",
            "-c", "core.hooksPath=/dev/null",
            "-c", "commit.gpgsign=false",
            "commit", "-q", "--allow-empty", "-m", message,
        )
        return self.git("rev-parse", "HEAD")

    def bare_destination(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        destination = Path(directory.name).as_uri()
        self.git("clone", "--quiet", "--bare", str(self.root), directory.name)
        return destination

    def check(self, *args, stdin=None, hook_environment=False):
        env = self.env
        if hook_environment:
            env = dict(
                env, GIT_DIR=str(self.root / ".git"), GIT_WORK_TREE=str(self.root),
                GIT_INDEX_FILE=str(self.root / ".git/index"),
            )
        return subprocess.run(
            [sys.executable, "-I", str(CHECK), *args],
            cwd=self.root,
            input=stdin,
            capture_output=True,
            env=env,
            text=True,
        )

    def test_message_file_uses_only_the_subject(self):
        message = self.root / "commit message"
        message.write_text("# Git comment\n\nfeat(scope/a-1)!: change behavior\n\nDetails.\n")
        self.assertEqual(self.check("message", str(message)).returncode, 0)
        message.write_text("feat(scope):  extra space\n")
        self.assertEqual(self.check("message", str(message)).returncode, 1)

    def test_manual_range_finds_an_invalid_commit_before_a_valid_commit(self):
        invalid = self.commit("unstructured subject")
        self.commit("fix: valid tip")
        result = self.check("commits", "--base", self.base)
        self.assertEqual(result.returncode, 1)
        self.assertIn(invalid, result.stderr)

    def test_push_checks_non_current_branch_and_skips_deleted_ref(self):
        self.git("branch", "other")
        destination = self.bare_destination()
        self.git("checkout", "-q", "other")
        invalid = self.commit("unstructured subject")
        head = self.commit("fix: valid tip")
        self.git("checkout", "-q", "--detach", self.base)
        zero = "0" * len(head)
        push = f"refs/heads/other {head} refs/heads/other {self.base}\n"
        delete = f"(delete) {zero} refs/heads/stale {invalid}\n"
        result = self.check("push", destination, stdin=delete + push, hook_environment=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn(invalid, result.stderr)
        self.assertEqual(self.check("push", "file:///fixture.git", stdin=delete).returncode, 0)

    def test_new_ref_ignores_stale_tracking_refs(self):
        destination = self.bare_destination()
        self.git("remote", "add", "origin", destination)
        invalid = self.commit("unstructured subject")
        self.git("update-ref", "refs/remotes/origin/deleted", invalid)
        head = self.commit("fix: valid tip")
        push = f"refs/heads/topic {head} refs/heads/topic {'0' * len(head)}\n"
        result = self.check("push", destination, stdin=push)
        self.assertEqual(result.returncode, 1)
        self.assertIn(invalid, result.stderr)

    def test_new_ref_excludes_advertised_legacy_history(self):
        destination = self.bare_destination()
        self.git("remote", "add", "origin", destination)
        head = self.commit("docs: describe fixture")
        push = f"refs/heads/topic {head} refs/heads/topic {'0' * len(head)}\n"
        for remote in (destination, "origin"):
            with self.subTest(remote=remote):
                result = self.check("push", remote, stdin=push)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_update_excludes_legacy_commits_already_on_another_remote_ref(self):
        self.git("branch", "old-topic")
        self.commit("another legacy commit")
        destination = self.bare_destination()
        head = self.commit("fix: conventional update")
        push = f"refs/heads/old-topic {head} refs/heads/old-topic {self.base}\n"
        result = self.check("push", destination, stdin=push)
        self.assertEqual(result.returncode, 0, result.stderr)

        invalid = self.commit("new unstructured subject")
        push = f"refs/heads/old-topic {invalid} refs/heads/old-topic {self.base}\n"
        result = self.check("push", destination, stdin=push)
        self.assertEqual(result.returncode, 1)
        self.assertIn(invalid, result.stderr)

    def test_push_handles_a_missing_tip_of_divergent_remote_history(self):
        self.git("checkout", "-qb", "legacy")
        legacy_subject = "historical subject carried on a remote-only branch"
        legacy = self.commit(legacy_subject)
        self.git("checkout", "-q", "main")
        self.commit("fix: diverge on main")

        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory).as_uri()
            self.git("clone", "--quiet", "--bare", str(self.root), directory)
            tree = self.git("rev-parse", f"{legacy}^{{tree}}")
            remote_only = self.git(
                "--git-dir", directory,
                "-c", "user.email=fixture@example.invalid",
                "-c", "user.name=Fixture",
                "-c", "commit.gpgsign=false",
                "commit-tree", tree, "-p", legacy, "-m", "fix: remote-only change",
            )
            self.git("--git-dir", directory, "update-ref", "refs/heads/legacy", remote_only)
            all_objects = ("cat-file", "--batch-check=%(objectname)", "--batch-all-objects")
            self.assertNotIn(remote_only, self.git(*all_objects).splitlines())

            good = self.commit("docs: valid commit with partial history")
            push = f"refs/heads/topic {good} refs/heads/topic {'0' * len(good)}\n"
            result = self.check("push", destination, stdin=push, hook_environment=True)
            self.assertEqual(result.returncode, 0, result.stderr)

            self.git("checkout", "-q", "legacy")
            head = self.commit("fix: extend the legacy history")
            push = f"refs/heads/topic {head} refs/heads/topic {'0' * len(head)}\n"
            result = self.check("push", destination, stdin=push, hook_environment=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("Could not determine the commit range", result.stderr)
            self.assertIn("Fetch the destination refs and retry", result.stderr)
            self.assertIn(legacy, result.stderr)
            self.assertNotIn("must use a Conventional Commit subject", result.stderr)
            self.assertNotIn(legacy_subject, result.stdout + result.stderr)
            self.assertNotIn(destination, result.stdout + result.stderr)
            self.assertNotIn(remote_only, self.git(*all_objects).splitlines())

    def test_push_reports_unavailable_destination_without_address(self):
        destination = (self.root / "missing.git").as_uri()
        head = self.commit("fix: valid new commit")
        push = f"refs/heads/topic {head} refs/heads/topic {'0' * len(head)}\n"
        result = self.check("push", destination, stdin=push)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Could not read refs at the push destination", result.stderr)
        self.assertNotIn(destination, result.stdout + result.stderr)

    def test_diff_uses_merge_base_for_a_diverged_base(self):
        self.git("checkout", "-qb", "topic")
        (self.root / "topic.txt").write_text("topic whitespace \n")
        self.git("add", "--", "topic.txt")
        self.commit("fix: add whitespace on topic")
        self.git("checkout", "-qb", "other", self.base)
        (self.root / "topic.txt").write_text("topic whitespace \n")
        self.git("add", "--", "topic.txt")
        other = self.commit("fix: add the same whitespace on the other branch")
        self.git("checkout", "-q", "topic")
        result = self.check("diff", "--base", other)
        self.assertEqual(result.returncode, 1)
        self.assertIn("trailing whitespace", result.stdout)

    def test_staged_check_rejects_different_contents_of_the_same_path(self):
        source = self.root / "source.txt"
        source.write_text("staged version\n")
        self.git("add", "--", source.name)
        source.write_text("working version\n")
        result = self.check("staged")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Both staged and unstaged changes", result.stderr)

    def test_staged_check_allows_unstaged_changes_on_another_path(self):
        source = self.root / "source.txt"
        source.write_text("base version\n")
        self.git("add", "--", source.name)
        self.commit("test: track source")
        source.write_text("working version\n")
        staged = self.root / "another.txt"
        staged.write_text("staged version\n")
        self.git("add", "--", staged.name)
        result = self.check("staged")
        self.assertEqual(result.returncode, 0, result.stderr)


    def test_staged_delete_rejects_recreated_untracked_or_ignored_file(self):
        tracked = self.root / "tracked.txt"
        tracked.write_text("base version\n")
        self.git("add", "--", tracked.name)
        self.commit("test: track source")
        self.git("rm", "--", tracked.name)
        tracked.write_text("untracked version\n")
        for ignored in (False, True):
            with self.subTest(ignored=ignored):
                if ignored:
                    (self.root / ".gitignore").write_text(f"{tracked.name}\n")
                result = self.check("staged")
                self.assertEqual(result.returncode, 1)
                self.assertIn("Both staged and unstaged changes", result.stderr)

    def test_staged_file_can_be_replaced_by_a_directory(self):
        path = self.root / "entry"
        path.write_text("base version\n")
        self.git("add", "--", path.name)
        base = self.commit("test: track file")
        self.git("rm", "--", path.name)
        path.mkdir()
        (path / "child").write_text("new child\n")
        self.assertEqual(self.check("staged").returncode, 0)
        self.git("add", "--", path.name)
        self.assertEqual(self.check("staged").returncode, 0)
        self.commit("test: replace file with directory")
        self.assertEqual(self.check("diff", "--base", base).returncode, 0)

    def test_staged_directory_can_be_replaced_by_a_file(self):
        path = self.root / "entry"
        path.mkdir()
        (path / "child").write_text("old child\n")
        self.git("add", "--", path.name)
        base = self.commit("test: track directory")
        self.git("rm", "-r", "--", path.name)
        path.write_text("replacement file\n")
        self.git("add", "--", path.name)
        self.assertEqual(self.check("staged").returncode, 0)
        self.commit("test: replace directory with file")
        self.assertEqual(self.check("diff", "--base", base).returncode, 0)


if __name__ == "__main__":
    unittest.main()
