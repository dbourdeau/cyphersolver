# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person. Lint v1.0 (frozen) and v1.1 with corrections, all labels.
cd /c/cb/r1792
tail -n +3 inputs/BATCHES_1792.tsv | while IFS=$'\t' read lab b kind piece seed; do
  key=inputs/key_v8.tsv; [ "$kind" = decoy ] && key=readers/decoy_keys/key_perm_${lab}_${seed}.tsv
  python -I -B -X utf8 inputs/lint_1792.py "$key" inputs/copies/CIPHER_No$piece.txt readers/batch$b/READING_$lab.md readers/maps/$lab.tsv > lint/LINT_${lab}_v10.txt 2>&1; e10=$?
  python -I -B -X utf8 lint/lint_1792_v11.py inputs/lint_1792.py "$key" inputs/copies/CIPHER_No$piece.txt readers/batch$b/READING_$lab.md readers/maps/$lab.tsv --fix linted/READING_$lab.md > lint/LINT_${lab}_v11.txt 2>&1; e11=$?
  cp readers/batch$b/GAPS_$lab.tsv linted/GAPS_$lab.tsv
  sed -n '/^corrections/,/^after/p' lint/LINT_${lab}_v11.txt | grep -P '^\s+L' | while read l w; do printf '%s\t%s\tlint correction (v1.1): unmarked word not given by its values; letters unchanged\tnone\tsee GAPS of the groups\n' "$l" "$w" >> linted/GAPS_$lab.tsv; done
  echo -e "$lab\t$b\t$kind\t$piece\tv10_exit=$e10\tv10_fail_lines=$(grep -c FAIL lint/LINT_${lab}_v10.txt)\tv11_exit=$e11\t$(grep -oE '^corrections[^:]*: [0-9]+' lint/LINT_${lab}_v11.txt | grep -oE '[0-9]+$')\t$(grep -E '^after|^first-pass' lint/LINT_${lab}_v11.txt | tail -1 | cut -c1-90)\t$(grep -E '^banned' lint/LINT_${lab}_v11.txt | cut -c1-80)\t$(grep -E '^missing' lint/LINT_${lab}_v11.txt)"
done
