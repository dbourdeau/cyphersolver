# R119, Englefield to the Cardinal of Como, Madrid, 15 Nov 1584: the cipher signs transcribed and decoded (31 Dec 2026)

The letter was read in its own time: a secretary wrote the Spanish above the cipher, and the key sheet is bound with it
(f. 211r). `plaintext.txt` copies that gloss. This folder adds what was missing: a transcription of the cipher signs, the
key sheet as a table, one check of the key and signs against the gloss, and a word count. The reading belongs to the
period decipherer. Sender, addressee and date were already established in `NOTES.md`.

All transcriptions and readings here are by Claude models. **No human has checked them against the images.**
The images are private DECODE copies and are not included.

## Result

| | |
|---|---|
| Cipher lines / signs | 60 / 1346, eight of them unreadable (`??`), and one number half blotted |
| Two blind sign copies | same sign in 1305 of 1348 aligned positions (96.8 %); 41 differences went to a third reader |
| Held-out check, pages 3-4 (324 characters) | **0.926** agreement with the gloss; best of 200 shuffled keys 0.255; passed (>= 0.85 and >= best + 0.30) |
| Pages 1-2, development part, for information | 0.926 on 1196 characters; best shuffled key 0.241 |
| Cipher words, strict (key and signs alone, letter for letter) | **261 of 295 (88.5 %)** |
| Cipher words, period gloss accepted (rule of #4889) | **292 of 295 (99.0 %)**, one of them only probable (`socorro`) |

Not read: `u..` at the hole in f. 210r (perhaps *usar*). Restored from sense and not counted: *miserable* (its middle is
lost in the same hole) and *ympresa* (02-09, blotted; the gloss has only `rea`). `reading_words.txt` marks every word and
`count.py` recomputes the counts from the frozen signs.

## Where key and gloss differ

- **02-13:** the last signs are HASH T 5 3, by the key *s-o-l-o*: "a quien ymplorar ni quexarnos sino a su sanctidad
  **solo**". The gloss has "S.M.", probably because 53 is *su mag.d* in the name list. The 53 here has no points around it,
  unlike the name numbers (.51.). With *solo* the letter says that the English have only the Pope to turn to, not the Pope
  and the King.
- **04-08:** after "de nouembre" the signs go on without gloss: "de **ochenta y quatro**", the year.
- **03-05:** "estaua **alla**"; the second word has no gloss.
- **02-12:** "dudas de **buen** successo"; the word sign for *buen* has no gloss.
- **04-03/04-04:** "del **disconcertado** trabaio de muchos miembros sin cabeça"; the gloss has "discocer / tado".
- **01-08:** "**al** cabo de ueinte annos"; the gloss has "el".
- **01-18:** 52 is *el Rey de España* on the sheet; the gloss puts "S.M.tà".
- **02-07:** the signs give "tiemlos" and the gloss copies it: a slip for *tiempos* made when the letter was enciphered.

## Places where `plaintext.txt` differs from the page

That file is left as it is. Read again on the images, with the signs:

| `plaintext.txt` | page |
|---|---|
| tomen questa accion y mas cosa de aqui | temo que no se saccara iamas cosa de aqui |
| hasta la de Flandes sera acabada | hasta la [de] 75 (Flandes) sera cobrada (no *de* in cipher or gloss) |
| se expedisse a punto al tiempo limitado | se expedisca por un tal tiempo limitado |
| su Magestad el Papa | 52, 50: the King of Spain; the Pope (two names, a null between them) |
| cuenta ya el comun enemigo ha tomado | y uentaias que el enemigo comun ha tomado |
| tardado ya el dilatar la nuestra | para debilitar la nuestra |
| no quedarian en fauor della | que uiniere en fauor della |
| a quien ymplorar ni amparar nos sino a su Sanctidad y su Magestad | a quien ymplorar ni quexarnos sino a su sanctidad solo |
| cuenta ya aqui por | y uentaias que por |
| se offrecen en por la memoria de el estado | se offrescen para la meioria del estado |
| particular para su Sanctidad | participar a su sanctidad |
| del discurso ex | del disconcer(tado) |

`plaintext_en.md` follows `plaintext.txt` in these places.

## Key

`key_sheet.tsv` is the sheet of f. 211r with neutral shape names: 24 letters, *et* and *con*, the word signs, a sign that
doubles the preceding one, one that cancels it, one for full stops, eight nulls, the names 50 to 94 and nine extra word
signs. *ora* and *yo* have nearly the same cross and share one row; the sign does not occur in the letter. The signs for
*escudos* and *hombres* are cut off in the captures used and are missing. No value was fitted to the letter.

## Files

`PROTOCOL.md` (hashed before any sign was copied), `copy_A.tsv`, `copy_B.tsv` (blind copies; `Pnn` in copy A is the number
on the shape plate, listed in `shape_plate.txt`), `differences_AB.tsv`, `decisions_C.tsv`, `transcription.tsv`,
`gloss.tsv`, `key_sheet.tsv`, `measure.py`, `measure_heldout.txt` (the one measure), `measure_dev.txt`, `decoded_raw.tsv`,
`reading_words.txt`, `count.py`.

SHA-256, frozen before the measure:

| file | SHA-256 |
|---|---|
| PROTOCOL.md | f8cffba467e0c8a131308f3a6dbc1bcd6c8c61dd8dc971396cb7bffeb0d3908d |
| key_sheet.tsv | 6f5a668ad4f235626367c420da3274e00617c72e009c2a8e49bc1f582c994713 |
| measure.py | 813e46d81952e363a934db38aaa3e14f238e2575824aff0dd30cd55d950c3805 |
| transcription.tsv | 4054e63d30b9c2196118ae4446679f536b93288ad5ae5516f3cb8e57edbb3fe2 |
| gloss.tsv | f4a95935761afa4c15b1403a6e708a7df1aece49387ea1ad24d66db9c53cf9b1 |

## Limits and departures

- The freeze was local. The hashes had no outside timestamp before the measure, contrary to the holdout convention of #1014.
- The check shows that the period key, these signs and the period gloss agree. It is not a decipherment test: the key was
  on the sheet from the start.
- The model that wrote the protocol had seen all pages, gloss included, while drawing the strips.
- The tails of gloss letters show at the top of the sign strips. Copyist B says one sign (DAG in 01-12) was chosen partly
  from context.
- The gloss reader could see the signs and says they helped in five places: 01-05 *para*, 01-19 *temo* and *saccara*, the
  last letter of 02-04, the *s* of 03-06 and the *nn* of 04-05. Two of these are on the held-out pages.
- The word reading was made after the measure, with the images, gloss and key in view. The strict count uses the frozen
  signs unchanged.
- A viewer button covers a few line ends on pages 2 to 4 in the captures; the signs under it are legible but dark.
- Only the cipher runs are transcribed, not the clear text between them.
