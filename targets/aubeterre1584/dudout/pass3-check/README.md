# aubeterre1584: shimakaze-maker's third pass (PR #3056) checked on the images

**Credit first: the corrections below are [@shimakaze-maker](https://github.com/shimakaze-maker)'s**, proposed in
[PR #3056](https://github.com/dbourdeau/cyphersolver/pull/3056) (commit ed28ddfc), an AI-assisted pass over this letter
and two others in the same cipher. We checked every value that differs from `../../key.tsv`. They hold, and one
of our own values was wrong: `7z` is a null, not "prince".

State unchanged: **decoded, not read**. Nobody but the authors has read the decode against f. 69r, and the two held-out
tests of this folder are neither re-run nor re-scored.

## Result

| cipher words, division of f. 69r | sure | total | |
|---|---|---|---|
| before (`../../key.tsv`, `../../texts/transcription.txt`) | 51 | 77 | 66% |
| after (`key_checked.tsv`, `transcription_checked.txt`) | 74 | 76 | 97% |
| after, without the six values known only from f. 69r (BB, X8, UU, c, DM, BT) | 66 | 76 | 87% |

A word is sure when the key gives all its letters with no stray sign. This is not a blind measurement: f. 69r gives the
whole text and was known to us. It counts how much of that text the key now produces by itself. In the last row the
two BT signs, which stand between words, are not counted as holes.
Two holes remain: the blot inside "monsieur" (f. 68v l. 4) and the two signs after "doute" (l. 17), which have
nothing opposite them on f. 69r.

## What was checked

Each value and where it was seen: `key_checked.tsv`.

- **Period gloss over the same sign**: AT = que, XB = Roy, 4t = Mais, 4= = car, mh = h.
- **Same sign in another letter, value given by the words around it**: f = b, a = pour, A = qui, VE = faire.
- **Nulls**: 7z (inside "solicita[7z]tion"), EQ (inside "ca[EQ]che"), TO3, XS, H1.
- **Only f. 69r supports them**: BB = prince de Condé (once), DM = o (twice), BT = null (twice).
- **Signs re-read in f. 68v**: a bar in l. 6 and none in l. 9; d, not il, in l. 16; "faillir. Mais ie" in l. 17;
  "que le Roy le trouuast bon" in l. 18; clear "et" at the end of l. 14.
- Seven values that this letter does not use (g, second h, x, second q, first p, last r, Roy de Navarre) are added too.

## Where we differ from PR #3056

1. **The sign for "Mais" is not a plain 4.** On f. 68v l. 8 it has a short tick on the right arm, as in the sign glossed
   "Mais" on fr. 15567 f. 71r l. 10. Plain 4 is glossed a on l. 15 of that page. The PR describes the tick there but
   not here. The value stands and is firmer: two shapes, two values.
2. **The last sign of f. 68v l. 15 is H1, a null, not u.** The period glosses run s, a, s, e, skip it, and go on with the
   next line. The text is then "aseurer", not "aseu-urer".
3. **One more witness for a = pour**: fr. 15567 f. 71v ll. 15-16, "sasemblent pour partir" (the PR reads the sign as a).

## Doubts

- XS is a null here, but on fr. 15567 f. 71r l. 13 a very similar sign stands under or beside the gloss "de Na(varre)".
  The PR notes this too.
- H and H1 differ only by their slant, and the H of fr. 15567 f. 71r l. 6 is in between.

## Method

The decision rule was written and hashed before we opened any image (`DECISION_RULE.fr.md`, in French, sha256
eaa69c5527bb5b90e713b1108822671b64d56f4e7ddbd30f5212cc6f8e01179d; no outside timestamp). We had already read the PR, so
the check was not blind. We did not run the PR's scripts. Claude Opus 5.6 did the work for Brice Dudout on 23 Dec 2026.

Images: BnF fr. 15568 views 76-77 (btv1b9063927n), fr. 15567 views 77-78 (btv1b90639282), fr. 15566 view 86
(btv1b9063929g). Source gallica.bnf.fr / BnF. None is included. The base table is S. Tomokiyo's
"Aubeterre's Cipher" (Cryptiana).

Nothing outside this subfolder is changed. `../../key.tsv` therefore still has 7z = prince.
