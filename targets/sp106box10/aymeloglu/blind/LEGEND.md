# Blind readings

- `T1.txt`, `T2.txt`: two readers, each given only the five page images, all 60 lines. `D:` is the number row, `G:` the
  codebreaker's glosses over the groups, `{a/b}` a doubt, `~123~` struck, `(123)` or `^^123` written above the row.
- `T3.txt`: a third reader, given only the 27 lines where T1 and T2 differed.
- `grid-counts.tsv`: a fourth reader's reading of the grid on f. 125 (tally under each group, value over it), made
  after the decoding and without sight of the transcription or key.
- `compare.py T1.txt T2.txt` prints the differences; `make_doubts.py` rebuilds `../doubts.tsv`.

All readers were Claude agents. The images are DECODE's and are not in this repository.
