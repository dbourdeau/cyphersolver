# antici1458: Bartolomeo Antici da Recanati to Francesco Sforza, [30 August 1458] (Milan State Archives, Carteggio Visconteo-Sforzesco cart. 1597 no. 140; DECODE R5440)

Status: read. 322 of 336 cipher words (95.8%). Method: key recovered from ciphertext-only, an independent re-solution: the text stands in print from a decipherment of the Milan chancery. Contributed by Mikael Hammarlind, with Claude, issue #5549, 30-31 December 2026, CC BY 4.0.

## The letter

One leaf, two pages (pencil 133 and 134; 133 comes first), clear Italian and cipher mixed, 58 rows, 1,465 cipher signs. No date, no signature: "Data ut in litteris". It was in catalogue 2405 (sign family G, eleven records).

- **Writer, addressee, date.** Bartolomeo Antici da Recanati to [Francesco Sforza], [30 August 1458]: by the edition, not from the leaf.
- **In print.** F. Senatore, *Dispacci sforzeschi da Napoli*, II (Salerno 2004), no. 36, from ASMi, Sforzesco, Potenze Estere, Napoli 1250, ff. 48-49: an undated decipherment by the Milan chancery "from a lost original in cipher". R5440 is a witness in cipher of that letter. Whether it is the lost original or a copy is not known.

**What it says.** Most barons have left the court of King Ferrante angry. They asked for too much, and he gives the offices to Catalans, above all to don Inico (Iñigo d'Avalos). The duke should write to the king in his own hand. The Count of Fondi complains that the king owes him his state and grants him nothing.

## The key

`key.tsv`, 50 signs: 37 for letters, three for words (*che, qua, que*), two for the king (LO, f), eight nulls. No key sheet is known. After the printed text was found, the contributor changed N (n to x, one place), f (a null to the king's name, one place) and gave LO its meaning (seven places).

## How it was done (by the contributor)

1. Rows S01-S29 and R01-R20 were copied from the DECODE images before any key was tried.
2. A solver (simulated annealing, Italian five-letter model, clear words as context) gave the same key in 15 of 16 restarts.
3. The key was frozen, nine more rows were copied, and the key gave good Italian there too. The same reader copied both parts, so the test is not blind.
4. b / b- and pi / PI were split on the image after the text was known.
5. The printed text was found last. It settled the 14 marked words.

## The count

336 cipher words by the contributor (*l'* and *d'* as words). Holes: 14, the words that the key alone does not give: *per* (no sign), *advisata*, *omne*, *per* (sign for *que*), *el re Ferrando*, *extreme*, *regni*, *refermato*, *fratello*, *el*, *signore*, *Bucino*, *Fundi*, *pegiore*. LO counts as read: the chancery's clear text of the same letter has *soa maiesta*, *la maiesta soa* or *la maiesta del re* at all seven places. With LO as a hole it is 315 of 336 (93.8%). The chancery text also gives most of the 14 words, so 95.8% is the low figure.

## What was checked here (30 December 2026, an AI agent)

- `replay.py`: key and sign list give the printed decryption in all 58 rows; every departure of the reading is marked. 1,465 signs, 1,434 with a value, 24 nulls in the issue (23 after f was moved), 7 LO: his figures.
- The SHA-256 of the 58 rows is the one he gives.
- The chancery text was read in the open data of the edition (file ar63-1-36, CC BY-NC-SA 4.0; not copied here). It is the same letter, sentence by sentence.
- `python docs/_validate.py antici1458` (it-cinquecento): the key scores -2.13 a letter, the best of 200 random keys -3.67, a key fitted to shuffled signs -2.96 at best: **pass**.
- **Not checked:** the images, which need a DECODE login. The solver was not run. The contributor reports that a second AI agent compared all 1,465 signs with the images: 1,464 agree, one is doubtful.

## Transcription doubts

- `x` (S04, sign 18) - read: e; checked: image (by the contributor, not in the review), decode; a shape like p; the word is *omne* in the chancery text
- `b` (S20, S22, R10) - read: c; checked: image (by the contributor, not in the review), decode; the sense wants f, which is b with a bar at the foot
- `q BB cl` (R07) - read: nfd; checked: image (by the contributor, not in the review), decode; the chancery text has *Bucino*
- `+` (S02) - read: null; checked: image (by the contributor, not in the review), decode; it may be a, in *advisata*

## Remaining gaps

- *Bucino*, for which the key gives *nfdino* - blocker: illegible; not looked at again on the image
- the exact words behind LO - blocker: no-key-material

## Escalation

- [x] siblings: the contributor tried the key unchanged on R5422, R5442, R5446, R5452, R5472, R5473 and R5474. It reads none of them. R5461 was not tried with it; the Gazo key does not read R5461 (his report).
- [x] clear-pages: the clear words of the leaf are part of the reading; the chancery's decipherment is in print.
- [x] known-keys: no key sheet found by the contributor.
- [x] print: Senatore 2004, no. 36.
- [x] retry: a second look at all signs by another AI agent (contributor's report).

## Files

`transcription.txt`, `key.tsv`, `decryption.txt`, `reading.md`, `translation_en.md`, `replay.py`, `validation.tsv`, `profile.json`.
