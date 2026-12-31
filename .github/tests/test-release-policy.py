"""Keep release tags independent from the reviewed changelog commit."""
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path


class ReleasePolicy(unittest.TestCase):
    def test_generated_changes_require_review(self):
        config = json.loads(Path(".github/config/.releaserc.json").read_text())
        plugins = dict(config["plugins"])
        self.assertNotIn("@semantic-release/git", plugins)
        self.assertEqual(plugins["@semantic-release/changelog"]["changelogFile"], "CHANGELOG.md")
        self.assertFalse(any(r.get("type") == "chore" and r.get("release")
                             for r in plugins["@semantic-release/commit-analyzer"].get("releaseRules", [])))
        workflow = Path(".github/workflows/release.yaml").read_text()
        actions = re.findall(r"uses: lpsm-dev/lpsm-dev/.github/actions/propose-generated@([a-f0-9]{40})", workflow)
        self.assertEqual(len(actions), 2)
        self.assertEqual(actions[0], actions[1])
        self.assertEqual(workflow.count("kind: changelog"), 2)
        self.assertLess(workflow.index("preflight: 'true'"), workflow.index("semantic-release --extends"))
        self.assertLess(workflow.index("semantic-release --extends"), workflow.index("Queue changelog"))
        self.assertIn("persist-credentials: false", workflow)
        self.assertIn("github.ref == 'refs/heads/main'", workflow)
        self.assertIn("permissions: {}", workflow)
        self.assertIn("timeout-minutes:", workflow)
        self.assertNotIn("git push", workflow)
        self.assertNotIn("pull_request_target", workflow)

    def test_every_image_comes_from_a_release(self):
        build = Path(".github/workflows/ci-build.yaml").read_text()
        triggers = re.search(r"^on:\n((?:(?:  .*)?\n)+)", build, re.MULTILINE).group(1)
        self.assertEqual(
            re.findall(r"^  (\w+):", triggers, re.MULTILINE),
            ["workflow_call"],
            "Let only release.yaml start ci-build.yaml: a build started by hand can publish an image "
            "without a Git tag and a GitHub release",
        )
        checkouts = build.count("uses: actions/checkout@")
        self.assertEqual(
            build.count("ref: refs/tags/${{ inputs.version }}"),
            checkouts,
            "Check out the release tag in every job of ci-build.yaml, so a version without a tag fails",
        )
        release = Path(".github/workflows/release.yaml").read_text()
        for line in (
            "        run: sh .github/scripts/version-to-publish.sh",
            "    needs: release",
            "    if: ${{ !cancelled() && needs.release.outputs.version != '' }}",
            "    uses: ./.github/workflows/ci-build.yaml",
            "      version: ${{ needs.release.outputs.version }}",
        ):
            self.assertIn(line + "\n", release, "release.yaml must publish the image of the version it tags")
        steps = ["semantic-release --extends", "version-to-publish.sh", "name: Queue changelog"]
        self.assertEqual(
            sorted(steps, key=release.index),
            steps,
            "Find the version after the release and before the changelog step, which commits and leaves the tagged commit",
        )
        self.assertEqual(
            re.findall(r"type=semver,.*|image-ref: .*", build),
            ["type=semver,pattern={{version}},value=${{ inputs.version }}",
             "image-ref: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ inputs.version }}"],
            "Publish and scan the image as inputs.version, the version of the release tag",
        )
        self.assertEqual(
            re.findall(r"^    permissions:\n((?:      .+\n)+)", release, re.MULTILINE),
            ["      contents: write\n      pull-requests: read\n",
             "      contents: read\n      packages: write\n      security-events: write\n"],
            "Keep the release and image jobs of release.yaml on the permissions they need",
        )

    def test_release_uses_the_workflow_token_and_does_not_comment(self):
        release = Path(".github/workflows/release.yaml").read_text()
        self.assertEqual(
            set(re.findall(r"secrets\.(\w+)", release)),
            {"GITHUB_TOKEN", "SNYK_TOKEN"},
            "Release with GITHUB_TOKEN: a stored personal token expires and stops the release",
        )
        github = dict(json.loads(Path(".github/config/.releaserc.json").read_text())["plugins"])["@semantic-release/github"]
        for option in ("successCommentCondition", "failCommentCondition"):
            self.assertIs(github.get(option), False, f"Keep {option} false: a release must not comment on issues and PRs")


