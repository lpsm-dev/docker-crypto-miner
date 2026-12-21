"""Validate commit subjects and the committed diff using Git and Python."""

import argparse
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


SUBJECT = re.compile(
    r"(build|chore|ci|docs|feat|fix|perf|refactor|revert|style|test)"
    r"(\([A-Za-z0-9][A-Za-z0-9._/-]*\))?!?: [^\s].*"
)
OID = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})")
FORMAT = "must use a Conventional Commit subject (type(scope)!: description)"


def git_output(*args, data=None):
    return subprocess.check_output(
        ["git", *args], input=data, env=dict(os.environ, GIT_NO_LAZY_FETCH="1"),
    )


def first_line(message):
    return message.decode("utf-8", errors="replace").partition("\n")[0]


def check_message_file(path):
    message = git_output("stripspace", "--strip-comments", data=path.read_bytes())
    if not SUBJECT.fullmatch(first_line(message)):
        sys.exit(f"Commit message {FORMAT}")


def resolve_commit(ref):
    try:
        return git_output(
            "rev-parse", "--verify", "--quiet", "--end-of-options", f"{ref}^{{commit}}"
        ).decode("ascii").strip()
    except subprocess.CalledProcessError:
        sys.exit("Commit reference not found. Fetch the base or provide an existing --base.")


def check_commits(commits, *, incomplete_history=False):
    for commit in commits:
        message = git_output("show", "--no-patch", "--format=%B", commit)
        if not SUBJECT.fullmatch(first_line(message)):
            if incomplete_history:
                sys.exit(
                    f"Could not determine the commit range for candidate {commit}: "
                    "some destination history is unavailable locally. "
                    "Fetch the destination refs and retry."
                )
            sys.exit(f"Commit {commit} {FORMAT}")


def list_commits(*span, data=None):
    return git_output("rev-list", *span, data=data).decode("ascii").splitlines()


def advertised_tips(destination):
    try:
        refs = subprocess.check_output(
            ["git", "ls-remote", "--refs", "--", destination],
            stderr=subprocess.DEVNULL,
            timeout=15,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        sys.exit("Could not read refs at the push destination. Fetch it and retry.")
    return [line.partition(b"\t")[0] for line in refs.splitlines()]


def destination_exclusions(destination):
    tips = set(advertised_tips(destination))
    if not tips:
        return b"", False

    # Only locally available commits or tags can be used as revision exclusions.
    objects = git_output("cat-file", "--batch-check", data=b"\n".join(tips) + b"\n")
    exclusions = []
    missing = False
    for line in objects.splitlines():
        oid, _, details = line.partition(b" ")
        if details.startswith((b"commit ", b"tag ")):
            exclusions.append(b"^" + oid + b"\n")
        elif details == b"missing":
            missing = True
    return b"".join(exclusions), missing


def pushed_tips(lines):
    for line in lines:
        fields = line.split()
        if len(fields) != 4 or not all(OID.fullmatch(oid) for oid in fields[1::2]):
            sys.exit("Invalid Git pre-push input. For a manual check use commits --base REF.")
        local = fields[1]
        if local.strip("0"):
            yield local.encode("ascii")


def check_push(destination, lines):
    tips = set(pushed_tips(lines))
    if not tips:
        return
    exclusions, incomplete_history = destination_exclusions(destination)
    revisions = b"\n".join(tips) + b"\n" + exclusions
    check_commits(list_commits("--stdin", data=revisions), incomplete_history=incomplete_history)


def worktree_file_exists(root, name):
    path = root / os.fsdecode(name)
    for parent in path.parents:
        if parent == root:
            break
        if parent.is_symlink():
            return False
    try:
        return not stat.S_ISDIR(path.lstat().st_mode)
    except (FileNotFoundError, NotADirectoryError):
        return False


def staged_deletion_recreated():
    deleted = git_output(
        "diff", "--cached", "--name-only", "--no-renames", "--diff-filter=D", "-z",
    ).split(b"\0")[:-1]
    if not deleted:
        return False
    root = Path(os.fsdecode(git_output("rev-parse", "--show-toplevel")[:-1]))
    return any(worktree_file_exists(root, name) for name in deleted)


def check_staged():
    staged = git_output("diff", "--cached", "--name-only", "--no-renames", "-z")
    unstaged = git_output("diff", "--name-only", "--no-renames", "-z")
    overlapping = set(staged.split(b"\0")[:-1]).intersection(unstaged.split(b"\0")[:-1])
    if overlapping or staged_deletion_recreated():
        sys.exit(
            "Both staged and unstaged changes affect the same paths. "
            "Run git status --short, then stage the remaining edits or stash them before checking."
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("message").add_argument("file", type=Path)
    commands.add_parser("push").add_argument("destination")
    commands.add_parser("staged")
    for mode in ("diff", "commits"):
        command = commands.add_parser(mode)
        command.add_argument("--base", default="origin/main")

    args = parser.parse_args()
    if args.mode == "message":
        check_message_file(args.file)
        return

    if args.mode == "push":
        check_push(args.destination, sys.stdin)
        return

    if args.mode == "staged":
        check_staged()
        return

    base = resolve_commit(args.base)
    head = resolve_commit("HEAD")
    if args.mode == "diff":
        subprocess.run(["git", "diff", "--check", f"{base}...{head}", "--"], check=True)
    else:
        check_commits(list_commits(f"{base}..{head}"))


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError):
        sys.exit("Could not complete the Git check. Review the error above.")
