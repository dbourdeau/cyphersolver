# idiaquez1577: Juan de Idiáquez and Pedro de Mendoza to Philip II, Genoa, 24 November 1577 (catalogue 754, AGS Estado 1410,115), cipher read in part

> Moved on 31 December 2026 from `targets/idiaquez1577` into `targets/genova1580/idiaquez1577` (one key, one entry: the Genoa table of 1577 is Cp.30). The entry in force, with its profile and page, is [`targets/genova1580`](../NOTES.md). The profile of this folder as it stood is kept as `profile_before_merge.json`. The notes below are the record of the work here.

Status: read in part, open avenues. Folder integrated 13 Nov 2026; page written 23 Dec 2026. Images 3-6 (78 cipher lines) were transcribed on 23 Dec 2026 (`dudout/images_3_6/`); the whole cipher is read in part (650 of 703 words, 92.5 %: 640 by the frozen key alone, the rest with two sign rules tested on another letter, 27 Dec 2026). Two letters of August 1581 with the same table, EST,LEG,1414,101, are read (906 of 947 words, 95.7 %; Carlos Ortega, issue #5492, 30 Dec 2026; `sfondrato1581/`). Three letters of Juan Andrea Doria of September 1577, EST,LEG,1410,137-139, are read (713 of 722 words, 98.8 %; Brice Dudout, PR #5544, 31 Dec 2026; `doria1577/`). All these texts together: 2,269 of 2,372 words (95.7 %). The state stays read in part, because 1410,115 is under 95 %.

## Document

- Archivo General de Simancas, Estado, leg. 1410, no. 115 (PARES 3577720): "Carta cifrada de Juan de Idiáquez y Pedro
  de Mendoza, embajadores en Génova, a Felipe II, rey de España, sobre la llegada del tercio de Lope de Figueroa a
  Lombardía". Genoa, 24 November 1577 (dated in clear on image 6). 4 folios, 8 images; signed by both ambassadors.
- Images: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3577720 (viewer
  `catalogo/show/3577720`). Not copied into the repo.
- Image 1: address and two paragraphs in clear (the King's letters of 16 and 21 October; troops leaving Flanders; Lope
  de Figueroa's tercio in Lombardy; the troops of Naples to embark on the 15th), then 4 lines of cipher. Images 2-6:
  cipher, 104 lines in all, with the clear close and signatures on image 6. Images 7-8: address leaf and docket.
  No decipherment is filed with the letter (none on the images; the PARES description has no note of one).

## System and key

The 1577 Genoa embassy syllabary that Brice Dudout rebuilt for `targets/genova1580/perez1578/` (K_P2, from cipher/"descifrada"
pairs of AGS Estado 1410 and validated by him on the fresh pair 1410,65-66): a numeral is a consonant (6 d, 7 c, 8 b,
11 g, 12 h, 15 l, 16 m, 17 n, 20 p, 21 qu, 22 r, 23 s, 24 t, 25 v, 28 y, 29 z, 33 fr, 35 pr...), a mark after it is the
vowel (cross a, dot e, 6-loop i, hook o, stroke u), the bare numerals 10, 4, 2, 18, 1 are the vowels a, e, i, o, u,
and marks above add n (caret), s (bar), r (check) or l (tick). Code groups carry a small cross above: 145 = V.Md.,
8 + hook = Señoria, 6 + hook = republica.

**This table is Cp.30** (added 31 December 2026). The Genoa table of 1577, as completed in PR #5544 (Doria, 1577), and the cipher Cp.30 of `targets/genova1580` are one cipher: all 57 consonant and vowel signs that both key files hold have the
same value, 28 code words are in both, and none differs (script comparison in the review of PR #5570). `targets/genova1580/mendoza1581/key-additions.tsv` has more codes for words, in alphabetical order; they were not tried on the letters of
this folder. The older `key_frozen.tsv` here differs only in rare signs that later letters corrected (14, 26, 34, 2).

`key_frozen.tsv` is K_P2 as published on origin/main, with only the changes his own notes give for the Genoa table
(8 = b, not g as in Pérez's hand; Pérez-only values dropped). It was frozen (SHA-256 in `key_frozen.sha256`) before
this letter was decrypted, and nothing in it was learnt from this letter. `key.tsv` = `key_frozen.tsv` (no values were
added afterwards). Signs this letter shows that the key does not give: a tilde over 33 (twice, in *frances(es)*), an
underline under 31, 30 and 35 (three times; by sense it may turn *r* into *l*: *excluydo*, *exemplar*), a small 2 over
7+ and over 6 + hook, and a dot after the bare vowel 2. One value looks different from K_P2: 35 + hook is *pri* (once,
in *principales*) where the key gives *pro*. It is marked as a repair in the reading, not added to the key.

## Held-out test

The whole passage is held out: the key was built by another contributor on other letters. `scripts/heldout.py`
compares the mechanical decryption of each line with the read text: frozen key 97.0% of characters and 91.0% of the
122 words of three or more letters (111 of 122); 200 control keys (100 with consonant values permuted, 100 with vowels and vowel
marks permuted) at most 92.2% characters and 74.6% words, mean 8.0% words. The frozen key is above every control. The
reference is our own reading, so this is not independent of the key; the stronger evidence is that a key made on
other letters gives coherent Spanish on 26 lines it never saw, with 173 of 187 words verbatim.

## Reading

`reading_1410_115.md` (running text in Spanish), `marked_1410_115.md` (line by line against the signs, every departure marked), `translation_1410_115.md`. Cipher of images 1-2 only (26 of 104
cipher lines). Words: 187 cipher words; 173 verbatim from the signs (92.5%; 169/183 = 92.3% without the 4 code-group
occurrences, which are 3 distinct groups: V.Md. twice, Señoria and republica once each), 3 with a marked repair,
3 guesses, 8 holes; none from a gloss. `scripts/check_marks.py` rebuilds the decryption from
the transcription and the frozen key and passes. Dan's `docs/_check_reading.py idiaquez1577` (run in a throwaway
worktree of origin/main): `reading_1410_115.md` readable, clean share 0.727 (16 of 22 sentences, hole rate 0.109, es);
the raw mechanical decryption scores 0.296 (unspaced, not a reading) and the line-broken marked file 0.548.

Content: the ambassadors play down the report that the French will send an ordinary ambassador to Genoa: perhaps the
Count of [Fiesco] and some of the exiles of the conspiracy, or their relatives, pushed for it, but it is no general
request of the "new" nobles, whose leading men now make one body with the "old" nobles; if a French ambassador could
ever be kept out, it is now, though Genoa is so changeable that nothing can be promised. On the conspiracy, they have
given the Signoria the King's letter on investigating it and punishing the guilty exemplarily.

State: **read in part** (coherent sentences, 92.5% verbatim, a few holes in some sentences; images 3-6 were added
on 23 Dec 2026, see the end of this page). An independent blind review (13 Nov 2026) confirmed the state, grade B; see below.

## Notes on the marked places


- L01, L16 `33+` with a small tilde: 33+ is *fra* in the key; the tilde is not in the key, so the sign is counted as a
  hole. Both places are *frances(es)* by sense.
- L02 *ordinario*: the mark over 18 is drawn as a caret (n) but the word is *ordinario*; caret and check (r) are close
  in this hand. Repair.
- L04 *Fiesco*: the signs give *fiesbo* (8 = b). Read by the contributor as the Fieschi family, whose exiles lived in
  France, from the sense; the cipher does not say which count is meant. 8 for 7 is a slip of the cipher clerk or a
  misreading. Guess.
- L05 *por lo*: a dot after 22 gives *re*; the dot may be punctuation. Repair.
- L08: `7+` with a small 2 above it and the group *qui-la-man* are not clear; *acá llaman nuevos* ("those who are
  called 'new' here", the *nobili nuovi*) is a guess from the sense.
- L10 *principales*: the frozen key gives 35e = *pro*. Here 35 + hook stands for *pri*. Marked as a repair.
- L12 *agora*, L15 *algun*, L21 *negocio*, L24 *averiguacion*: the sign before the vowel mark has one shape in all
  four words, an upright 1 followed by a stroke with a crossbar. It is transcribed 11 in all four (11e = *go*,
  11| = *gu*, straight from the key). The first reconciliation had read it as 14 (the crossed 4 of this hand) in
  *agora* and *negocio*, which needed a repair *guo* -> *go*; the blind reviewer saw the same shape in all four places
  at 5-6x zoom, and the transcription now follows that. The shape is close to this hand's 4 (see Transcription doubts).
- L13 *inferiores*: the signs give 13^ (*jn*), then the vowel 2 with a dot (not in the key), then *rio res*. Guess.
- L17 *excluydo*: 31 with stroke, underlined. 31 is *cr* in the key; the underline is not in the key. *excluydo* by
  sense; the underline may turn *r* into *l* (see L25). Guess.
- L18: `30.` underlined, unidentified (hole).
- L20: `6e` with a small 2 above, unidentified (hole); *recato* by sense.
- L23 *mucho*: the signs give *meco* (16. 7e). Guess.
- L25 *exemplar*: 35+ underlined; 35+ is *pra*; *pla* by sense, as on L17. Guess.

## Prior art (checked 12 Nov 2026)

- Dan's repo (local origin/main 65445e3f8; live head 7dcbe3f68, 12 Nov 2026 17:56 UTC, checked by GitHub API and code search): no target folder for this letter; 1410 is cited only as the key
  source in `targets/genova1580/perez1578/`. No open PR or issue on Genoa, Mendoza, Idiáquez, Padilla, Binasco or leg. 1410/1414.
- Two web searches (Idiáquez, Mendoza, Génova 1577, carta cifrada, embajador francés, nobles nuevos/viejos): no edition
  or decipherment of this letter found; only catalogue records and general work on the Genoese nobility after the
  1576-1577 settlement. CODOIN and the Genoa volumes in Memorie digitali liguri were not searched in full.
- Collision recheck 13 Nov 2026: live head 65cdcd9d5 (12 Nov 2026 21:56 UTC); no `targets/idiaquez1577`; no target or
  research file on origin/main that works 1410,115; no open or closed PR or issue on Idiáquez, 1410,115 or PARES 3577720.

## Blind review (13 Nov 2026)

An independent AI language-model agent, which did not make the solution, checked the folder. It read 4 lines of
image 2 (img2 L11, L14, L18, L20; 68 signs) by shape from 3x-6x crops before opening the transcription: 64 of the 68
signs agree with the transcription, and none of the 4 differences changes a word. It reran `check_marks.py`,
`decrypt.py` and `heldout.py`, compared the frozen key line by line with `targets/genova1580/perez1578/key.tsv` (no value learnt
from this letter), and reran Dan's `docs/_check_reading.py` (clean share 0.727). Verdict: read in part, grade B.
Changes made after it: the 11/14 shape above (two repairs became verbatim readings), and the English of the first
sentence made to follow the reading's punctuation.

## Don John's letters of 6 and 7 August 1577 (`donjuan/`, PR #593, folded in 14 Nov 2026)

Brice Dudout (PR #593, 14 Nov 2026) found that two "wholly enciphered" items of the same legajo, listed as open in
catalogue row 753, are cipher copies of letters from Don John of Austria at Namur to the same two ambassadors, and that
their contemporary decipherments are filed as separate items which PARES does not link:

- AGS Estado 1410,135 (PARES 3578951, 7 Aug 1577, 1 p.) is deciphered in 1410,110 (PARES 3577630; Charlemont).
- AGS Estado 1410,77 (PARES 3576845, 6 Aug 1577, 3 pp.) is deciphered in 1410,111 (PARES 3577649); matched by the
  contributor on the first and last words. No transcription of 1410,77 or 1410,111 is in the folder.

Both letters are therefore read from an existing (contemporary) decipherment; nothing new is deciphered. What the
work adds is the pairing, the transcription of the 15 cipher lines of 1410,135 and a key check on that fresh pair.

Why here (one key, one entry): `donjuan/key_frozen.json` is the Genoa table of this folder with the copyist's
conventions and more code words. Of the 31 syllabary signs it shares with `key_frozen.tsv`, 30 have the same value
(8 = b as in the Genoa table, not g as in Pérez's hand); the one that differs, 26 (v, from 1410,77), turned out to be
*fi* in 1410,135 as in the Genoa table. Same legajo, same year, same correspondents in the other direction.
`targets/genova1580/perez1578` holds Antonio Pérez's variant of the table (5 of 69 shared values differ) and stays the published
page for his letter. Precedent: claiborne1806 folded into morris1813 (14 Nov 2026).

Key check on 1410,135 against 1410,110 (the contributor's one measurement, `donjuan/scripts/heldout.py`): 80.2% of
106 words and 89.2% of 437 characters; 200 controls at most 18.9% and 47.8%; the criterion written beforehand
(characters >= 0.85 and >= best control + 0.30) is met. This is a check of the key, not a read share: the text is the
1577 decipherment. An earlier test on 1410,77 page 3 against 1410,111 (28 Oct 2026, old transcription at 1011 px)
gave 57.9% of words and 72.7% of characters (controls at most 27.1 / 49.2): partial, recorded in the profile. The
contributor states one limit: some ambiguous signs of 1410,135 were settled by sense while transcribing, before the
decipherment was opened, so the test measures key and reader together. The order of events (key frozen, then
transcription frozen, then 1410,110 opened) is by the contributor's record.

Integration check (14 Nov 2026): `heldout.py` rerun, same figures (0.802 / 0.892; controls 0.189 / 0.478); both
SHA-256 values match (key 529dd45a..., transcription 3558ee69...); a second decoder written for this check from
`key_frozen.json` gives a decryption identical to `donjuan/decryption_1410_135.txt`; the decryption read against
`plaintext_1410_110.txt` is the same letter line by line, with the three extra words "que cada dia" in the cipher.
Not checked: the images (PARES answered 429 to the checking session, twice; not retried), so neither the
transcription of 1410,135 nor the pairing 1410,77 / 1410,111 was seen on the source; the derivation of the added key
values cannot be rerun, because the 1410,77 transcription it used is not in the folder.

## Sfondrato and Padilla, August 1581 (`sfondrato1581/`, issue #5492, 30 Dec 2026)

EST,LEG,1414,101, [PARES 3550891](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3550891), one of the 30 letters of catalogue 745: a copy of a letter of Baron Sfondrato (Turin, 14 August 1581) to Sancho de Padilla,
governor of Milan, and of Padilla's reply. Carlos Ortega (coforfe), with Claude, read both with the Genoa table of 1577 rebuilt by Brice Dudout (issue #5492,
https://github.com/coforfe/carta-sfondrato-1581, texts CC BY 4.0). Files: transcription.txt, key.tsv, decode.py, decryption.txt, reading.md, words.tsv, translation.md.

- Strict count: letter 1 531 of 556 cipher words (95.5%), reply 375 of 391 (95.9%), both read. The contributor counts 919 of 942.
- New signs: 34 gr, 37 vr, 19 o, a reversed accent for m, consonants written as letters, and about fifty code words. key.tsv says where each value comes from.
- **The code words follow the alphabet** in five series: plain numbers, numbers with a cross, syllables, syllable + l, syllable + m. By the contributor's count 212 of 244 pairs of Dudout's
  own values are in order. This helps with every letter in this table.
- Five code words differ from the frozen key of 1577 or are not in it: `pam` mucho (frozen: nuestro), `som` ninguno (frozen: luego), and `Tam` nuestro, `fom` luego, `ril` gente. Issue #5632 (coforfe, on the decipherment of 1577) and PR #5655 (Brice Dudout) agree on the first two and on `fom` and `ril`; `Tam` stands opposite *nuestro* or *nuestra* at four places of 1410,77, but the capital T there is so far read on the image by coforfe only. Use these values for new letters. The frozen key is hashed and stays as it was; `pam` and `som` do not occur in the transcriptions it was measured on here. See `dudout/code_words_3112/`.
- Checked in the review (30 Dec 2026): the table, typed again from the issue, gives all 84 posted lines; `docs/_replay.py` reproduces the two letters (the older texts are not in replay.py).
  Not checked: the photographs (PARES answered 403 to one plain request, and we stopped); the contributor's tests, which we read but did not run; the English report of 1581 that he cites. No person has checked the reading.

## Juan Andrea Doria, 1 and 5 August 1581 (`doria1581/`, Brice Dudout, PR #5695, 31 Dec 2026)

Two letters of Estado 1415 (nos. 43 and 44) with their decipherments of the time (nos. 38 and 41). A table made from 26 lines of the first missed its bar of 0.85 on the last 12 lines (0.834) and on the second letter (0.749).
The folder adds code words that no other table here has, such as `{fol}` España, `{col}` emperatriz, `{rol}` Génova, `{jom}` merced, `{rum}` necessario, 46 allí, 90 cargo. It is not a reading and is not counted. Notes: [`doria1581/README.md`](doria1581/README.md).

## Juan Andrea Doria to Philip II, September 1577 (`doria1577/`, Brice Dudout, PR #5544, 31 Dec 2026)

Three letters from Genoa in the same legajo, read with the table of this folder. Full notes: [`doria1577/NOTES.md`](doria1577/NOTES.md). The profile of the pull request is kept
as `doria1577/profile_PR5544.json`; the entries in force are in `profile.json` here.

| EST,LEG,1410 | Date | Cipher words | Sure | With the values published before only |
|---|---|---:|---:|---:|
| 137, duplicate ([PARES 3578963](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578963)) | 9 September 1577 | 198 | 194 (98.0 %) | 180 (90.9 %) |
| 138, duplicate ([PARES 3578966](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578966)), of catalogue 745 | 11 September 1577 | 240 | 237 (98.8 %) | 225 (93.8 %) |
| 139 ([PARES 3578970](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578970)) | 19 September 1577 | 284 | 282 (99.3 %) | 261 (91.9 %) |
| All | | 722 | 713 (98.8 %) | 666 (92.2 %) |

- All three are read, but only with the code words added in `doria1577/key.tsv`. These rest on the sense and on the alphabetical order of the code words. Eight of them (particular, parte, sospecha, agora,
  diligencia, embaxador, galera, lugar) stand with the same value in the key of Mendoza's letters of 1581 (`targets/genova1580/mendoza1581`), made by another contributor. The added values are used there only; the frozen key is unchanged.
- No. 138 has a blind second copy (445 of 455 base signs agree); nos. 137 and 139 have one copyist, who knew the table. On each letter the table scores above 200 shuffled tables. Both controls were run again in the review, with the same result.
- The letters bear on 1410,115: they tell of the change of the criminal judges ten weeks before the ambassadors write about three dismissed judges.
- Recounted on 31 Dec 2026 with `doria1577/decode.py` in a copy: same files, same numbers. `replay.py` here now covers these letters too.
- Not checked: the images; Vargas-Hidalgo (2002), who prints the correspondence of Philip II with the Dorias (one web search on 31 Dec 2026 did not show whether these letters are in it); the originals of nos. 137 and 138. No person has checked the reading.

## Remaining gaps

- doria1577: 3 code words, `ti` (137, not read), `32+'` *principal* (137), `di` *compañero* (139) - blocker: open-codes; each stands once in these letters
- doria1577: 4 words whose letters are not the ones needed, *hecho*, *créese* (137), *mostrado* (138), *yvan* (139) - blocker: illegible; probably slips of the secretary
- doria1577: 2 words with a sign on which the two copies differ, *concurrieron*, *apretar* (138) - blocker: needs-physical-access; the image does not settle them
- 1414,101: 32 words that rest on a code word that is only probable (such as `te`, the Duke of Savoy) - blocker: needs-physical-access; the key of the time or a decipherment would settle them.
- 1414,101: 9 words with a slip, a torn sign or the unread code `Tal` - blocker: illegible; the paper is torn at the end of letter 1.
- Images 3-6: 31 words that need a sign rule not yet secure, 8 probable, 2 holes - blocker: workable; of the rules tested on two glossed
  letters, two are counted (small 2, dot before 7); the others need a third letter, such as 1410,72-73 (`dudout/rule_test_1410_69/`).
- Unidentified marks - blocker: open-codes; tilde over 33; underline (3 times); small 2 over 7+ (L08) and over
  6 + hook (L20); dot after vowel 2 (L13); code 30. underlined (L18). None is in the key.
- Guesses on images 1-2 - blocker: workable; *Fiesco* (signs: *fiesbo*), *acá llaman* (signs: *a? quilaman*; the blind
  reviewer calls it the weakest guess), *inferiores* (signs: *jn?riores*), *mucho* (signs: *meco*). Next step: apply the
  rules that passed on 1410,65-66 and decide on the shape-plate proposal in `dudout/PROPOSAL.md` (7, not 8, in *Fiesco*).
- Small marks the blind reviewer saw differently - blocker: workable; on L22 a small o-like hook after 8 under
  the cross-bar of the code group `8e†` (same sign class); on L24 the last mark over 18 is a caret with a tail, or a
  bar (RECONCILE.md). Neither changes a word. Next step: the image at 5x.
- Blind check of images 1-2 - blocker: workable; only the reviewer's 4 lines (68 signs) and the 10 places of the shape plate
  were checked; images 3-6 have a full blind transcription. No human palaeographer read the whole.
- Don John's letters (`donjuan/`), 1410,77 and 1410,111 - blocker: workable; neither is transcribed in the
  folder, the letter is read from 1410,111 on the contributor's word; the transcription of 1410,135 and the two
  pairings have not been compared with the images by a second reader (PARES 429 on 14 Nov 2026).
- Don John's copyist, signs not in the key - blocker: open-codes; 3 with a loop above (*tres*), small 2 above 8,
  underlines.

## Transcription doubts

From RECONCILE.md, the blind review, `dudout/PROPOSAL.md` and `dudout/images_3_6/README.md`. The images were seen by the
contributors only (PARES answered 429 to the checking sessions).

- doria1577, `7|` *concurrieron* and `t+v` *apretar* (138) - read: as in the first copy, counted as holes; checked: image (contributor), decode, transcription; the blind second copy has other marks; open.
- doria1577, `7|` *descubierto*, `32+'` *principal*, `15.` *levantado* (137) and `36+†` *mostrado*, `de` (138) - read: as in doria1577/NOTES.md; checked: image (contributor), decode; *principal* and *mostrado* are holes.
- 1414,101, the torn last word *hará* of letter 1, and `42` *agora* or *allá* in the reply - read: as in sfondrato1581/reading.md, counted as holes; checked: image (contributor), decode.
- 1 or crossed 4 (L12, L15, L21, L24) - read: 11; checked: image, decode, transcription; the blind reviewer saw one shape in all four places, the values of 11 give *agora*, *algun*, *negocio*, *averiguacion* without repair, and the shape plate of 25 Nov 2026 (Brice Dudout, no values shown) says 1.
- numeral in *Fiesco* (L04) - read: 8, counted as a guess; checked: image, decode, transcription; the shape plate says 7, which gives *fiesco*; proposal not applied, open.
- mark over 18 in *ordinario* (L02) - read: caret, counted as a repair; checked: image, decode, transcription; the shape plate says check (r), which gives the word; proposal not applied, open.
- mark over 33 in *frances(es)* (L01, L16) - read: tilde, counted as a hole; checked: image, decode, transcription; the shape plate says check, which gives one r too many; open.
- 14 differences between the two passes of images 1-2 - read: as listed in RECONCILE.md; checked: image, decode, transcription; settled at 3x-4x, two of them (11 or 14) changed after the blind review.
- 12 differences between the two transcriptions of images 3-6 - read: transcription A after comparison; checked: image, decode, transcription; settled by shape on the image (0.990 agreement on 1,232 signs).
- mark after 24 in *pertenesce*, *parte*, *ausentes* (images 3-6) - read: stroke (u), words counted as probable; checked: image, decode, transcription; the sense needs e; open.

## Escalation

- [x] siblings: the other items of catalogue 754 listed; 1414,4 (1581) opened, a later table on which K_P2 does not
  apply as it stands; images 7-8 of 1410,115 (address leaf, docket) opened; the 1410 cipher/decipherment pairs are the
  key's source (targets/genova1580/perez1578).
- [x] clear-pages: the clear passages of images 1 and 6 read; no decipherment on any image of 1410,115 and none noted
  on PARES.
- [x] known-keys: K_P2 (targets/genova1580/perez1578), the known key of the 1577 Genoa embassy, applied frozen; no other key of
  this series is in the repository; DECODE was not searched for another Genoa table.
- [x] print: two web searches (12 Nov 2026), no edition found; CODOIN and Memorie digitali liguri not searched in full.
  For the letters of Doria: Vargas-Hidalgo (2002) not seen; one web search (31 Dec 2026) found no print of them.
- [ ] key-rebuild: not done; the key was kept frozen for the held-out test, and the proposed values (35 + hook pri,
  underline r -> l) are marked in the reading, not added.
- [ ] retry: not done; images 3-6 are now transcribed, and the guesses and holes of images 1-2 can be tried again with them.

## Other items of catalogue 754 (not worked in this round)

- EST,LEG,1414,4 (PARES 3549587, Mendoza to Philip II, 7 Jan 1581): 4 images fetched and looked at. Almost all cipher
  (about 60 lines), no decipherment filed. The same family of syllabary (numerals with vowel marks and superscripts) but
  with Latin letters (a, g, n, q, r, s, t, v, y...) as further signs, so a later table; K_P2 does not apply as it
  stands. Its duplicate 1414,8 and the other 1580-1582 originals/duplicates give depth for a ciphertext-only attack on
  that later table. Open.
- The 1571 Padilla letters (1401,41/53/54) and Oviedo (1401,225), 1575 (1405,119), 1576 (1408,159), 1585-1603: not
  opened in this round. The catalogue's toledo1565 lead does not apply: no García de Toledo item remains in this row.

## Access

PARES `catalogo/show/<id>` then `ViewImage.do?accion=42&txt_descarga=1&dbCode=<db>&txt_id_imagen=<n>&txt_zoom=10`,
cookie jar, User-Agent WAINUT-research, one request at a time 6-9 s apart (`../scripts/fetch_pares.py`). 12 Nov 2026:
16 requests in all (1410,115: show + 8 images + description page; 1414,4: show + 4 images), no 429.

Work by AI language-model agents for WAINUT (credit lccompany), from the images.

## Integration check (13 Nov 2026)

- Reproduced exactly: `decrypt.py` (own decoder from `key_frozen.tsv` gives the same text; the file has CRLF line ends), `check_marks.py` (187 words, 173
  verbatim = 92.5%), `heldout.py` (0.970 characters, 0.910 of 122 words; 200 controls at most 0.922 and 0.746), `docs/_check_reading.py` (0.727, 16 of 22
  sentences), `docs/_check_profile.py` (valid). `key_frozen.sha256` matches. The frozen key agrees with `targets/genova1580/perez1578/key.tsv` (K_P2) except the changes
  the notes name (8 = b, 13 j, 26 fi); perez1578's NOTES confirm 8 = b in the Genoa table.
- The held-out score compares the decryption with the contributor's own reading, so it is not independent of the key; the evidence that counts is that
  the mechanical decryption of 26 lines is fluent Spanish with a key made on other letters.
- Figure: 92.5% verbatim of the transcribed part (the 4 code-group occurrences, 3 distinct groups, are counted verbatim by the contributor; without
  them 169 of 183). Of the whole cipher about 26 of 130 lines are transcribed (fraction 0.19). No page until images 3-6 are read.
- Images not compared: PARES returned 429 to the checking session. The reviewer's 64 of 68 signs is the contributor's.
- One key, one entry: K_P2 is `targets/genova1580/perez1578`'s key; this is a different document, cross-referenced, no second key page.

## 14 Nov 2026 full-texts audit

- **1410,135** is now listed in `outcome.texts`: `donjuan/transcription_1410_135.txt`, `donjuan/decryption_1410_135.txt`
  and the 1577 decipherment `donjuan/plaintext_1410_110.txt` were in the folder but not listed. Added
  `donjuan/reading_1410_135.md` (the unspaced decode divided into words, no letter changed, with a table of the decoded
  words against 1410,110) and `donjuan/translation_1410_135.md`. Count: 110 words, 95 read as decoded, 14 read with
  1410,110 or the sense beside them, 1 hole in the decode (*tres*, from 1410,110). The image was not seen (PARES 429).
- **1410,77** stays without texts. Its transcription (84 lines, 1,713 units, by the contributor's record) and the
  decipherment 1410,111 are not in the folder, and PARES (records 3576845 and 3577649) answered HTTP 429 three times
  in this session, so neither could be fetched or transcribed here. Blocker: the PARES images (rate limit on this
  session), or the contributor's transcription files of 1410,77 and 1410,111.

## 23 Dec 2026: images 3-6 transcribed (Brice Dudout, `dudout/images_3_6/`)

78 cipher lines, 1,232 signs, 516 words. Two model transcriptions, one of them blind, agree on 0.990 of the signs. The frozen key, unchanged, gives
467 words (90.5 %); its trigram score is above 200 permuted keys (-2.141 against at most -3.028 per letter). Over the whole
cipher (104 lines, not about 130) this makes 640 of 703 words, 91.0 %, with the figure for images 1-2 left as it is on this page. Under
95 %: read in part. Five sign rules proposed there may settle several marks left open on images 1-2; none is added to the key.

**Rule test, 23 Dec 2026** (`dudout/images_3_6/rule_test_1410_65/`; criterion hashed before the pair was opened). On 1410,65 against its
period decipherment 1410,66: small 2 above = sign cancelled (5 of 6), tilde = r (3 of 3, final *r* only) and underline = l (3 of 3) pass.
2 with a vowel mark = f, dot before 7 = ch and two dots above 15 = ll had too few occurrences to be tested. The headline is unchanged (467 of
516, 640 of 703), because the protocol of images 3-6 fixed that count. With the three rules, a second count that departs from it is 490 of 516.

**Second rule test, 27 Dec 2026** (`dudout/rule_test_1410_69/`; criterion hashed before the images were opened for it). On 1410,69 (4 August 1577) against its
period decipherment 1410,70: small 2 above = sign cancelled (7 of 7) and dot before 7 = ch (7 of 7) pass. 2 with a vowel mark = f (4 of 6), tilde = r
(9 of 12), underline = l (7 of 9) and two dots above 15 = ll (8 of 11) are far above chance but under the 80 % fixed beforehand. The two rules that passed
are now counted: 475 of 516 words on images 3-6 and 175 of 187 on images 1-2 (*aquí*, *llaman*, *recato* gained, *mudable* lost), 650 of 703, 92.5 %.
With the tilde and the underline, which passed on 1410,65 only, it would be 665 (94.6 %); that figure is not used. The key files are unchanged.
