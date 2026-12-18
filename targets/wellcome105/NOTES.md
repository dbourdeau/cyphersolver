# Catalogue 3900: Wellcome MS.105, f. 101v col. 2, cipher words in four Latin recipes

Status: read in part (6 of 9 cipher words read with nothing supplied; 41 of 44 cipher signs have a key value). Three
holes: one letter the scribe left out, and the two plant words of the last recipe. Three holes is one over the
short-text floor of two (README Conventions, 19 Nov 2026), so the class is read in part.

## What it is

Wellcome Collection MS.105 is a German medical miscellany copied before 1435. On f. 101v, column 2, a 15th-century hand
added four short Latin recipes. The instructions are in clear Latin, but the words that say what the recipe is for and,
in the last recipe, what goes in it, are written in an invented sign alphabet: breasts, milk, teeth, eyes, and two plant
names. Hiding only the key words of a remedy is a common habit of medieval recipe writers, who did not want a casual
reader to use (or misuse) the cure.

## The system

Simple substitution, one invented sign per letter, word spaces kept (key.tsv). Fourteen signs occur; twelve have a value.
Several signs look like ordinary figures or letters (8 = a, 2 = d, a crossbarred A = c, an upward arrow = s), which is
why the L09 initial needed a blind check: it is a plain-script capital A, not one of the cipher signs.

## Reading

See reading.md and translation.md. Method: in Recipe 1 the words around the cipher ("inflatas propter nimium ...",
"unge capita ...rum") make the cipher words breasts and milk, which fix a, c, d, i, l, m, s. Those seven signs alone give
d____s, _c_l_s and ___ias in Recipes 2-4 before any other value is set (control.py, part 2); dentes and oculos complete
them and match their recipes (alum and salt held on the aching place; rose water on the eyes at night). The scribe wrote
"Ad" once in clear script and once (L09) as a clear capital A followed by the cipher word "dentes", sharing the d.

## Transcription doubts

- L09 sign 1 - read: clear capital A (not a cipher sign); checked: blind sheet WB items 1-3, 5: same letter-form as the
  capital of the clear "Ad" in L18; different from the crossbarred c-sign and from the s-arrow; it has the same left
  flourish. The cipher word that follows has 6 signs (WB item 4).
- L01 word 2 (mam[i]llas) - read: 7 signs, m a m l l a s, the scribe left out the i that L08 has; checked: image at x4
  (no stroke between the second m and the l); the i is supplied and counted as a hole.
- L01 struck-out false start (4 signs, "mall") - read: not counted; checked: image (struck through).
- L24 signs SX (twice) and SH - read: no value; checked: image. SX is a round circle with a cross, unlike the barred oval
  of o in L18.
- The two a-signs of L01 and L03 - read: the same sign; checked: blind sheet WB item 6 (check item).
- none other.

## Remaining gaps

- L24, the two plant words #u#ias #sas - blocker: no-key-material. SX and SH occur nowhere else in the manuscript (ff.
  102r and 102v have no cipher). "rubias rosas" (red roses, as in the clear rose recipe above it) fits the sense and the
  known signs, but SX and SH have no outside value, so both words stay holes.
- L01 mam[i]llas - not a gap on the page (all 7 signs read); the supplied i is counted as a hole by the rule.

## Checks

- `python3 replay.py --write`: 9 cipher words, 3 with a hole, 6 read with nothing supplied; decryption.txt written.
- `python3 docs/_replay.py wellcome105 --check`: see the PR.
- `python3 control.py`: key.tsv 6/6 fully read words, 5000 random keys mean 0.009, max 2; held-out split as above.
- Blind sheet WB (williams_blindcheck_20261217): key hashed and stored on Drive before the sheet; reader 1 answered all
  6 items as expected, check item included.

## Who

William L. L. Williams V (williamsv) directed the work and read sheet WB blind. The Gemini agent (Google) made the first
transcription and key; Anthropic Claude Opus 5.5 (lead) checked them on the image, built the blind sheet, and wrote this
folder.
