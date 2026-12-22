# Van Crommon and Van der Nijenburgh, Maastricht, 27 June 1672: an escort for the five regiments (Nationaal Archief 1.01.02, inv. 11670)

Status: read, with the six code words glossed by the register's clear copy of the same letter: 52 of 54 cipher words (96.3%). By the key alone, without those code words: 43 of 54 (79.6%). The two holes are slips in the cipher. Not in the catalogue before.
Key state: the letter alphabet recovered from the ciphertext; the six code words known only from the clear copy.

## How the cipher works
The writers use a 24-letter alphabet (i = j, u = v) and the numbers 25 to 96, three runs of 24. Each passage in cipher opens with a capital letter written in clear. That letter is the first letter of the text and also sets the alphabet: 25 stands for it, 26 for the next letter, and so on round the alphabet; 49 and 73 start the second and third runs at the same letter. Numbers above 96 are code words. The groups are written with colons between them and with no word division.

The second passage, as the register has it ("T" = the capital):

| cipher | T | 35 | 371 | 40 | 68 | 90 | 59 | 67 | 44 |
|---|---|---|---|---|---|---|---|---|---|
| letters | t | e | (code) | k | o | m | e | n | o |
| reading | Te | | doen | komen | | | | | over ... |

With "T" set at 25, 35 is ten places on from t round the alphabet: e. Code 371 is "doen" (from the clear copy).

## What was happening
The French army that invaded the Republic in 1672 left some 10,000 men in garrisons blocking Maastricht, a Dutch stronghold on the Meuse, while the rest crossed into the Republic; on 12 June it crossed the Lower Rhine. [1] Marinus van Crommon and J. van der Nijenburgh were the States General's deputies with the troops at Maastricht ("Gedeputeerden ende gevolmachtighden te velde tot Mastricht"). [2] The States had ordered, on 11 June and again on 23 June, that five regiments held in Maastricht be brought out to the field army. The deputies, the Rhinegrave (governor of the town) and the officers judged the march impossible. In this letter to the States' deputies at Brussels they propose that the Count of Monterey, the Spanish governor at Brussels, send an escort of two thousand horse or more by Zoutleeuw, Sint-Truiden and Tongeren to meet the troops, and send a sufficient reinforcement to Maastricht, whose small garrison could not otherwise hold it. [2] The words in cipher are those that would tell the enemy where and how: the escort, the route's purpose, the place and time, and the weakness of the garrison.

[1] *Rampjaar*, https://en.wikipedia.org/wiki/Rampjaar (read 21 Dec 2026). [2] The letter itself and the register's clear copy (below); the deputies' title from their letter on scan 0548.

## Documents
| | where | what |
|---|---|---|
| the cipher copy | Nationaal Archief, The Hague, 1.01.02 (States General), inv. 11670 (registers of incoming secret letters, 1672), scan 0569 | "Bijlage" in the register: the deputies' letter to the States' deputies at Brussels, Maastricht 27 June 1672, signed Crommon and Nijenburgh; six passages in cipher, no decipherment |
| the clear copy | the same register, scans 0549 (lower left and right page) and 0550 (top left) | the same letter, same date and signatures, in clear: `parallel/clear_copy_0549.txt` |

Both are on the archive's site in open viewing. The register's clear copy was found on 21 Dec 2026, after the alphabet key had been frozen, by searching the archive's machine-read text of these registers for the letter's clear words.

## How the key was found
1. Two transcriptions of scan 0569, the second without sight of the first; they agree on all 234 groups and capitals.
2. The rule was found from the ciphertext: in each passage the capital that opens it, taken as the setting of a shifted 24-letter alphabet, gives the best 4-gram score of all 48 settings (24 shifts, either direction) in 6 of 6 passages (chance about 8 x 10^-11); 1,000 keys with the 72 numbers shuffled score at best -3.453 per letter against -2.049 (contributor's test; script not filed; not rerun at the review of 22 Dec 2026, where a quick test with a modern Dutch model put the claimed setting first in 4 of 6 passages and second in the two short ones, P3 and P6). The rule was frozen (sha256 bdd6e8cc...) before the clear copy was found.
3. The clear copy then tests it: decrypted by the key alone, with the code words left out, 0.899 of the letters agree in order with the clear copy; the best of 1,000 shuffled alphabets under the same rule reaches 0.414 (`parallel/compare.py`).
4. The six code words have no value from the ciphertext. The clear copy gives each, and each fits every place it occurs: 573 van (3 times), 371 doen (twice; once as "doen" + clear "lick" = doenlick), 355 daer, 564 Trouppes, 569 tijdt, 521 Stadt.

## Who read it before
The States General's office: their register holds the same letter in clear (scans 0549-0550), so it was readable in 1672. Our contribution is the alphabet key, found from the ciphertext, and the check against the clear copy. We found no print and nothing in this repository's catalogue, leads or targets. Searched again on 22 December 2026 for the write-up: the HCPortal AI Decipherment Register (2,184 entries; Crommon, Nijenburgh, Maastricht, inv. 11670), the project's copy of the DECODE record list (10,106 records) and the web: nothing.

## Conventions
The reading keeps the spelling of the key; word division is ours (the cipher has none). °word = a code word whose value comes from the clear copy. A bracket marks a hole. `count_words.py` gives both counts. `decrypt.py` writes `decryption_maastricht.txt` (code values from key.tsv) and, with `--key-alone`, `decryption_maastricht_key_alone.txt`. `letter_dutch.md` and `letter_english.md` give the whole letter, from the clear copy, with the passages in cipher in our reading.

## Corrections in the reading, each counted as a hole
| place | key gives | read as | ground |
|---|---|---|---|
| P2 | oif | [o]f | an extra letter (clear copy: of) |
| P6 | rhnfort | r[e]nfort | 39 gives h where e (36, 60 or 84 under S) is meant; clear copy: renfort |

## Transcription doubts
- none: the two transcriptions agree on all 234 groups and capitals

The clear words at the edges of the passages differ slightly between them and are not counted.

## Remaining gaps
- [o]f (P2) and r[e]nfort (P6), slips in the cipher - blocker: nothing outside can change what was written; the clear copy shows what was meant.

## Escalation
- [x] siblings: the 64 register pages that name Crommon (58 in inv. 11670, 6 in 11671), in the archive's machine-read text (21 Dec 2026): no other passage in cipher; searches for each code number find them nowhere else.
- [x] print: none found.
- [x] check: `docs/_validate.py` (22 Dec 2026, letters of the key only, 114 types for 225 tokens): underdetermined. The key beats every random key (z 8.4), but a free key fitted to shuffled text scores higher, so on this short text the letter model alone does not decide; the evidence is the register's clear copy.
- [x] check: the clear copy's lines that cover the passages were read on the archive's full image (scan 0549 right).

## Provenance and licence
Images: Nationaal Archief, The Hague, open viewing, not included. Machine-read text of the clear copy: the archive's handwriting-recognition transcription, as published at openarchieven.nl. Reading, key and notes: Andrew Beling (ajbeling), with AI agents.
