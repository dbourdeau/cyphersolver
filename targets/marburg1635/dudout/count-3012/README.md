# marburg1635: count with the period decipherment, 30 December 2026

This is a recount, not a new reading. It applies Daniel Bourdeau's answer of 29 December in #4889 (a word counts as read when
it is written over the cipher or stands in a clear copy of the same message) to the 13 holes of the strict count of 24 December.

| Cipher lines of R4500 | Key alone | Key or decipherment | If *schall*, *der* and *uberbrachten* also count |
|---|---|---|---|
| 1-7 | 36 of 44 (81.8%) | 39 of 44 (88.6%) | 42 of 44 (95.5%) |
| 8-14 | 42 of 47 (89.4%) | 44 of 47 (93.6%) | 44 of 47 (93.6%) |
| Whole | 78 of 91 (85.7%) | **83 of 91 (91.2%)** | 86 of 91 (94.5%) |

The bar of 95 percent is 42 of 44, 45 of 47 and 87 of 91. By the second column no part reaches it.

## Whose work this rests on

Andrew Beling (ajbeling) found that image 0248 of HStAM 4 d Nr. 1218 (DECODE R4536) is a second copy with a decipherment of the
time over the signs, and had it copied by two blind AI readers. The word tables and the strict count are the project's own, of
24 December. We added only the comparison.

## Read with the decipherment (5)

| Word | The key gives | The decipherer has |
|---|---|---|
| zeit | seit | z written above his s |
| kan | krn (R4536), lgu (R4500) | a written above; the gloss of R4500 has *kann* |
| zumahl | zuhahl | *zuh / mahl* over R4536; the gloss of R4500 has *zumahl* |
| Maiestet | maiesten | t written above his n |
| fal | afl | *fal* written above |

His margin note says what the letters above are: "il y a aussy quelques fautes ... que j'ay corrigé par les lettres qui so[n]t
[mis?] au dessus des autres."

*Zumahl* is the weakest. On R4536 he left the h standing before *mahl*, so the word rests on the gloss of R4500 as one AI reader
copied it on 23 October (`../../texts/R4500_l01-07_reread_log.md`).

## Still holes (8)

- *dessen*, *nicht*, *allerhöchstg.*, *Baiern*: the decipherer copied the slip of the cipher (*dößen*, *nichan*,
  *allerhoecstge*, *uaieren*). A faulty word in his hand is not a word read.
- *Landtstand*: he wrote *Landts Hand*. The decision of 24 December stands.
- *schall*, *der*, *uberbrachten*: he wrote *schall*, *der* and *uber* above the line, and both readers have them. We keep them
  apart for three reasons: they stand side by side, so none has a sure word on both sides; for *uber* the signs give *rur*, and
  R4500 has other signs; and the gloss of R4500 has other words over this stretch (*insonderheit ... ihr ... gewalt ...
  beschwerlich*).

## Control

Twenty of the 78 words read by the key, drawn at random (seed 20261230): 19 agree with the decipherment. *Notturft* does not; its
letters there are partly struck and not made out. Over all 78 words, 66 agree and 12 differ, mostly by one blotted, struck or
missing letter (`words.tsv`). We took no word away for this.

Two of the 12 may deserve a look. For *fast begriffen* the decipherer has *[r]as ... begrir*, and the gloss of R4500 has
*observiren* over this stretch. The key tables say that r and f (2 and small 2) are not told apart on the images, so the f of
*fast*, *begriffen*, *notturft* and *Churf.* was chosen by sense. The f of *auf* is written above by the decipherer.

## Limits

- Not blind: the folder, with the decipherer's words, had been read before the rule was written. `RULE.txt` was hashed before the
  table was filled in (SHA-256 507c98d92c13d0a67220716c79c9c0b15544a336545323d35c7d3e4168aa2f69).
- The limit of one departure from the signs (test D) is ours, not part of the answer in #4889.
- We opened no scan. The decipherment is used as the two blind readers copied it. No person has checked this.

## Files

`RULE.txt`, `build.py` (writes the other three: `python3 -I build.py`), `words.tsv` (all 91 words), `control.tsv`, `result.txt`.

Prepared with Claude agents, for Brice Dudout.
