#!/bin/bash
# crowd transcription at two gap costs, then ten synthetic texts; two at a time
S=/tmp/gchk/solve;C=/tmp/gchk/corp/dipl.txt
$S $C /tmp/gchk/crowd.tok 7 10 6000000 3 > /tmp/gchk/c3 & $S $C /tmp/gchk/crowd.tok 8 10 6000000 5 > /tmp/gchk/c5 & wait
for i in 0 2 4 6 8; do for j in $i $((i+1)); do $S /tmp/gchk/syn/s$j.corp /tmp/gchk/syn/s$j.tok 5 8 4000000 4 > /tmp/gchk/syn/o$j & done; wait; done
echo done > /tmp/gchk/runs.done
