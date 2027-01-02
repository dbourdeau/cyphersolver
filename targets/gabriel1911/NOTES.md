# gabriel1911: "Gabriel" to William Oliphant, San Antonio to El Paso, 27 April 1911

Status: **read** (short-text floor)
Key state: recovered as far as one telegram shows it

Part of catalogue entry 1462. CEHM-Carso, Fondo CMXV (Archivo Federico González Garza), CMXV.17.1648.2-3, [image](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/17/1648/2-3/CMXV.17.1648.2-3.0001.jpg).
"Mr Wm Oliphant" is the cover name of Federico González Garza (catalogue 1462, targets/duron1911). Someone wrote "No se entiende" across the form.

5 of 7 cipher words come out exactly (Cárdenas, Daniel, Carranza, ésa, o). Two have one letter the key does not give: *Manu[e]l* and *espe[r]a*. A text of fewer than 40 cipher words with at most two holes is read by the short-text floor.

Method: key recovered from ciphertext-only. The clear words of the same telegram were used as context.

## Found before

Nothing found. targets/duron1911/siblings has the transcription (Daniel Jalkut) and shows that the Hernández and Clave G.A. cards do not read it. The page of the typed list of 1911 (CMXV.18.1795.1) that should cover 26 to 29 April is missing from the scans. Narváez 2019 was not seen.

## The key

Two cipher letters stand for one plain letter. The first letter gives a row (three letters for each row), the second a column. The telegram uses 15 squares. key.tsv has the 14 that have a value; the other is "er".

The contributor says that cards of the same design (three rows, three letters each) are among the 31 scans of CMXV.16.1557.1, and that this card is not. We did not compare the key with those scans.

## Why the key is right

- 37 pairs use 15 squares, so 22 pairs repeat a square. No square needs two values.
- The result is three names and a sentence that fit the clear words around them: *hijo Don Daniel*, *hablar con Carranza*, *si va ésa o espera aquí*.
- The contributor reports that none of 200,000 shuffles separated first and second letters as well. We did not repeat that test.
- The key was made on the whole text, so there is no held-out test. 37 letters are too few for one.

## Checked in the review (29 December 2026)

An AI agent compared every coded letter with the CEHM image: 74 letters, no difference. The key was run by a second script. No person has checked the reading.

## Transcription doubts

- er (last coded passage, "rerbl") - read: er, no value; checked: image, decode, transcription; the image has "er", the sense needs r, which is "ep"
- none elsewhere: the telegram is typed and clear.

## Remaining gaps

- *Manu[e]l*, one letter left out - blocker: too-short; the telegram exists once
- *espe[r]a*, pair "er" for "ep" - blocker: too-short; the telegram exists once
- who the sender was (perhaps Gabriel Madero, see targets/duron1911/siblings/reading.md) and who Manuel and Daniel Cárdenas were - blocker: no-key-material; not found by the contributor, not searched here

## Escalation

- [x] siblings: the other telegrams of entry 1462 (targets/duron1911/siblings, hernandez1911, mccarty1911) use other keys.
- [x] clear-pages: no gloss on the form except "No se entiende".
- [x] known-keys: the Hernández and Clave G.A. cards were tried in PR #831 and do not fit. Brice Dudout had tried the letter cards of CMXV.16.1557.1 on 12 November 2026 and kept none (targets/duron1911/dudout/PREREG-C06.md).
- [x] print: nothing found on the web by the contributor; Narváez 2019 not seen.
- [n/a] key-rebuild: every square that occurs has a value except the slip.
- [n/a] retry: no unread word is left.

## Credit

Oakly Herrington (directed the work; decoded by Claude): key, reading and translation, issue #5200. Daniel Jalkut: transcription (PR #831). Counts and comparison with the image: the review (AI agent).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Gabriel, San Antonio, to Federico González Garza, El Paso, 27 April 1911](https://www.ww1ciphers.com/m/3349). 88% of the words of his text stand without brackets. Our own key on our own transcription gives 24% letter for letter. State kept.
