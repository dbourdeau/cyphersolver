# Catalogue 3900: Wellcome MS.105, f. 101v col. 2, cipher words in four Latin recipes

Status: read in part (6 of 9 cipher words read with nothing supplied; 43 of 44 cipher signs have a key value). Three
holes: one letter the scribe left out, and the two plant words of the last recipe. Follow-up of 17 Dec 2026 (after the
review of #2594): the front-flyleaf sign list is the scribe's alphabet; it gives SX = r, so the plant words now read
ru#ias r[o]sas; one sign (SH) still has no value and the o of rosas is not written, so both stay holes. Three holes is one over the
short-text floor of two (README Conventions, 19 Nov 2026), so the class is read in part.

## What it is

Wellcome Collection MS.105 is a German medical miscellany copied before 1435. On f. 101v, column 2, a 15th-century hand
added four short Latin recipes. The instructions are in clear Latin, but the words that say what the recipe is for and,
in the last recipe, what goes in it, are written in an invented sign alphabet: breasts, milk, teeth, eyes, and two plant
names. Hiding only the key words of a remedy is a common habit of medieval recipe writers, who did not want a casual
reader to use (or misuse) the cure.

## The system

Simple substitution, one invented sign per letter, word spaces kept (key.tsv). Fourteen signs occur; thirteen have a
value.
Several signs look like ordinary figures or letters (8 = a, 2 = d, a crossbarred A = c, an upward arrow = s), which is
why the L09 initial needed a blind check: it is a plain-script capital A, not one of the cipher signs.

## Reading

See reading.md and translation.md. Method: in Recipe 1 the words around the cipher ("inflatas propter nimium ...",
"unge capita ...rum") make the cipher words breasts and milk, which fix a, c, d, i, l, m, s. Those seven signs alone give
d____s, _c_l_s and ___ias in Recipes 2-4 before any other value is set (control.py, part 2); dentes and oculos complete
them and match their recipes (alum and salt held on the aching place; rose water on the eyes at night). The scribe wrote
"Ad" once in clear script and once (L09) as a clear capital A followed by the cipher word "dentes", sharing the d.

## Transcription doubts

- L09 sign 1 - read: clear capital A (not a cipher sign); checked: image (blind sheet WB items 1-3, 5, crops of f. 101v), decode (the six signs that follow give dentes); same letter-form as the capital of the clear "Ad" in L18, different from the crossbarred c-sign and from the s-arrow, with the same left flourish. The cipher word that follows has 6 signs (WB item 4).
- L01 word 2 (mam[i]llas) - read: 7 signs, m a m l l a s, the scribe left out the i that L08 has; checked: image at x4 (no stroke between the second m and the l), decode (mamllas against mamilla of L08); the i is supplied and counted as a hole.
- L01 struck-out false start (4 signs, "mall") - read: not counted; checked: image (struck through), decode (the four signs give m a l l, a false start of mamillas).
- L24 signs SX (twice) and SH - read: SX = r, SH no value; checked: image (blind sheet WF items 1-4, 6), decode (ru#ias rsas). SX is a round circle with a cross, unlike the barred oval of o in L18, and is the flyleaf's r.
- The two a-signs of L01 and L03 - read: the same sign; checked: image (blind sheet WB item 6, check item), decode (ad, lac).
- L24 sign 2 - read: u (SV); checked: image (blind sheet WF item 5, same letter-form as the u of "oculos"), decode (ru#ias).
- none other: every other sign of the nine words was compared with the image by Claude and gives the decode shown.

## The front-flyleaf sign list (scan b32892378_0004)

Under the clear words "per del" at the upper right of the front flyleaf there are two lines of 21 invented signs
(flyleaf.tsv). Brice Dudout looked at them first (report on PR #1027, 2 Dec 2026, as summarised in the catalogue entry:
they share forms with 101v, probably a sign inventory, and 36 a-z orderings gave nothing). Read as the medieval Latin alphabet a b c d e f g h
i k l m n o p q r s t u x, the list puts every 101v sign it contains at its letter's place: a, c, d, n, o, s, t, u (8 of
8; flyleaf.py: 100,000 random orders of the same signs give at most 5). The other four 101v letters (e, i, l, m) have a
different form in the list. So the list is the scribe's alphabet, in a slightly different version from the one used on
101v. Its 17th sign, a circle with a cross, is r; WF item 3 matches it to L24's SX. Its b (a T), f (y) and g (a dagger)
are not SH (WF items 1, 4, 6). The forms identified as 101v signs are Claude's reading of the image, except a and r,
which were blind-checked (WF items 7 and 3); item 5 checked only that the u of the last recipe is the u of "oculos".

## Remaining gaps

- L24, first plant word ru#ias - blocker: too-short; sign SH occurs once on the page and in no other word, and is not among the forms of the flyleaf alphabet checked blind (b, f, g; blind sheet WF) or by eye, so nothing fixes its value. "rubias rosas" (red roses, as in the clear rose recipe above it) fits the sense but would need SH = b; the reader matched SH to the l-sign of "oculos" (a difficult call), which gives "rulias", not a word.
- L24, second plant word r[o]sas - blocker: illegible; the o is not written on the page (as the i of mam[i]llas), so no sign can supply it; it is counted as a hole by the read rule.
- L01 mam[i]llas - blocker: illegible; all 7 written signs are read, but the i is not written (checked at x4); the supplied letter is counted as a hole by the rule, so the word stays a hole.

## Escalation

- [x] siblings: ff. 102r-102v (the recipe continues on 102r col. 1) have no cipher; the only other invented signs in the manuscript are the front-flyleaf list (above).
- [x] clear-pages: the clear Latin of the four recipes was used to fix the key (Recipe 1) and to test it (Recipes 2-3); no clear copy of the cipher words exists in the volume.
- [x] known-keys: the flyleaf list, used as a key, gives r for SX; SH is not among its forms as checked blind (b, f, g) or by eye (the other unused forms: e gate, h P, i oval, k boxed 8, l circle, m D, p lollipop, q acorn; the faint x at the page edge is not compared).
- [x] print: none; the recipes are unpublished (PRIOR_ART.md: Wellcome catalogue, the repository, web searches).
- [x] key-rebuild: SH appears once; no other word on the page contains it, so no second word can fix its value.
- [n/a] retry: no new value to retry with; an expert in 15th-century German recipe hands could say whether SH is a b (or l) written fast, and a second blind reader for WF items 1 and 2 would also help.

## Checks

- `python3 replay.py --write`: 9 cipher words, 3 with a hole, 6 read with nothing supplied; decryption.txt written.
- `python3 docs/_replay.py wellcome105 --check`: see the PR.
- `python3 control.py`: key.tsv 6/6 fully read words, 5000 random keys mean 0.009, max 2; held-out split as above.
- `python3 flyleaf.py`: 8 of 8 shared signs at their alphabet place; 100,000 shuffled orders max 5.
- Blind sheet WB (williams_blindcheck_20261217): key hashed and stored on Drive before the sheet; reader 1 answered all
  6 items as expected, check item included.
- Blind sheet WF (williams_blindcheck_20261217, keys_WF.json): key hashed and stored before the sheet; 7 items on the
  L24 signs, 5 against the flyleaf and 2 against *oculos*: SX matched the flyleaf r, SH is not its b, f or g, check item right.

## Who

William L. L. Williams V (williamsv) directed the work and read sheets WB and WF blind. The Gemini agent (Google) made the first
transcription and key; Anthropic Claude Opus 5.5 (lead) checked them on the image, built the blind sheets WB and WF, and wrote this
folder.
