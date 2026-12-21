#!/bin/sh
exec python3 -I .lefthook/check-commits.py message -- "$1"
