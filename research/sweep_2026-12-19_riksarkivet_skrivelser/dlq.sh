#!/bin/sh
# usage: dlq.sh "man n" ...   (sequential downloads, one image every ~3 s)
cd "$(dirname "$0")"
for x in "$@"; do PYTHONUTF8=1 python dl.py $x; done
