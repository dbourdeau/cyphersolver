# gazo1461: a letter to the Duke of Milan in the cipher of Antonio Gazo (Milan State Archives, Carteggio Visconteo-Sforzesco cart. 1597 no. 151; DECODE R5451)

Status: read. 90 of 93 cipher words (96.8%). Method: key recovered from ciphertext-only, by the contributor's account, with the clear words around the cipher as context; the key sheet of 13 January 1461 was found afterwards and confirms it. Contributed by Mikael Hammarlind, with Claude, issue #5439, 30 December 2026, CC BY 4.0.

## The letter

One leaf with address and seal, cart. 1597 no. 151 (pencil 146), DECODE R5451. It was in catalogue 2405 (sign family G, eleven records). Clear Italian with cipher in between: 25 rows, 17 of them with cipher signs, 397 signs.

- **Writer.** Not known. The signature is a paraph with *Idem*. He writes from the camp or court of a "lord duke".
- **To.** The Duke of Milan, son of the late Duke Francesco Sforza.
- **Date.** None. "1461 13 January" at the head is struck out, with "senza data" beside it. That is the date of the key. The letter speaks of Francesco Sforza as dead, so it is later than March 1466. If the name sign *Comes Urbini* still fits the man, it is earlier than August 1474, when Federico da Montefeltro became duke. Both limits are inferences of the contributor.
- **The note.** Under the letter another ink says in clear that Antonio Gazo had this cipher as ambassador to Duke Francesco, given to him on 13 January 1461.

**What it says.** The writer wanted to write safely, looked in the duke's chancery for a cipher and found this one. King Ferrante presses the duke to go with the whole army and join don Alonso's force to the Count of Urbino. Foot soldiers from L'Aquila and the mountains of Amatrice, sappers and food for four days are ready. The army will go inland by Offida, because the passes on the coast are very narrow. Nothing is known of Angelo d'Atri, who left with ships carrying powder, bolts and money. The writer has never written in cipher before and asks pardon for his errors.

## The key

`key.tsv`, 52 signs: 46 for letters (one to four signs a letter), four for words (*qua, che, como, si*), two for names (*Rex Ferdinandus*, *Comes Urbini*). No nulls in this letter.

Cremona, Biblioteca Statale, ms. Albertoni 97 (register of keys of the Milan chancery), DECODE R2853, image P125, right page: the sheet has the name Gazo and the day 13 January 1461, as the note under the letter does. By the contributor's report the letter values agree. Five signs are only similar on the sheet: `F:` and `qx` (q), `+` (d), `hx` and `ho` (l).

## How it was done (by the contributor)

1. The cipher rows were copied from the DECODE image before any key was tried.
2. A solver (simulated annealing, Italian five-letter model) gave the same text in 9 of 24 runs. At that point 375 of 397 signs had their final value. The rest came from the sense and the clear words.
3. Eight signs of the copy were corrected on the enlarged image, with the text already known.
4. The key sheet was looked for because the note names Gazo. It gave *qua*, *como*, *si*, *che*, King Ferdinand and the Count of Urbino.
5. Control: the same signs in shuffled order gave no text (best score -1547 against -1309).

## What was checked here (30 December 2026, an AI agent)

- `replay.py`: the key on the sign list gives the contributor's printed decryption in all 17 rows, and every departure of the reading is marked.
- The SHA-256 of the sign list is the one he gives; 397 signs, 52 types.
- `python docs/_validate.py gazo1461` (it-cinquecento): the key scores -2.250 a letter, random keys -4.716 (z 8.3), a key fitted to shuffled signs -2.842 at best: **pass**.
- **Not checked:** the images of the letter and of the key sheet, which need a DECODE login. The solver was not run. The contributor quotes a second check, by another AI agent, of 74 of the 397 signs and of the word and name signs against the images. That is his report; four fifths of the signs have had one reader only.

## Transcription doubts

- `F:`, `qx` (q), `+` (d), `hx`, `ho` (l) - read: by the sense and the solver; checked: image (by the contributor, not in the review), decode; only similar shapes on the key sheet, by the contributor
- `8U` (row 10) - read: *Comes Urbini*; checked: image (by the contributor, not in the review), decode; `8` alone is r. The sheet has a crossed 8 for *Comes Jacobus*
- `X..` (row 8) - read: *Rex Ferdinandus*; checked: image (by the contributor, not in the review), decode; the sheet has one dot for *Rex Renatus*

## Remaining gaps

- *slgniore* for *signiore*, *einquanta* for *cinquanta*, *matriae* for *Matrice* (three corrected words) - blocker: illegible; taken as slips of the writer, who says that he is new to cipher
- the sense of *so io al present a squadre*, *et lui mete* (in clear), *Maneri* and *ad oto* - blocker: too-short; each sign has a value, the words stand once

## Escalation

- [x] siblings: the other ten records of catalogue 2405 (R5422, R5436, R5440, R5442, R5446, R5452, R5461, R5472-R5474): R5461 was tried by the contributor with Muse (issue #5439, 31 December 2026) and the key does not read it: 19 of 150 signs have a value, and 134 of 200 shuffled keys score better. The others were not tried here.
- [x] clear-pages: the clear words of the letter are part of the reading; no decipherment is known.
- [x] known-keys: the sheet of 13 January 1461 in Albertoni 97 is the key.
- [ ] print: the printed Sforza correspondence and Cerioni (1970) were not searched.
- [ ] retry: no second transcription of the whole letter.

## Prior art

None found by the contributor on 30 December 2026 (this repository, Zenodo, a published list of keys). DECODE has no decipherment, by the vetting of catalogue 2405 (6 November 2026).

## Files

`transcription.txt` (his rows, unchanged), `key.tsv`, `decryption.txt` (unedited key output), `reading.md`, `translation_en.md`, `replay.py`, `validation.tsv`, `profile.json`.
