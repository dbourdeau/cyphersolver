# Addendum to PROTOCOL.md (written before any decoding of the scored runs)

- Key settled: `keys/R5075_key.tsv` (header states how). Readings A and B agree on every letter value.
- Transcriptions settled: `settled/S_0046R.tsv`, `S_0047L.tsv`, `S_0052R.tsv`, `S_0059R.tsv` (A in `A/`, B in `blindB/`;
  page-level agreement before settling: 0046R 231/255, 0047L 328/350, 0052R 247/258, 0059R 272/298). Unsettled
  disagreements stay {a|b} (holes). A struck group shaped "2H" is read x211, the shape the key itself uses for struck 211
  (the helper read these x24 and afterwards noted they may be x211).
- Exclusions, as the protocol says: 0046R runs 1 and 2 (the stretch from "que" to "pour me pouvoir", which the copy
  interrupts by the clear syllable "Roi"), and 0052R run 1.
- Commands, run once each:
  - `python3 scripts/gt_test.py clear/C0048R_0049L.txt 1000 1717 settled/S_0046R.tsv:1,2 settled/S_0047L.tsv`
  - `python3 scripts/gt_test.py clear/C0054R.txt 1000 1717 settled/S_0052R.tsv:1`
  - `python3 scripts/lang_test.py 1000 1717 settled/S_0059R.tsv` (graded), and for information the same on G1 and G2.
