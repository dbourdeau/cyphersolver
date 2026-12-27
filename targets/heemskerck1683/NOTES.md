# Coenraad van Heemskerck to Gaspar Fagel, Madrid, 24 June 1683

Status: read (25 December 2026). 301 of 311 cipher words (96.8%); key recovered from ciphertext-only; the clear copy, found afterwards, confirms it.

Nationaal Archief, The Hague, NL-HaNA 3.01.18 (Fagel) inv. 398, scans 0078 (right) to 0082 (left). The States General's envoy in Spain to the Grand Pensionary of Holland; Dutch, in clear with eleven cipher passages, 1,588 numbers. Contributed by Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, issue #3858, 25 December 2026, CC BY 4.0.

**Known at the time.** There is no decipherment on the letter. The writer's letter book, among the papers of the States General (1.01.02 inv. 8618, no. 143, scans 0248R-0252R), has the letter in clear with the cipher passages underlined.

## Cipher

Two to four consecutive numbers for each letter, in alphabetical order. Points divide numbers, commas divide words. No word codes and no nulls. `key.tsv` has the whole table.

| a | b | c | d | e | f | g | h | i | k | l | m |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 6-7 | 8-9 | 10-11 | 12-13 | 14-17 | 18-21 | 22-25 | 26-29 | 30-33 | 34-37 | 38-41 | 42-45 |

| n | o | p | q | r | s | t | u v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 46-49 | 50-53 | 54-56 | 57-59 | 60-62 | 63-65 | 66-67 | 68-71 | 72-75 | 76-79 | 80-83 | 84-85 |

58 and 78 are not used; 57, 74, 76 and 77 occur once each. In the margin of the first cipher page the writer put "a, 6, 7". This looks like the setting of the table, so the same table with another start may be found in other letters. The other cipher letters of this envoy in the repository (`heemskerck1675`, `heemskerck1676`, `heemskerck1694`) have other keys.

## How the key was found

