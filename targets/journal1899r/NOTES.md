# Le Journal, notice headed "R.", 6 May 1899 (figures for vowels and l m n r)

Status: read, 31 December 2026: all 20 groups have a reading. 16 are firm, 2 have a slip of the press inside a clear word, and 2 (*j'ai mis*) are proposed from the fewest slips and the sense.

A one-off notice in the *Petite correspondance* of *Le Journal* (Paris), 6 May 1899, printed page 4 (Gallica view 6), fifth column, between "M. S. … — G." and "L. M. 1893". It is written in groups of letters and figures separated by dashes. No other notice in this system was found in the 244 issues of *Le Journal* from 1 March to 31 October 1899 held in the dataset (see Remaining gaps).

## Source

- BnF, *Le Journal*, 6 May 1899, ark:/12148/bpt6k7619179n, view f6.
- Crop of the notice (BnF IIIF, open access): https://openapi.bnf.fr/iiif/image/v3/ark:/12148/bpt6k7619179n/f6/pct:63,62.6,18,2.7/max/0/default.jpg
- The OCR of the BnF text, as found in the Hugging Face dataset PleIAs/French-PD-Newspapers, reads `dl3` and `lp925`; the scan has `d13` and `1p925`.

## Transcription

```
R. — 274t348 — 7161d32 — g5293 — Syst272 — 28 — 3592t2 — d13 — 731 — d25x — 74t3 — 359
— t43 — 359 — 71 — f2772 — v299483 — 1p925 — p459 — p928d92 — d33p483t349s.
```

(`cipher.txt`, read from the scan; no person has checked it.)

## Text

Émotion — maladie — guéri — système — en — sûreté — {j'ai} — {mis} — deux — mots — sur — toi — sur — ma — femme — verrons — [après] — pour — prendre — [dispositions].

*Émotion, maladie : guéri. Système en sûreté. J'ai mis deux mots sur toi, sur ma femme. Verrons après pour prendre dispositions.*

English: "Shock, illness: cured. System in safety. I have put in a few words about you, about my wife. We shall see afterwards about making arrangements." (`translation_en.txt`)

Marks: [ ] = a clear word with a slip of the press; { } = proposed: the print needs one changed sign in each word (below).

## The cipher

Nine letters are written as figures; every other letter is left as it is:

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| a | e (é, è) | i, s | o | u | l | m | n | r |

The vowels come first in their usual order, then the four consonants l m n r in alphabetical order. The figure 3 serves for both i and s: `274t348` émotion, `7161d32` maladie, `t43` toi, but `3592t2` sûreté, `359` sur, `74t3` mots, `v299483` verrons. The capital and the final letter are left plain in `Syst272` (système) and in the last s of `d33p483t349s`. The whole key is in `key.tsv`; `scripts/decode.py` prints the decoding of every group.

The key is not new. The project already has it from two *Gil Blas* notices of 1894 (`targets/chiffresvoyellesgilblas1894`, issue #4972, bryceadams), which also points to later *Le Journal* notices in the same digits. I worked it out again from this notice before noticing that, so the two agree independently. In those notices s is always left plain, which supports the view that the figures standing for s here are misreadings of a handwritten s.

Slips of the press. Three figures do not follow the key, all of them between figures that look alike in handwriting: `1p925` for *après* has 5 where 3 (s) is expected; `d33p483t349s` for *dispositions* has 8 for 3 (s) and 9 for 8 (n). The typesetter was setting groups that meant nothing to him, so such misreadings are expected. Another way to see it: s may never have been in the key at all. It is printed plain in `Syst272` and at the end of `d33p483t349s`, and a handwritten s taken for a figure would explain every 3, 5, 8 (and the 1 of `731`) that stands for s.

## The groups `d13` and `731`

The print is clear at high zoom: `d13`, `731`. With the key they give *dai* and *mia*. Two slips turn them into *j'ai mis*: a j set as d, and the s of *mis* set as a figure, as happens to s all through the notice.

`scripts/pairs.py` tests this against the alternatives. It takes every pair of short words that comes before *un, deux, trois* or *quelques* in 12.6 million words of French books (22,596 pairs) and counts the signs that must change to get the print. None needs 0 or 1. Only two need 2: *ai mis* and *as mis*. *Dis-moi* ("tell me"), which the sense would also allow, needs 3, like 33 other pairs. *Tu as mis* would need a missing word, so *j'ai mis* is the reading. It stays a proposal: it rests on two assumed slips, not on the key alone (`results/pairs.txt`).

## Why the reading is right

- `scripts/check.py` tries all 362,880 ways of giving the nine letters a e i o u l m n r to the figures 1 to 9, leaving the other letters plain, and counts the groups that become French words (a word list made from French books, `fr.sp`). Taking 3 as i only, the key above makes 11 of the 20 groups words; no other assignment does as well (the next best makes 9, one assignment; then 8, eleven assignments). With 3 also standing for s, 16 of the 20 groups are words.
- The key has an order (vowels, then l m n r), which a key fitted to noise would not have.
- The text makes sense as a whole: news of a recovery, a word on a "system" kept safe, and arrangements to come, from a married man.

## Counting

20 groups. Firm: 16 (émotion, maladie, guéri, système, en, sûreté, deux, mots, sur, toi, sur, ma, femme, verrons, pour, prendre). With a slip of the press: 2 (après, dispositions). Proposed: 2 (*j'ai*, *mis*). `fraction_read` counts the firm groups only: 16 of 20 (80 %).

## Remaining gaps

- *J'ai mis* is proposed, not proved (above).
- What the writer "put", and where, is not said; nor who the writer and "R." are, nor what the "system" is.
- Sibling notices: none from 1 March to 31 October 1899. The OCR text of 242 issues was searched for runs of groups mixing letters and figures; the other two (26 May and 2 August) were looked at on the page images. A notice whose OCR is badly garbled could have been missed, and the months before and after were not searched.

## Escalation

- A second notice in the same system, before March or after October 1899, would settle *j'ai mis*.
- A person should check the transcription against the scan, above all `d13`, `731`, `1p925` and `d33p483t349s`.

An AI agent (Claude) did this work for the contributor; no person has checked it.
