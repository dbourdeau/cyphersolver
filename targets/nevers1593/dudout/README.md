# nevers1593 (dudout/): a blind shape plate on six figures, four Pisany letters in key no. 46, and a held-out test

Status: read in part (f. 209: 27 of 36 cipher words sure, 75.0%; f. 168: 90 of 109, 82.6%; Brice Dudout, 29 Nov 2026).

This folder adds to Daniel's `targets/nevers1593`. None of his files is changed. Key no. 46 (`../key46.txt`) and the
decoder (`../decode46.py`) are used as they are.

## 1. Blind shape plate on f. 168 and f. 209 (28 Nov 2026)

The NOTES say the holes left in both letters come from figures that are close in the copyist's hand (1/7, 0/8, 3/5,
2/9). We put six of them on a blind shape plate. The plate was built and scored by AI agents (Claude). Brice Dudout
(human reviewer) answered it on 28 Nov. Each question showed one boxed figure next to real examples of each candidate
shape from sure places of the same pages. No value or word was shown. Three hidden controls of known answer were mixed in,
and all 3 passed. The selection rule was written and hashed before the plate was built
(`plate_2811/REGLE-SELECTION.md`, in French; `REGLE-SELECTION.sha256`). Images: Gallica, source gallica.bnf.fr / BnF
(fr. 3986 = btv1b9060631k f332; fr. 3985 = btv1b90606498 f419). No image or crop is included here.

| place | answer | effect |
|---|---|---|
| T1 f. 168 l. 2, figure after 82̄ | 7 with a bar (7̄) | still no word, stays `[...]` |
| T2 f. 168 l. 3, 27̄ | 7 | copyist's slip for 29̄ *ou* confirmed; stays a hole |
| T3 f. 168 l. 5, "10" | 0 | stays unread |
| T4 f. 168 l. 7, "51" | 57 | *a Gondi* read |
| T5 f. 209 passage 2, "61" | 65 | *alat* (allât) read, nothing supplied |
| T6 f. 209 passage 3, "11" | 15 | *volont[é]*: the u is carried, the é is still supplied |

Files: `plate_2811/` (rule, answers `reponses-nevers1593-2811.json` with `SHA256-reponses.txt`, the key of the plate
revealed after the answers `key-revealed-cle-PRIVEE.json`, `results.tsv` in English, `RESULTAT.md` in French).

New transcriptions with the answers applied, and nothing else: `ct_3986_f168_r3.txt` (from `ct_3986_f168_r2.txt`) and
`ct_3985_f209_r2.txt` (from `ct_3985_f209.txt`; passage 3, second line, also aligned on the figures of NOTES, which the
image shows, see `reading_f209.md`). Decryptions, unedited output of `../decode46.py`: `decryption_f168_r3.txt`,
`decryption_f209_r2.txt`. Readings with English: `reading_f168.md`, `reading_f209.md`. Word-by-word count:
`count_words_2911.tsv` (made by `count_words_2911.py`).

**Count** (cipher words only, sure words only, README rules of 14 and 19 Nov 2026):

| letter | cipher words | sure | holes | before the plate |
|---|---|---|---|---|
| f. 209 (8 Sept 1593) | 36 | 27 (75.0%) | 9 | 26 (72.2%) |
| f. 168 (14 Oct 1593) | 109 | 90 (82.6%) | 19 | 89 (81.7%) |

Neither letter reaches 95%. f. 209 is under 40 words, but has 9 holes, so the short-text floor (2 holes) does not apply.
Both build sentences with holes: we count them read in part. The class in `profile.json` is left to the reviewer.
In f. 168, the three places where 24 stands for 34 (a) are counted under the one-digit rule of 14 Nov 2026 (surviving
period key, one digit, inside a word, seen on the image in the re-read of 22 Oct 2026).

## 2. Four letters from Pisany to Nevers in key no. 46, with the office's decipherment

`../NOTES.md` says key no. 46 covers only the two Nevers-to-Pisany copies, and that there is no second witness. Satoshi
Tomokiyo's Nevers page (Cryptiana, key no. 46) lists more letters in the same key, and the BnF finding aid gives four of
them as "avec chiffre et déchiffrement" (letters FROM Pisany TO Nevers):

| letter | shelfmark | Gallica |
|---|---|---|
| Verona, 13 Jan 1593, two expeditions | BnF fr. 3983 nos. 3-4, ff. 11 and 13 (Tomokiyo writes "fr. 3883", a typo) | btv1b9059406b views 23-24 (f. 11r-v), 27-28 (f. 13r-v) |
| Padua, 23 Mar 1593 | fr. 3983 no. 81, f. 169 | btv1b9059406b views 297-298 |
| Desenzano, 14 June [1593] | fr. 3646 no. 17 | not online |
| Bologna, 11 Nov 1593 | fr. 3646 no. 30 | not online |

They carry the office's interlinear decipherment, so their content is existing (contemporary), not a new reading. They
show the habits of Pisany's cipher clerk, the nearest thing to a second witness for f. 209 and f. 168. We have not read
them yet (only f. 13r was used, below).

## 3. Held-out test of key no. 46 on f. 13r (issue #1023): FAIL

Frozen before measuring, with `freeze.py` of #1014; the manifest hash was posted on #1023 before the single measurement.
Files in `heldout_f13r/` (prereg and addendum in French): `MANIFEST_v1.sha256` (SHA-256
`32115376477f32c17d842af127aa20f064e6b869c39a2a45d51a99c94df0c4d1`; `shasum -a 256 -c MANIFEST_v1.sha256` in that folder
checks the 9 files), `PROTOCOL_v1.json`, `PREREG.md`, `ADDENDUM-1.md`, `gel/` (key, the 282 cipher groups of f. 13r, the
office's interlinear decipherment as reference, image provenance), `tools/`, `mesure/MESURE-f13.json`, `horodatage.txt`.

Result: character agreement S = 0.613; 200 controls, best 0.276, mean 0.164. The criterion (S >= 0.85 and S >= best
control + 0.30) is not met: FAIL. Word agreement 0.20 (reported, not decisive). The key carries the right values for much
of the text (*auuergne*, *languedoc*, *guienne*, *angleterre*, *resolution*), far above chance, but not to the level set.
The deviations declared in advance (one transcription pass with uncertain bars, a reference with gaps) are the likely
causes; we cannot tell them apart from a fault in the key. The key is not claimed validated on this letter, and f. 13r is
spent for this test. The readings above use key no. 46 as the archive gives it; they do not depend on this test.

## Credits

- Satoshi Tomokiyo (Cryptiana): identified key no. 46 as the key of the Pisany letters and listed its letters.
- Contemporary: key no. 46 (BnF fr. 3995 f. 87); the office's interlinear decipherments of Pisany's letters.
- Daniel Bourdeau (with Claude): transcription of the key, the two letters and their first readings.
- Brice Dudout: blind shape plate (plate 105, 28 Nov 2026). Brice Dudout (with Claude): the plate, the recount, the
  location of the Pisany letters, the freeze and the measurement.
