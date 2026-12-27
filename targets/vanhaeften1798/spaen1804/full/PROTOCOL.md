# PREREG-SP04b (26 December 2026), written before any transcription from the large images and before any decoding

Question: do the values proposed from one page of N° 8 (`../values_1804.tsv`, 57 candidates) hold on the other pages of Van Spaen's
ciphered dispatches of 1804 that lie beside their clear copies (Nationaal Archief, 2.01.08 inv. 245)?

Seen before writing: all the views listed below, whole, at 1,800 pixels, so the operator has seen the clear copies; two crops of cipher.
The earlier notes, `groups.txt`, `decoded.txt`, `alignment.tsv` and the candidate list were read. No group of the new pages was looked up.

## Pages (images 5,000 pixels wide for a double page), pairing as proposed by eye, not yet tested
| dispatch | cipher, in order | clear copy | known gap |
|---|---|---|---|
| N° 8, 18 Feb 1804 | 0431 right, 0432 left, 0434 right | 0432 right, 0433 left and right, 0434 left | the end of the cipher (after 0434 right) |
| N° 32, 9 Jun 1804 | 0292 right | 0293 right | none |
| N° 40, 4 Aug 1804 | 0236 right, 0237 left, 0239 right | 0237 right, 0238 left and right | the end of the cipher (after 0239 right) |
| N° 54, 29 Sep 1804 | 0093 left and right, 0094 left, 0096 right | 0094 right, 0095 left and right | the first cipher page |

## Copies
- Cipher: two agents, each alone, from crops of the 5,000-pixel images, without table, clear text or earlier copy. Where they differ
  the operator looks at the image, before any decoding, and writes one value or `?`. The merged file is hashed before the first run.
- Clear copies: one copy by the operator, one by an agent working alone; differences settled on the image; hashed before the first run.
- Marks as in `../PROTOCOL.md`: v = none, + = `-`, ring = `"`, double cross = `+`, two dots = `°`. The catchword 914 (0432 left) is
  the first group of 0434 right and is counted once.

## Tables, fixed now
- v5: `../../validation/src/pairs-2312/TABLE-v5.tsv`, unchanged.
- C1: the 57 candidates of `../values_1804.tsv`, as committed.
- C2: the output of the same rule (`hae.extend`) on the same stretch (0432 left up to line 13, second group, against `../clear_0432_a.txt`),
  with the groups as copied again from the large image. C1 came from a copy made at 900 pixels, so some of its codes may be misread;
  C2 shows what the rule gives without those errors. C2 is computed before the held-out pages are aligned.

## Held-out part
Everything but the stretch C1 comes from. For N° 8: 0431 right against the clear text before that stretch, and the rest of 0432 left with
0434 right against the clear text after it. N° 32, 40 and 54 whole.

## Test 1, the pairing (table v5 only)
For each of the four dispatches: share of the groups with a sure value of v5 that the aligner of `hae.py` puts on an exact match, against
200 tables with the sure values permuted (seed 1804). A pairing holds if its share is 0.80 or more and above all 200.
A dispatch that fails is left out of test 2, and that is said.

## Test 2, the candidates
As in `hae.m_new`: the sure and null values of v5 plus the candidates, all taken as sure; share of the held-out occurrences of candidate
codes that fall on an exact match, all pieces pooled, against 200 permutations of the candidate values among the candidate codes (seed 1804).
Passed if the share is 0.60 or more (the bar of `PREREG-VH-6.md`) and above the 99th percentile of the 200.
Run once for C1 (the main result) and once for C2. Also given, without a bar: the same count for values of three letters or more, and the
fate of each candidate: in place everywhere, in place at some occurrences, not in place, or not met.

## After the tests
`hae.extend` is run on all four dispatches from v5. To measure what it adds, it is also run leaving out one dispatch at a time, and the
values it adds as sure are counted in place on the dispatch left out, against 200 permutations. Reported, no bar.
No value is changed by hand and `key.tsv` stays as it is.

## Words
The clear copies are the ministry's decipherments of the time: the text was known, nothing here is a break. A dispatch is not called read
unless the folder's rules allow it (95 % of cipher words sure from the key; 80 % for a partial reading). Failures are reported.
