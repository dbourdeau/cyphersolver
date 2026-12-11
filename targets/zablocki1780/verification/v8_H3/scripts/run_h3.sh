#!/bin/bash
# Step 6: one measure.py run and one scorer A run per H3 despatch. Run once. Specs as H3_INPUT_RULES H2-3.
cd /c/cb/h3/mrepo/targets/zablocki1780/verification/v8_H3 || exit 1
URL='https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7411772934'
echo "start $(date -u +%FT%TZ)  python $(python -V)  manifest $(sha256sum MANIFEST_v8_H3.sha256 | cut -c1-64)"
for n in 311 316 317 318 324 325 328 334 337 338 339 340 344; do
  echo "== measure No$n start $(date -u +%FT%TZ)"
  python -I -B -X utf8 /c/cb/repo2lf/tools/holdout/measure.py PROTOCOL_v8_H3_No$n.json "--issue-comment=$URL"; echo "exit $?"; done
run() { n=$1; shift; G=(); for s in "$@"; do G+=(--glimpse "$s"); done
  echo "== scorerA No$n ${G[*]} start $(date -u +%FT%TZ)"
  python -I -B -X utf8 scripts/scorer_A.py --key key_v8.tsv --cipher cipher_No$n.txt --clear clear_No$n.txt --name No$n --out scorerA_No$n "${G[@]}"; echo "exit $? end $(date -u +%FT%TZ)"; }
run 311 '[s37]:2'
run 316 '[s63]:2' '[s65]:2'
run 317 '[s67]:2' '[s69]:2'
run 318 '[s71]:2' '[s75]:2'
run 324 '[s101]:2' '[s102]:2'
run 325 '[s104]:2'
run 328 '[s115]:2'
run 334 '[s133]:2'
run 337 '[s149]:2' '[s151]:2'
run 338 '[s153]:2'
run 339 '[s156]:2' '[s158]:2' '[s159]:2'
run 340 '[s160]:2' '[s162]:2'
run 344 '[s175]:2'
echo "end $(date -u +%FT%TZ)"