class VersionToPublish(unittest.TestCase):
    """Run the script in a throwaway repository with stand-ins for gh and curl."""

    def run_script(self, tags, image_status="404", release_exists=True):
        script = Path(".github/scripts/version-to-publish.sh").resolve()
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "bin").mkdir()
            stubs = {
                "gh": 'echo "$1 $2 $3" >>"$CALLS"\n[ "$2" != view ] || [ "$RELEASE_EXISTS" = yes ]\n',
                "curl": 'case "$*" in */token*) echo \'{"token":"t"}\' ;; '
                        # Without this Accept header, GHCR answers 404 for an image that exists.
                        '*application/vnd.oci.image.index.v1+json*/owner/name/manifests/1.5.5) '
                        'printf %s "$IMAGE_STATUS" ;; *) printf 404 ;; esac\n',
            }
            for name, body in stubs.items():
                (root / "bin" / name).write_text("#!/bin/sh\n" + body)
                (root / "bin" / name).chmod(0o755)
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            env.update(PATH=f"{root / 'bin'}:{env['PATH']}", GITHUB_REPOSITORY="owner/name",
                       GITHUB_OUTPUT=str(root / "output"), CALLS=str(root / "calls"), IMAGE_STATUS=image_status,
                       RELEASE_EXISTS="yes" if release_exists else "no", GIT_CONFIG_GLOBAL=os.devnull)
            (root / "output").touch()
            (root / "calls").touch()
            repo = root / "repo"

            def git(*args):
                subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
                               cwd=repo, env=env, check=True, capture_output=True)

            repo.mkdir()
            git("init", "-q")
            git("commit", "-q", "--allow-empty", "-m", "released before")
            git("tag", "1.5.4")
            git("commit", "-q", "--allow-empty", "-m", "head")
            for tag in tags:
                git("tag", tag)
            result = subprocess.run(["sh", str(script)], cwd=repo, env=env, capture_output=True, text=True)
            return result, (root / "output").read_text(), (root / "calls").read_text()

    def test_new_tag_is_published(self):
        result, output, calls = self.run_script(["1.5.5", "nightly", "2.0.0-rc.1"])
        self.assertEqual((result.returncode, output), (0, "version=1.5.5\n"),
                         "Output the X.Y.Z tag on HEAD when GHCR has no image for it" + result.stderr)
        self.assertNotIn("release create", calls)

    def test_commit_without_a_release_tag_publishes_nothing(self):
        result, output, calls = self.run_script(["nightly"])
        self.assertEqual((result.returncode, output, calls), (0, "", ""),
                         "Read only the tags on HEAD: an older tag must not be published again" + result.stderr)
        self.assertIn("::notice::No image to publish", result.stdout)

    def test_published_image_is_not_replaced(self):
        result, output, _ = self.run_script(["1.5.5"], image_status="200")
        self.assertEqual((result.returncode, output), (0, ""),
                         "Output no version when GHCR already has the image" + result.stderr)
        self.assertIn("already published", result.stdout)

    def test_unknown_registry_answer_stops_the_run(self):
        result, output, _ = self.run_script(["1.5.5"], image_status="503")
        self.assertEqual((result.returncode, output), (1, ""),
                         "Fail on any other answer: building could replace a published image" + result.stderr)

    def test_missing_github_release_is_created(self):
        result, output, calls = self.run_script(["1.5.5"], release_exists=False)
        self.assertEqual((result.returncode, output), (0, "version=1.5.5\n"), result.stderr)
        self.assertIn("release create 1.5.5", calls, "Create the GitHub release when only the tag exists")


if __name__ == "__main__":
    unittest.main()
