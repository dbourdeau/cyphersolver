#!/bin/bash
# Run in a folder prepared by riga.py with riga.cpp copied alongside.
set -eu
c++ -std=c++17 -O3 -o riga riga.cpp
runwire() {
  f="$1"
  ./riga "$f" 12 36 18 54000 6784 > "${f%.in}.part" && mv "${f%.in}.part" "${f%.in}.out"
}
export -f runwire
printf '%s\n' scan.in masked.in sol.in plant*.in noisy*.in shuffle*.in | xargs -n1 -P3 bash -c 'runwire "$1"' _
wc -l *.out
