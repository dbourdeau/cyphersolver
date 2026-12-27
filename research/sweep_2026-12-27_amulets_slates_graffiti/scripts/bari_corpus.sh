#!/bin/bash
# fetch the OCR texts listed in bari_corpus.txt from archive.org, one at a time (ia.py waits 2 s before each request)
cd "$(dirname "$0")"; while read i; do PYTHONIOENCODING=utf-8 timeout 280 python ia.py "$i"; done < "${1:-bari_corpus.txt}"; echo done
