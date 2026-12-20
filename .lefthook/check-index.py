"""Inspect the Git index, including partially staged files."""
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args])


paths = git("ls-files", "-z").split(b"\0")
names = set()
for path in paths:
    key = path.decode(errors="surrogateescape").casefold()
    if key in names:
        sys.exit(f"Resolve case conflict for {path!r}")
    names.add(key)

changed = git("diff", "--cached", "--name-only", "--diff-filter=AMR", "-z")
for path in changed.split(b"\0"):
    if not path:
        continue
    entry = git("--literal-pathspecs", "ls-files", "-s", "--", path)
    if entry.startswith(b"160000 "):
        continue
    data = git("cat-file", "blob", b":" + path)
    if b"\0" in data:
        continue
    text = data.decode(errors="replace")
    if any(line.startswith(("<<<<<<< ", ">>>>>>> ")) for line in text.splitlines()):
        sys.exit(f"Resolve conflict markers in {path!r}")
    if text.startswith("\ufeff") or "\r\n" in text:
        sys.exit(f"Save {path!r} without BOM and with LF endings")
    if entry.startswith(b"100755 ") and not data.startswith(b"#!"):
        sys.exit(f"Add a shebang or remove the executable bit for {path!r}")
