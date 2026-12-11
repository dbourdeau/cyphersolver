#!/bin/bash
# Stage 2 scorer A, once per H2 despatch, specs as H2-3 / the #1023 comment. cwd = verification folder.
cd /home/claude/zab_h2_repo/targets/zablocki1780/verification || exit 1
run() { n=$1; shift; G=(); for s in "$@"; do G+=(--glimpse "$s"); done
  echo "== cmd: python3 -I -B scripts/scorer_A.py --key key_v8.tsv --cipher cipher_No$n.txt --clear clear_No$n.txt --name No$n --out scorerA_No$n ${G[*]}   start $(date -u +%FT%TZ)"
  python3 -I -B scripts/scorer_A.py --key key_v8.tsv --cipher cipher_No$n.txt --clear clear_No$n.txt --name No$n --out scorerA_No$n "${G[@]}"
  echo "exit $? end $(date -u +%FT%TZ)"; }
run 239 '[s522]:2'
run 243 '[s532]:2' '[s533]:2'
run 246 '[s542]:2' '[s543]:2' '[s544]:2' '[s545]:2'
run 113
run 125 '[s735]:2'
run 196 '[s303]:2'
