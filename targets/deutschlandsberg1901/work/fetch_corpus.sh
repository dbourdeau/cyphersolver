#!/bin/sh
# Download the texts listed in corpus.txt into corpus/ (not committed).
cd "$(dirname "$0")" && mkdir -p corpus
grep -v '^#' corpus.txt | cut -f1 | while read id; do
  [ -s "corpus/$id.txt" ] || curl -s -L -A "Mozilla/5.0" -o "corpus/$id.txt" "https://www.gutenberg.org/cache/epub/$id/pg$id.txt"
done
ls -l corpus
