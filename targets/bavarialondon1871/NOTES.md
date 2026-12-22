# Eisenhart to Hompesch, 10 July 1871 (BayHStA, Gesandtschaft London 359, v129-130): partial decoding

Status: in progress. **Decoded, not read.** No write-up.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcription or the key against the images.

## Document

A telegram from Eisenhart, secretary of the King of Bavaria (signature in clear), to Hompesch at the Bavarian legation in London, 10 July 1871. Bayerisches Hauptstaatsarchiv, Gesandtschaft London 359, v129-130. Four-figure groups, 103 of them (84 + 19), 75 distinct; French. Transcription: `transcription/v129-130.txt`. No image is in this repository.

## Key

The table is the one of the London legation's telegrams of 1862-63 (`bavarialondon1863`, pull request #3078), still in use in 1870-71. It is **not** the Vienna table (`bavariatelegraph1863`). `key.tsv` (302 groups) is a reconstruction from the glosses written between the lines of other telegrams; its last column says where each value comes from:

- `1863`: the frozen first-version file of the 1863 key (`verification/cle-1863-gelee.tsv`). It differs in a few cells from the `key.tsv` of #3078 (2832, 3251, 3807, 3855, 4573 and spacing).
- `build:<volume-image>`: London 358 and 359, 20 images of 1870-71 (`verification/construction.txt`).
- `control:<volume-image>`: London 358 v412 and 359 v029, held out for the measurement (`verification/controle.txt`).
- `ext1862:<volume-image>`: London 348, 1862, added after the measurement and **not measured** (`verification/extension-1862.txt`).

`controle.txt` gives 2214 = *sa* (359 v029). The figure there is doubtful (2219 or 2214); 348 v338 has 2219 = *sa*. The pair 2214 = *sa* is left out of `key.tsv`; the frozen file is unchanged. The group was not among the covered ones, so the score does not depend on it.

## Measurement

Protocol written and hashed before the minutes of 1870-71 were opened (`verification/PREREG.md`), 200 permuted keys. Passing bar: at least 10 covered groups, score at least 0.85 and at least 0.30 above the best permuted key. The freeze is **local only**: no outside time stamp, so the repository's convention for a frozen test is not met.

| Measure | Covered | Agreeing | Best permuted key |
|---|---|---|---|
| 1. 1863 key alone against the 1870-71 pairs | 82 (34 codes) | 82 (1.000) | 0.220 |
| 2. Main: frozen key (270 codes) against the held-out minutes | 22 (21 codes) | 22 (1.000) | 0.091 |

Rerun from `verification/`: `python3 mesure.py 1 construction.txt`, `python3 mesure.py 2 controle.txt`.

**What this measures.** It tests the key on other minutes. **The words of this telegram are not measured**: no clear text of it is known. The single reader of the pairs knew the 1863 key, had seen the target before writing the protocol, and left doubtful pairs out while reading, which favours the score. In 358 v412, 3939 = *ici* may be 3929 on the image, and 4415 and 3703 are faint; without the three the result is 19 of 19.

## The telegram

- Frozen key alone: **51 of 103 groups** (`decryption/v129-130.txt`, unedited output).
- With 3963 (a control pair), 3105 and 2219 (1862 extension), added **after** the measurement: **54 of 103**.
- The rest is unknown or taken from the context. `reading/v129-130.md` gives the annotated partial reading.

It can be followed in places only: "… si … prince … de ne pas ven… pour … de la … des … serait pas …", "… de faire … cela au prince … mais agi-se-z avec grande … dans cette …". An inference, not a reading: the King may want the Crown Prince of Prussia, then perhaps in England, not to come, and Hompesch to act with discretion. This has not been checked against a source.

Hypotheses, none established: 2640 Munich; 3005 *jour*; 3534 *rentrée* or *entrée*; 2187 *troupes*; 3036 *ai*; 3204 *prudence*; 3015 *che* (*sache*).

## Prior work

Searched on 22 December 2026: this repository (catalogue, leads, targets at 69c4edb7; open pull requests #3053, #3078, #3090), the hcportal register (2184 records) and one web search. Nothing found on this telegram. DECODE was not consulted in that first pass; it was searched afterwards:

- 2026-12-22, DECODE (public record list, no login): Hompesch, Eisenhart, "Gesandtschaft London" and "Bayerisches Hauptstaatsarchiv" give no record; the records listed for BayHStA (141) go no later than 1625 and those for Bavaria (154) no later than 1839; 1871 matches one Venetian record of 1555. Only list rows were read. No record of this telegram or volume seen.
- 2026-12-22, Cryptiana (S. Tomokiyo): the article index (crypto.htm), the page on codes of the time of Napoleon III and web searches: nothing on this telegram or on a Bavarian London code. The other pages were not opened.

 Not opened: Kobell, the papers of the Cabinet of Ludwig II, the Crown Prince's diary for 1871, Böhm. No claim of novelty is made.

## Remaining gaps

- 49 of 103 groups have no value from the key. Workable: more glossed minutes, the sheets of London 358-359 and 348.
- The values *le* (3087) and *royal* (2214) rest on context only. Workable.
- The transcription of v129-130 has one reader. Workable: a second, blind reading.

## Escalation

- Siblings: London 348, 349, 358 and 359 glossed telegrams used in part; not exhausted.
- Clear pages: Hompesch's letter to Eisenhart sent on 9 July 1871 is mentioned at v131; its draft not yet looked for.
- Known keys: the 1863 reconstruction (#3078) used; no code book found.
- Print: the works listed above not opened.
- Key rebuild: partial, see `key.tsv`.
- Retry: not done.