- By eye, from scans 0078R and 0079L: *ick* is written 31.10.34, 32.10.36, 30.10.35 and 31.11.36, and *ende* varies in the same way. A few such words put the numbers in alphabetical order.
- The key was then hashed and time-stamped (25 December 2026, 04:30 UTC, by the contributor's statement; the stamp was not checked here) and used on the four other pages: 896 numbers, all with a value. Its score per letter is -2.45; 1,000 keys with the same blocks and shuffled letters give -4.06 on average and -3.69 at best. One value was wrong: 57 is q, not p.
- The letter book was looked for and opened after that. 1,440 of 1,486 letters agree (96.9%).

Limits: the margin gives one letter of 24. The four pages had been looked at before the key was sealed, so that test is not blind. The independent check is the letter book.

## What it says

The Dutch wanted Spain to put 40,000 men into the Spanish Netherlands. Heemskerck sees no money for it. He will believe no promise, by word of mouth, in writing or by solemn oaths, until one of four things is done: a hand laid on the fleet and the galleons, the royal grants (*mercedes*) withheld, the silver of the churches taken, or crown domains sold. He fears a war with France without England while the Emperor is in a Turkish war: the Rhine and the Netherlands as far as Utrecht would be a work of two years. In all the King's coffers there are not ten thousand rixdollars.

## Checks

- `python -I -B decode.py` decodes `transcription.txt` with `key.tsv`, compares every word with `reading_nl.md` and writes `decryption.txt`: 1,588 numbers, 301 of 311 words.
- The review looked at the margin note, at the lines of *gene[r]alyck*, *gr[oo]ts*, *weeten[s]*, *[q]uae[l]yk* and *suffic[i]ent*, at the struck-out *Crusada heeft*, and at the letter book, scan 0249 (pp. 402-403): the numbers are as transcribed, and the book has the same text in clear with the cipher passages underlined.
- Both copies of the numbers were made by the same reader; 1,586 of 1,588 numbers agree. No person has checked them.
- Nithin Nagarajan, with Claude, had every page copied again blind, without key or transcription (issue #4325, 26 December 2026). The three copies are in `verification/`, as pasted in the issue. The maintainers compared all of them with `transcription.txt` by script: 1,580 of 1,588 numbers agree on the first blind copy of each page (0078R 265 of 267, 0079L 424 of 425, 0079R 379 of 381, 0080L 307 of 308, 0080R 168 of 170, 0081R 37 of 37). Copies 2 and 3 have the SHA-256 sums given for them; the text of copy 1 as pasted does not give the sum that begins c63241cd. No difference changes the key or a word. The seven open words on those pages that are not written over have the same numbers in both copies, so they are what the writer wrote.
- The commas do not follow the words in three places: *particul,iere*, *nederlan,den* and *gaendete* (gaende te).

## Prior art

- This repository, 25 December 2026: no target, catalogue entry or other issue for inv. 398. Issue #254 names Fagel's volumes 385-400 as digitised and partly in cipher.
- HCPortal AI register (copy held in the project): no record.
- Print: seven web searches and a search in Delpher by the contributor, nothing. Not opened: Japikse's edition of the correspondence of William III, Groen van Prinsterer's *Archives*.
- DECODE: not searched.

## Transcription doubts

The ten open words, with the number that does not fit, and three places that the blind copies read differently. Every number was copied twice from the scans by the contributor. The review looked again at the lines of the five words marked \*; the other five rest on the contributor's look at the scans.

- 16 (0078R line 11, `23.14.48.16.64...`, *gene[r]alyck*\*) - read: 16.64; checked: image, decode; the key gives *genesalyck*
- 47.49 (0079L line 6, *gr[oo]ts*\*) - read: 47.49; checked: image, decode; the key gives *grnnts*
- 46 (0079L line 12, *weeten[s]*\*) - read: 46; checked: image, decode; the key gives *weetenn*
- 59 (0079L line 18, *gemanq[u]eert*) - read: 59.14; checked: image (contributor only), decode; the key gives *gemanqeert*, with no u
- 10 (0079R line 1, *hou[d]en*) - read: 10; checked: image (contributor only), decode; the key gives *houcen*
- 73 (0079R line 5, *[v]an*) - read: 73; checked: image (contributor only), decode; the key gives *wan*
- 10 (0079R line 11, *parti[c]uliere*) - read: 10; checked: image (contributor only), decode; 10 and 18 are written over each other; 10 gives c
- 54 (0079R line 22, *n[o]orden*) - read: 54; checked: image (contributor only), decode; the key gives *nporden*
- 57, 41 (0080R line 4, *[q]uae[l]yk*\*) - read: 57.71.6.14.41.80.34; checked: image, decode; figures written over
- 16 (0080R line 1, `6.38.40.16.65`, *alles*) - read: 16; checked: image (blind copies of issue #4325 and the review), decode; the 1 is very pale, and two blind copies have only 6 (*allas*); counted as read
- 68 (0078R line 13, `68.6.48`, *van*) - read: 68; checked: image, decode, clear copy; the first figure is written over in dark ink, and two blind copies have 83 and 88
- 51 (0078R line 8, `23.16.41.52.51.70.15.49`, *gelooven*) - read: 51; checked: image, decode, clear copy; two blind copies have 54, but the review sees 5 and a dotted 1
- 10.14 (0080R line 5, *suffic[i]ent*\*) - read: 10.14; checked: image, decode; the key gives *sufficent*, with no i

## Remaining gaps

| gap | blocker |
|---|---|
| Ten words: gene[r]alyck, gr[oo]ts, weeten[s], gemanq[u]eert, hou[d]en, [v]an, parti[c]uliere, n[o]orden (slips or a figure written over), [q]uae[l]yk, suffic[i]ent | no-key-material: the key does not give them; the letter book has each of them |
| Numbers 58 and 78 | no-key-material: not used in this letter |

## Escalation

- [x] siblings: the other letters of inv. 398 were not searched for this cipher here; the contributor names none.
- [x] clear-pages: the letter book, 1.01.02 inv. 8618.
- [x] known-keys: the repository's Heemskerck keys are other tables.
- [x] print: nothing found.
- [x] key-rebuild: done, from the numbers.
- [x] retry: the ten holes were compared with the letter book.

No image is copied here.
