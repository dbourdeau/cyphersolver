# doria1577: Juan Andrea Doria to Philip II, Genoa, 9, 11 and 19 September 1577

Part of `targets/genova1580/idiaquez1577` (same table); the profile is there. The profile of PR #5544 is kept as `profile_PR5544.json`.

Status: **read**, proposed for the three letters (713 of 722 cipher words, 98.8%; with the values published before alone, 666 of 722, 92.2%)
Key state: known (the Genoa 1577 table), with new code words; three code words open

Simancas, Archivo General, EST,LEG,1410:

- **137**, 9 September 1577, duplicate, [PARES 3578963](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578963)
- **138**, 11 September 1577, duplicate, [PARES 3578966](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578966); one of the 30 letters of catalogue 745
- **139**, 19 September 1577, [PARES 3578970](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3578970)

137 and 139 are not in the list of catalogue 745. Clear words and cipher are mixed in the letters. No image is republished here.

Method: read with known key.

## The letters

After the conspiracy in Genoa, Ambrosio Espíndola has Agustín Satis arrested. The two colleges change the criminal judges, by 16 votes of 22. Bartolomeo Corona flees towards Saluzzo. The Genoese fear that the 40 galleys from Naples are there against their freedom. We have not looked for Satis and Corona in other sources; their names are spelled in syllables, Satis four times and Corona three times.

## The key

