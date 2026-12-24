# morkov1803: Morkov to S. R. Vorontsov, Paris, 11 November 1803 (catalogue 12211)

Status: **not read, and no key can be built from the printed French.** The French lines stand over the figures, but the figures do not carry them. The 81 groups at the end stay unread.

Arkhiv knyazya Vorontsova, kn. 20, no. 80, "Apostille", [pp. 176-180](https://archive.org/details/arhivknjazjavorontsovakn20bumagigrafo65/page/n185/mode/1up): 623 four-figure groups (a few shorter) with French printed above, then 81 with nothing above. Companion: D. P. Tatishchev to S. R. Vorontsov, summer 1805, kn. 18, no. 60, [pp. 401-402](https://archive.org/details/arhivknjazjavorontsovakn18bumagigrafo24/page/n414/mode/1up), 224 groups, 72 of them bare.

[Copy 1](copie1/copie1.tsv) · [copy 2, made blind](copie2/copie2.tsv) · [plan](protocole/PREREG.md) · [results](protocole/resultats.txt)

## What was found

**Measured, plan written before the computation** (`protocole/PREREG.md`, `protocole/tests.py`):

| Test | Result |
|---|---|
| T1. Do rows that share a group share French? (165 row pairs, 2,000 shuffles) | No: 0.0381 against 0.0359 by chance, p = 0.24. 200 artificial codes of the same text, with as many repeats, are all detected. Nothing either with the last or first two or three figures. |
| T2. Table from pp. 176-178, tried on the French rows of pp. 179-180 | Fails: 23 shuffles of 200 do as well. Every one of 100 artificial codes passes. |
| T3. Groups copied by eye from the groups just above (Morkov) | No sign of it: 77 near-copies, 75.4 expected, p = 0.44. |

By the plan, the table was therefore **not** applied to the 81 groups.

**Seen or computed afterwards** (exploratory, `protocole/posthoc*.py`):

- *Monsieur le comte* occurs three times and shares no group between the three places.
- Moving the French by 1 to 12 rows either way changes nothing. An artificial code is still detected when many of its repeats are due to nulls: always up to 60 %, in 99 % of cases at 70 %, 80 % at 80 %, but only 37 % at 90 % (400 codes each, p < 0.05, `protocole/posthoc3.py`). A code with nine repeats in ten due to nulls is therefore not excluded. Between the two letters, 67 row pairs share a group and their French is no closer than chance (p = 0.21).
- Leaving out the frequent groups gives p = 0.04 to 0.06. One of many looks; a real code scores far higher.
- Tatishchev: exactly every third row is bare (rows 3, 6 ... 24 of 25) while the sentence runs on across it. Row 10 repeats row 9 with other first figures: 6018 2064 8756 4947 1112 9151, then 8018 4064 2756 8947 3112 7151.
- The tail holds 6 groups in even steps (8765, 1357, 2468, 3579, 9876, 6543), three of them in a row; the 621 groups before it hold one (2345).

## What it probably means

**Analysis, not proven.** The French was probably written between the rows in invisible ink and printed by the editor where it stood. The volumes support this:

- Tatishchev, no. 59, 4 February 1805 (kn. 18, p. 400): when he cannot write in clear he will use "jus de citron" and the letter must be passed over the fire. No. 60 itself discusses lemon juice and ends by asking that the next pages be passed "au feu".
- The editor, P. B., on Vorontsov's letters of 1801 (kn. 11, p. 378): the secret part stands between the lines, in lemon, now faded in places.

**Against a simple dummy text:**

- No. 59 also says he takes a copy of "chiffre" sent to Vorontsov for his letters with Morkov: a real cipher existed.
- No. 60 opens by saying that he did *not* use sympathetic ink in an earlier letter from Vienna. It does not say how no. 60 was written.
- The two letters share 40 groups where about 11 are expected, and groups frequent in one are frequent in the other. The figures come from a common stock.

So the figures are either filler taken from a real table, or a real message of their own that nobody has read. The print cannot decide. The tail, with its stepped groups, looks more like filler than the rest.

## Remaining gaps
- the 81 groups of the tail - blocker: no-key-material; the French above the other rows gives no values
- nature of the 623 + 224 groups - blocker: needs-physical-access; the originals would show whether the French is in another ink

## Escalation
- [x] siblings: the text files of 16 volumes (kn. 10-16, 18-20, 22, 23, 27-30) searched for runs of four-figure groups: only these two letters have this code
- [x] clear-pages: nos. 59 and 81 beside the letters read; no key
- [ ] known-keys: no Russian table of 1801-1805 at hand
- [x] print: no note by the editor on pp. 176-181
- [x] key-rebuild: tried, ruled out by T1 and T2
- [ ] retry: not done
- [ ] physical: the originals were not seen

## Limits
- The two copies agree in every figure and every word, but both readers are Claude models (Opus 5.6 for the first, Sonnet for the second), and no person has checked them. The print may have its own errors.
- The stray line "4080. 5151." of p. 177, repeated in the next row, is dropped from the counts (621 groups, not 623).
- The hashes were made on our own machine; there is no outside timestamp. The oddities of the Tatishchev letter and the run 1357 2468 3579 were seen before the plan was written, and the plan says so.
- Corrected on 24 December 2026 after a review: the generator in `tests.py` never goes above about 46 % of repeats due to nulls. The planned "50 %" case of T1 was in fact 46 %, and the lines 0.7, 0.8 and 0.9 of `protocole/resultats-posthoc.txt` are that same case. `protocole/posthoc3.py` measures the real shares (`protocole/resultats-posthoc3.txt`); at a true 50 % every code is detected, so the verdicts of T1 and T2 stand. The hashed files are not changed.
- The artificial codes give words and three-letter pieces a number each, with homophones. A code of another build might be harder to detect.

## Prior work
The entry, the transcription of the tail, the companion letter, the remark that recurring groups stand over unrelated words, and the idea of padding are Daniel Bourdeau's (`research/hunt_2026-12-23/print_runs/`). New here: the full transcription, the tests, and the invisible-ink explanation. Checked on 24 December 2026: this repository, its pull requests and issues. DECODE, Cryptiana and the literature were not searched again.
