#!/bin/sh
if [ "$#" -eq 0 ]; then
  exec python3 -I .lefthook/check-commits.py commits
fi
exec python3 -I .lefthook/check-commits.py push -- "$2"
