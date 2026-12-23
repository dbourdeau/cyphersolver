# Held-out test on images 71-274 (written 22 Dec 2026, before any group in those images is decoded)

**Held out:** every code group in AHE legajo 256-01, images 001_01033_00071 to 00274. They were downloaded on 3 Dec 2026 and never transcribed.
**Seen so far:** contact sheets at thumbnail size, and raw character recognition of images 71, 80 and 218 (run as a quality trial). I have seen some digits and the clear-text half of image 80. I have decoded nothing. The digits seen include 11102 and 13021 on image 80, and 16758 and 18980 on image 218. The test A rule and all values below were formed before those three were run, from images 1-70 only.

**Frozen key (hashes in FREEZE.sha256):**
- `codebook_K0.tsv`: 712 dictionary codes with headwords, as merge v2 left them.
- `digraph_table_v3.json`: two-letter table.
- Rules in `../cryptologia_leads_morocco_basque_2026-12-03/merge_v2_2026-12-05/PROTOCOL_codebooks_v2.md` (sheet 685, reversed R numbers, letter alphabets).
- The new hypotheses below.

## A. The 1xxxx groups are one numbered list with a built-in check
Rule: group = 1, then n + 9 (two figures), then n (two figures). So 16354 is number 54. The difference of nine was noted on 5 Dec 2026 (`output/lizaso_number_series_2026-12-05`). New here: the last pair is a running number in one list.
**Pass:** at least 90% of all five-figure groups beginning with 1 in the held-out images satisfy the rule. Chance is about 1%. Groups are counted as settled by the two copies on the image, before any decoding.

## B. Values of the numbers
| n | value | strength |
|---|---|---|
| 49 | Alemania | strong |
| 54 | Bilbao | strong |
| 61 | Inglaterra | strong |
| 62 | Italia | strong |
| 65 | Londres | strong |
| 74 | Rusia | strong |
| 37 | Presidente (signature) | moderate |
| 69 | París | moderate |
| 76 | San Juan de Luz (or the embassy's seat there) | weak |
| 06 | CAMPSA | weak |
| 13 | Embajador | weak |
| 15 | García | weak |

Also predicted: the list runs in two alphabetical series, persons and offices up to about 47, places from about 48. So a place read later must fall in alphabetical order.
**Test:** a judge that has not seen this table gets each held-out sentence with the number masked, and a shuffled list of 20 names (these 12 and 8 decoys). For each number the judge's most frequent choice counts.
**Pass:** of the numbers that occur at least twice in the held-out telegrams and on which the judge commits, at least 70% agree with the table. At least 6 numbers must be testable. A value given by a clear copy or by a duplicate in clear overrides the judge.

## C. 89330 (page 893, not photographed) = Se
Reason: page 889 ends at Salvo and page 894 begins at Seca, so Se stands on 892 or 893; "se" fits most of the 22 places in images 1-70.
**Test:** the same judge gets each held-out place masked and chooses among: se, si, según, sobre, sea, sido, su, sin, también, muy, or none.
**Pass:** at least 80% of the places are given as se, with at least 20 places.

## D. Other groups on missing pages (no pass mark; each is reported)
89321 Satisfacer/satisfecho. 89322 Saturar/saturado. 89214 Sanitario. 68604 Horno. 47404 Conducir. 68412 Hora. 47607 Conforme. 48104 is a slip for 47104 Con.

## E. Two-letter table v3
Score and null as in `PROTOCOL_digraph_v3.md` of 5 Dec 2026 (Spanish letter pairs from the dictionary headwords; 1,000 permuted tables, seed 20261222).
**Pass:** rank at least 991 of 1,000, and at least 85% of the held-out two-letter groups fully covered.

## F. Clear copies
If the held-out images contain a clear copy of a coded telegram, its groups are decoded with the frozen key first and saved, and only then compared.
**Pass:** at least 90% of the K0 groups agree with the clear copy.

Each test is run once. A miss is reported as a miss. Values are marked "context" in the package until they hold at every occurrence.
