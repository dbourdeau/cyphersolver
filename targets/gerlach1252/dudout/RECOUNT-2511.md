# gerlach1252: blind sign plate 2511 (figure-4 shapes of pp.8, 9, 10, 13) and recount

Brice Dudout with Claude, 26 Nov 2026. Nothing in `reading.md`, `transcription.txt` or `decryption.txt` is edited. The
changes are in `planche-2511.patch`, for you to apply if you agree.

## 1. What was asked

The three figure-4 shapes of this hand (4L = l, open; 4R = r, closed with a point; 4U = u, closed with a flat foot) are
the main source of doubt in the transcription. On 14 Nov they were settled on the image for p.7 only. This plate asks
about ten doubtful figure-4 signs on pp.8-13 whose shape decides a word. The rule (`sign_check_2511/REGLE-SELECTION.md`,
English summary `RULE-2511.md`) was hashed before any crop was cut.

Each question showed one boxed sign, its line, and four options: 4L, 4R, 4U and ZX (z, a cross with a flag that looks like
a 4). Each option was shown by two sure examples from the same pages. No value and no word was shown. Three hidden
controls (SQ, heart, X) had no look-alike among their options. Reader: Brice Dudout, one pass, 26 Nov 2026, no remarks.
He is not independent of the project, but he saw only shapes.

Images: Wellcome Collection MS.309 (b19695561), IIIF, Public Domain Mark. The crops shown on the plate are in
`sign_check_2511/crops/` (`T*_big`, `T*_ligne` = question; `K*` = control; `opt_*` = option examples). The boxes are
in `scripts/centers.py`, in full-size pixels.

## 2. Answers (`sign_check_2511/results.tsv`)

- Controls: 3 of 3 passed.
- 8 of 10 targets get the shape the word needs. They are now read on the shape:
  - p.8 L12: *thue*
  - p.10: *dulcis* (L02), *pulwer* (L09), *heilet* (L15)
  - p.13: *rauch* (L12), *feber* (L24), *und* (L25)
  - p.13 L23: the sign was transcribed 4R with no doubt mark, which gives *gereget*. The emendation in the reading
    was *[geleget?]*. The answer is 4L, so *geleget* is now read on the shape, and the transcription changes 4R to 4L.
- p.9 L10 *dr?iten*: the answer was "none / other shape". This is not conclusive, so nothing changes.
- p.8 L24 *r?ei(be)*: the answer is 4U (u), not the 4R that *reibe* needs.
  - The word stays a hole and the transcription is not changed. *reibe* rests on sense alone: it repeats "Reibe dise
    drei stuke" of p.8 L08. It stays probable.
  - On the crop, a brown stain covers the foot of the sign, and the foot is what tells 4R (point) from 4U (flat). We
    read this answer as a limit of the image, not as evidence against *reibe*. It needs a second look.

## 3. Recount

There are two counts below. Both are given because `profile.json` uses the first.

**a) README word rule, as used in `profile.json`.** A word with a `?`, a bracket or a hole counts as not read.
Before: 1,260 of 1,394 = 0.904. After: the 8 words leave the hole list, so 1,268 of 1,394 = **0.910** (90.96 %).
*gereget [geleget?]* is counted as one word. If it was counted as two tokens at integration, the result is 1,267 of
1,393, which is also 0.910.

**b) Daniel's 95 % rule, words read by sense, with each class counted** (`recount_2511.py`, our conventions in its
header). There are 1,355 words once the contributor's notes and marginal notes are left out and an emendation is
joined to its word. The whole text is far over 300 characters.

| class | before | after |
|---|---|---|
| sure | 1,253 (0.925) | **1,261 (0.931)** |
| {probable}: a `?` value taken from sense | 64 | 57 |
| [restored]: supplied letters or emendation | 29 | 28 |
| ‹unresolved› | 9 | 9 |
| read by sense (sure + probable + restored) | 1,346 / 1,355 = 0.993 | 1,346 / 1,355 = 0.993 |

- The plate moves 8 words from probable or restored to sure. The share read by sense does not change: it was already
  0.993 on this count.
- By page, read by sense: p.9 is 0.946, because of the stain at L21-25. p.40 is 0.972. Every other page is 0.989 or more.
- The nine unresolved words are *d?e?r?*, the stain *[…stain…]*, *chen*, *[…]et* and *ges[…]chet* (p.9 L21-24), *[dwe]*
  (p.9 L25), *gu[hole]n* (p.10), *[?]an* (p.16) and *e?an* (p.40). The gaps of unknown length on p.9 are not counted
  as words.
- Limit: "read by sense" counts the contributor's `?` words as probable. He marked a doubtful sign, not a doubtful word.
  At integration you chose the stricter README rule for this target, and that is the rule used for `read_share`.

`profile.json`: `read_share` and `fraction_read` 0.904 to 0.910 under the same README rule, with one sentence added to
`fraction_read_source` and `last_date` set. `state` and `read` are left at "read in part". pp.20-178 are not read, and
pp.124-160 stay "decoded, not read".

## 4. After the patch

- `verify_dudout_20261114.py` on the patched files: 348 of 348 lines decode identically.
- Doubtful figure-4 signs: 24 to 17.
- Doubtful signs in all: 96 to 89.

## 5. Left open (a possible plate b)

- p.8 L24 *r?ei(be)*: second look, with an example of 4R and of 4U whose foot is stained or faded.
- p.9 L10 *dr?iten*.
- 13 more doubtful figure-4 signs, outside stains (17 are left after the patch; the other four are the two above,
  *all?er* and *d?e?r?*, both in stains):
  - p.7 *rur?et*
  - p.10 *mi?rr?ha* and *m?er?*
  - p.16 *n?u?r?*
  - p.107 *l?angk*
  - p.112 *anderthal?be*, *al?le*, *u?nd* (L02 and L05), *dr?eisi[g]?* and *stu?nden*
  - p.115 *fl?ussigck*
  - p.177 *drau?f*
- Not on any plate: *all?er* (p.9 L19, stained), *d?e?r?* (p.9 L21, stained), *z?ehen* (p.13 L18, edge cut), *w?an* (p.9 L08, stained), and
  *einem?* / *nim?* (end of line, on the ruling).
