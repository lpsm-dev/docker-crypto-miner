#!/bin/sh
exec cz check --allow-abort --commit-msg-file "$1"
