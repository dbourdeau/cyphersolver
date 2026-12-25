# Word count of K 255 against its period decipherment: protocol

Written 24 December 2026, before the held-out measure and before the full count. The scripts were adjusted on pages 189
right, 190 left and 191 left only; their word lists were looked at. The hashes in `FREEZE.sha256` are local: nothing was
posted before the measure, so they are a notice and not a public freeze. The earlier page-level scores of the two
held-out pages (Kvant, the 11 December replay, PR #2619) were known.

**Text.** Kvant's corpus D as it stands. No image was opened. Only the words written in cipher count: the clear words
(`KLAR` rows) are left out on both sides. French enclosures (178 right to 180, 207 right to 209) are not counted here.

**Key.** One value per code, in this order: Bender 1712 key, K1710, sure one-code words of Stenbock's petition of 1714,
Kvant's key of K 255, then values voted by the word alignment (rules in `build_key.py`). 183 is the numeral 1, *en* or *ett*.

**Alignment.** Each group takes a stretch of the period text, in order (`align.py`), page side by page side.

**Grades, one per word of the period text.**
- A: the groups, each with a supported value, spell the period word. Supported = the value stands in a sibling key, or
  words on at least two other pages need it. The page being counted never supports its own value.
- K: the groups, all supported, spell another word, and that word is either confirmed (grade A spelling) on two other
  pages, or in the repository's Swedish word list (4 letters or more) and no more than half different from the period word.
- P: near (one letter, or a quarter of the word), or a value without support.
- H: everything else, codes without a value and words left without groups included.

Same word: spelling variants listed in `align.orth` (w/v, i/j, c/k/ck, z/s, ey/ej, doubled letters, h after a vowel).
**Read = A + K.** P and H are holes. A period word that the key does not confirm is not counted as read even when the
transcriber was sure of it, because the transcription of the small interlinear hand is weak; that figure is given apart.

**Held-out measure, once.** Pages 178 left and 192 right, with a key built without them; 200 keys with the values
shuffled inside the code bands 0-98, 99-182, 183-315 and 316 up. Passed if the read share is at least 0.30 above the best shuffled key.

**Full count.** All Swedish page sides, key built on all of them, support always from other pages. State of the text:
95% read, 80% the tier with open avenues, under 80% not read. Sentences are not judged by this count.

## Deviation (24 December 2026, after the full count)

The first full count (`count_band45.out`, 3,087 of 5,316 words) showed the alignment lost on five page sides (181 left,
200 left, 202 left, 204 right, 207 left): the period text ran further from the expected diagonal than the 45 letters
allowed, and the key's text stood several words away from the same words in the period text. The band was widened to 160
letters for every page. Nothing else was changed: key rule, grades and word list are as frozen. The held-out measure of record is
the first one (`heldout_band45.out`); the one with the wide band (`heldout.out`) is a rerun and has no weight of its own.

`frozen/` holds the four files as hashed in `FREEZE.sha256` (`shasum -a 256 -c ../FREEZE.sha256` from that folder); they ran from this folder.