The Genoa 1577 table, reconstructed by Brice Dudout (targets/genova1580/perez1578, targets/genova1580/idiaquez1577). WAINUT applied it to 1410,115 in targets/genova1580/idiaquez1577. Many code words, some signs and the finding that the code words are in alphabetical order inside each series are by coforfe (issue #5492). key.tsv gives a source for every value.

This table and Cp.30, as used in targets/genova1580 and targets/genova1580/mendoza1581, are the same cipher (found in the review of this folder, PR #5544): all 57 consonant and vowel signs that both key files hold have the same value, 28 code words are in both, and none differs. Eight values added here are confirmed by it (`1x` particular, `Ox` parte, `98x` sospecha, `42` agora, `ra` diligencia, `bul` embaxador, `quol` galera, `fum` lugar).

Status in key.tsv: P = published before, in this repository or in issue #5492 and not marked "?" there; A = added in this folder; A1 = added in this folder and seen at one place only; T = tentative; U = not read. Two sources are not in the repository: an earlier table by Brice Dudout from the pair EST,LEG,1410,134/136 (136 is the decipherment of 1577), and an earlier copy of EST,LEG,1413,9.

Added from the sense, between their neighbours in the order: amigo, bueno, camino, causa, propósito, quieto, secreto, sospech-, resolución, culpa, diligencia, consideración, galera, ministro, Nápoles, and 14 = j. The order was looked at after the word was found, and this check was not sealed: it is support, not a separate proof.

Two values differ from earlier ones. The decipherment of 1577 writes "embaxadores" where 1410,134 has `Lom`; we read "ministros", because `bul` is embaxador and the order asks for it. Issue #5492 has `quem` as "Nápoles ?"; here `quom` stands for Nápoles.

## Count

| Letter | Cipher words | Sure, values published before | Sure, with values added here | The same, without values added from one place | Probable | Restored | Not read |
|---|---:|---:|---:|---:|---:|---:|---:|
| 137 | 198 | 180 (90.9%) | 194 (98.0%) | 192 (97.0%) | 2 | 1 | 1 |
| 138 | 240 | 225 (93.8%) | 237 (98.8%) | 234 (97.5%) | 3 | 0 | 0 |
| 139 | 284 | 261 (91.9%) | 282 (99.3%) | 277 (97.5%) | 1 | 1 | 0 |
| All | 722 | 666 (92.2%) | 713 (98.8%) | 703 (97.4%) | 6 | 2 | 1 |

With the published values alone no letter reaches 95%. The values added here carry them over it. `python decode.py count` prints the count, checks that the readings have the same words and holes, and writes the words tables and COUNT.txt. In 139, "en el" shares a sign and counts as one word. In 137 the word "y" in `[+y]` is not in the cipher and is not counted.

## Controls

The rule was written before either was run: controls/CONTROLS-RULE.md.

- **Second copy of 138.** An AI agent who had only the images and a list of shapes copied the letter: 452 signs against 455. The base sign is the same in 445 (97.8%), the sign or its value in 437 (96.0%). The 14 differing pairs and 3 unpaired signs were looked at again on the image by an AI agent who knew the reading. Most are the order or the naming of the marks. Two were not settled, and by the rule *concurrieron* and *apretar* became probable. Files: controls/second_copy_138.txt, compare_copies.py, COPIES.txt.
- **137 and 139 had one copyist only**, who knew the table.
- **Shuffled tables.** The decode without the code words was scored on 4-letter sequences of other Spanish texts (Farnese 1580, and the decipherments of 1577 EST,LEG,1410,70 and 110), against 200 shuffled tables for each letter. It passes for the three. It tests the consonants, vowels and marks, not the code words. Files: controls/shuffled.py, SHUFFLED.txt.

| Letter | Table | Best of 200 shuffled | Mean of 200 |
|---|---:|---:|---:|
| 137 | -4.435 | -5.460 | -5.750 |
| 138 | -4.357 | -5.481 | -5.734 |
| 139 | -4.398 | -5.523 | -5.763 |

- `docs/_replay.py`: reproduces, every difference marked.
- `docs/_check_reading.py`: 73% (137), 69% (138) and 65% (139) of the sentences clean; the last two are "marginal", just under its 70% mark. The words it does not know are mostly abbreviations of the clear parts (V.Md., Gde, setre), names, figures and spellings of the time (vezes, passado, juezes); the holes are the nine of the count.
- No person has checked the transcription, the reading or the controls.

## Transcription doubts

- 138, 1.04 `7|` (*concurrieron*) - read: 7 with a stroke; checked: image, decode, transcription; the second copy has a cross; not settled, probable
- 138, 1.09 `t+v` (*apretar*) - read: t with a cross; checked: image, decode, transcription; the second copy has a crossed 6; not settled, probable
- 138, 2.20 `36+†` (*mostrado*) - read: a cancelled sign; checked: image, decode, transcription; the key gives mastrado
- 138, 1.02 `de`, at the end of clear words - read: the code word como, written among clear words; checked: image, decode; not counted
- 137, 1.08 `7|` (*descubierto*) - read: 7 with a stroke; checked: image, decode; first copied as a cross
- 137, 1.03 `32+'` (*principal*) - read: as copied; checked: image, decode; the form is not explained
- 137, 1.09 `15.` (*levantado*) - read: 15 with a point; checked: image, decode; the black spot on the fold is taken for a spot, not a mark

## Remaining gaps

- 3 code words: `ti` ("ministros del ti", 137), `32+'` (*principal*, 137), `di` (*compañero*, 139; *cómplice* would fit the order too) - blocker: open-codes; each stands once in these letters
- 4 words whose letters are not the ones needed: *hecho*, *créese* (137), *mostrado* (138), *yvan* (139) - blocker: illegible; the key gives hacho, preese, mastrado, yuen; probably slips of the secretary
- 2 words with a sign on which the copies differ: *concurrieron*, *apretar* (138) - blocker: needs-physical-access; the image does not settle them

## Escalation

- [x] siblings: idiaquez1577, perez1578 and sfondrato1582 use the same table.
- [x] clear-pages: the clear words of the letters were used for the sense; they do not repeat the cipher.
- [x] known-keys: the Genoa 1577 table settles the letters.
- [ ] print: not done. Vargas-Hidalgo (2002) prints the correspondence of Philip II and Doria. It was not consulted, so the text may already be in print, and we claim no first break. One web search in the write-up (31 December 2026) found no print of the letters.
- [x] key-rebuild: the new code words are in key.tsv.
- [x] retry: the doubtful signs were looked at again on the image.

Not checked: the originals of the duplicates 137 and 138, which may carry a decipherment of the time; the PARES description pages of 137 and 139. No decipherment of 138 is known to us.

## Credit

Brice Dudout, with Claude agents: the Genoa 1577 table, the transcription, the new code words, the reading and the translation. coforfe (issue #5492): code words, signs and the alphabetical order. The decipherer of 1577: EST,LEG,1410,136.
