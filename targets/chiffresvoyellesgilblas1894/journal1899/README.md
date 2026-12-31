# Le Journal, notice headed "R.", 6 May 1899 (figures for vowels and l m n r)

This is the contributor's own folder (chikchikchak, PR #5618), sent in as `targets/chiffresvoyellesjournal1899`. We moved it here on 31 December 2026, because the key is the one of this folder and one key has one entry. Run the scripts from this subfolder.

Status: read in part, 31 December 2026: 11 of the 20 groups (55 %) come straight from the key. 7 are clear words in which an s is printed as a figure, and 2 (*j'ai mis*) are proposed; these 9 count as holes.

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

(`cipher.txt`, read from the scan.) On 31 December 2026 the AI agent compared all 20 groups again with the scan at full size (page 7,111 pixels wide). Every sign is printed clearly and is as given here, so the slips are in the print, not in this copy. The agent knew the text when it did this, and no person has checked it independently.

## Text

Émotion — maladie — guéri — système — en — [sûreté] — {j'ai} — {mis} — deux — [mots] — [sur] — toi — [sur] — ma — femme — [verrons] — [après] — pour — prendre — [dispositions].

*Émotion, maladie : guéri. Système en sûreté. J'ai mis deux mots sur toi, sur ma femme. Verrons après pour prendre dispositions.*

English: "Shock, illness: cured. System in safety. I have put in a few words about you, about my wife. We shall see afterwards about making arrangements." (`translation_en.txt`)

Marks: [ ] = a clear word in which one or more letters are corrected; { } = proposed: the print needs one changed sign in each word (below).

## The cipher

Nine letters are written as figures; every other letter is left as it is:

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| a | e (é, è) | i | o | u | l | m | n | r |

The vowels come first in their usual order, then the four consonants l m n r in alphabetical order. The whole key is in `key.tsv`; `scripts/decode.py` prints the decoding of every group.

The key is not new. The project already has it from two *Gil Blas* notices of 1894 (the folder above this one, issue #4972, bryceadams), which also points to later *Le Journal* notices in the same digits. I worked it out again from this notice before noticing that, so the two agree independently. In those notices s is always left plain.

## The letter s

In the key s is a plain letter, and it is printed so in `Syst272` (système) and at the end of `d33p483t349s` (dispositions). Elsewhere a figure stands where the word needs s:

| Printed | In |
|---|---|
| 3 | `3592t2` sûreté, `359` sur (twice), `74t3` mots, `v299483` verrons, the first s of `d33p483t349s` |
| 5 | `1p925` après |
| 8 | the second s of `d33p483t349s` |
| 1 | `731`, if it is *mis* |

I take these as the writer's s set as a figure, for three reasons: the figure is not always the same, s is plain twice in the notice itself, and s is always plain in the *Gil Blas* notices. So 3 has one value, i, and each of these words is a corrected word and a hole in the count.

One notice cannot rule out the other view, that the writer used 3 for s as well as i. Then *sûreté*, *mots*, *sur*, *sur* and *verrons* would be straight readings, 16 of 20 (80 %). The words are the same either way.

One more slip: `d33p483t349s` has 9 for 8 (n). The typesetter was setting groups that meant nothing to him, so such slips are expected.

## The groups `d13` and `731`

The print is clear at high zoom: `d13`, `731`. With the key they give *dai* and *mia*. Two slips turn them into *j'ai mis*: a j set as d, and the s of *mis* set as a figure, as happens to s all through the notice.

`scripts/pairs.py` tests this against the alternatives. It takes every pair of short words that comes before *un, deux, trois* or *quelques* in 12.6 million words of French books (22,596 pairs) and counts the signs that must change to get the print. None needs 0 or 1. Only two need 2: *ai mis* and *as mis*. *Dis-moi* ("tell me"), which the sense would also allow, needs 3, like 33 other pairs. *Tu as mis* would need a missing word, so *j'ai mis* is the reading. It stays a proposal: it rests on two assumed slips, not on the key alone (`results/pairs.txt`).

## Why the reading is right

- `scripts/check.py` tries all 362,880 ways of giving the nine letters a e i o u l m n r to the figures 1 to 9, leaving the other letters plain, and counts the groups that become French words (a word list made from French books, `fr.sp`). Taking 3 as i only, the key above makes 11 of the 20 groups words; no other assignment does as well (the next best makes 9, one assignment; then 8, eleven assignments). If 3 may also stand for s, 16 of the 20 groups are words.
- The key has an order (vowels, then l m n r), which a key fitted to noise would not have.
- The text makes sense as a whole: news of a recovery, a word on a "system" kept safe, and arrangements to come, from a married man.

## Counting

20 groups. Straight from the key: 11 (émotion, maladie, guéri, système, en, deux, toi, ma, femme, pour, prendre). Corrected: 7 (sûreté, mots, sur, sur, verrons, après, dispositions). Proposed: 2 (*j'ai*, *mis*). `fraction_read` counts the first kind only: 11 of 20 (55 %).

## Remaining gaps

- Groups `d13` and `731`, proposed as *j'ai mis* - blocker: too-short; two assumed slips, and only one notice.
- The 7 words with an s printed as a figure - blocker: too-short; a second notice by the same writer would show whether 3 stood for s in the key.

## Not known

- What the writer "put", and where, is not said; nor who the writer and "R." are, nor what the "system" is.
- Sibling notices: none from 1 March to 31 October 1899. The OCR text of 242 issues was searched for runs of groups mixing letters and figures; the other two (26 May and 2 August) were looked at on the page images. A notice whose OCR is badly garbled could have been missed, and the months before and after were not searched.

## Escalation

- [x] siblings: the two Gil Blas notices of 1894 have the same key; Le Journal of March to October 1899 has no other notice of this kind.
- [n/a] clear-pages: no clear copy of a newspaper notice is known.
- [x] known-keys: the key is the one of the two Gil Blas notices of 1894.
- [x] print: this project already had the key (issue #4972); no earlier reading of this notice is known here.
- [x] key-rebuild: all nine figures have a value; all 362,880 orders were tried.
- [x] retry: the nine words that count as holes were looked at again on the scan by the contributor's agent.

Could still be done:

- A second notice in the same system, before March or after October 1899, would settle *j'ai mis*.
- A person who has not seen the text should copy the notice from the scan.

An AI agent (Claude) did this work for the contributor; no person has checked it.
