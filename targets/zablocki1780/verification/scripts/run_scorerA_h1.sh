#!/bin/bash
# Stage 2 scorer A, once per H1 despatch, specs as H1-3 / the #1023 comment. cwd = verification folder.
cd /home/claude/zab_h1_repo/targets/zablocki1780/verification || exit 1
run() { n=$1; shift; G=(); for s in "$@"; do G+=(--glimpse "$s"); done
  echo "== cmd: python3 -I -B scripts/scorer_A.py --key key_v7.tsv --cipher cipher_No$n.txt --clear clear_No$n.txt --name No$n --out scorerA_No$n ${G[*]}   start $(date -u +%FT%TZ)"
  python3 -I -B scripts/scorer_A.py --key key_v7.tsv --cipher cipher_No$n.txt --clear clear_No$n.txt --name No$n --out scorerA_No$n "${G[@]}"
  echo "exit $? end $(date -u +%FT%TZ)"; }
run 240 '[s524]:2' '[s525]:2'
run 241 '[s527]:2' '[s528]:2'
run 312 '[s40]:2'
run 123 '[s719]:2'
run 178 '[s228]:2' '[s229]:2'
run 183 '[s240]:2' '[s241]:2'
