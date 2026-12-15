# Pre-registered held-out test of the sartine1775 key on the 1758 letters (catalogue 7109, 7110)

Written 10 Dec 2026 by an AI agent (Claude Opus 5.5) for Andrew Beling's project, before any decode of the new
transcription. To be hashed, listed in MANIFEST.txt and stamped by an RFC 3161 service before the run.

## What is tested
The key `targets/sartine1775/key/key.tsv` exactly as on upstream main a8da9d36b (commit time 2026-12-10T01:27:38Z),
SHA-256 ac63a5736c6c93ec047ba038b9708033655cc460e10192f948343d74baf76495, copied unchanged as `key.tsv`. It is a key
rebuilt in Dec 2026 from two period decipherments of 1774 and 1775 plus inferences; it is not a key sheet of the time.
No value is added, removed or changed for this test.

## Material
`S_1758.txt`: the settled transcription of every cipher group in 22PO/A/4 (Archives diplomatiques, Nantes), from the
archive's own images: ff. 75r-78v (img079-083), Moras to Pérou, Versailles 15 May 1758 (catalogue 7109), and f. 91r
(img095), Massiac to Pérou, Versailles 12 June 1758 (catalogue 7110). 737 groups on 82 lines, 5 runs between clear
passages. Two transcriptions made without the key and without any decode: A (the lead agent, `A_1758.txt`) and H (a
blind helper, `H_transcription.txt`, which saw only the images); 612 of 737 groups agree exactly with no doubt mark
(0.830). Differences were settled on the image by the lead agent without the key (`settle.py`, list SETTLED with the
reason for each); unresolved groups are marked doubtful. 622 groups are firm, 115 doubtful (most on the faded f. 75r).
No period decipherment of these letters was found in the volume (all 196 images paged) or in print.

## Measure (`measure.py`, word list `dict_fr.txt` from `build_dict.py`)
- Decode each run with the key. Doubtful groups, the figure 9400 and groups absent from the key are gaps; null values
  (key value 0) are dropped.
- S = share of decoded characters covered by non-overlapping French dictionary words of at least 5 letters that each
  span a boundary between two code values (a word lying inside one value earns nothing), best cover by dynamic
  programming, over the gap-free segments. `--minlen 5`.
- Word list: forms of 4+ letters occurring at least twice in Plantet, Correspondance des deys d'Alger vol. 2 (1889) and
  Correspondance des beys de Tunis (OCR), with the block of the 1757-58 Moras / Massiac / Dey letters removed (lines
  11880-12420 of the OCR file), plus the two period decipherments of 1774 and 1775 (period spelling). Accents stripped.
- Controls, 1,000 each: (a) value-shuffled keys (the key's values permuted over its groups, seed 1758); (b) token-order
  shuffles within each run decoded with the true key (seed 1759).
- Also reported, not part of the pass rule: token coverage (firm groups with a value in the key / firm groups); S with
  the previously seen lines excluded (see "Already seen").

## Calibration done before this plan (1775 material only; no 1758 decode)
On the 1775 letters the key was built from (in-sample, so an upper reference), K = 200, minlen 5:
26 June 1775 S = 0.343 (value-shuffle max 0.117, order-shuffle max 0.098); 24 Oct 1774 S = 0.452 (0.147, 0.141).
A first version of the measure (any word of 4+ letters, no spanning rule) let value-shuffled keys score as high as the
true key (whole-word code values are words under any key); it was replaced before this plan. Those calibration runs
are in `calibration.txt`.

## Pass mark (primary, all three needed)
1. S >= 0.20 on all firm groups of S_1758.txt;
2. S above the maximum of the 1,000 value-shuffled keys;
3. S above the maximum of the 1,000 order shuffles.
Then the lead agent reads the decode as French (reported separately): the test is still reported as a pass or miss
by the rule above, but a pass whose decode does not read as French sentences over several runs will be reported as
"passed the statistic, fails reading", i.e. not a confirmation.
A miss is any failure of 1-3. A miss is reported first and does not by itself rule the key out.

## Already seen before this plan (disclosure)
- Issue #1619 (9 Dec 2026) decoded three sample lines given in the catalogue entries with this key's earlier form:
  `79 589 29 12 638 664` (f. 78r, "pour la venir et je vous"), `638 666 530 415 563 503 222 565` and
  `414 387 165 451 110 536 594 393` (f. 91r). The maintainer's review quoted the f. 75v line
  `610 196 222 287 615 277 294 178 222 294` as "...s possible de ru[615]ture ou de re...". The lead agent has read
  those decodes. These lines are f78r.1, f91r.1-3 and f75v.1 of S_1758.txt (31 groups).
- Secondary figure: S also computed with those lines excluded (`--exclude f75v.1,f78r.1,f91r.1,f91r.2,f91r.3`).
- The lead agent read the clear French of the letter while transcribing (it surrounds the cipher on the same pages)
  and Plantet vol. 2 pp. 238-242 (the Dey's complaints of 30 Nov 1757 and Moras's reply to the Dey of 15 May 1758).
  This does not change the key or the transcription.

## Run
`python3 -I measure.py key.tsv dict_fr.txt S_1758.txt --minlen 5 --k 1000 --seed 1758 --decode DECODE_1758.txt`,
then the same with `--exclude ...`. Run once after the stamp; results to RESULT_1758.txt unchanged.
