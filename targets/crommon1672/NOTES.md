# Van Crommon and Van der Nijenburgh, Maastricht, 27 June 1672: an escort for the five regiments (Nationaal Archief 1.01.02, inv. 11670)

Status: read in part (three letters counted, 220 of 269 cipher words, 81.8%, without the letter of 23 February 1673). The Maastricht letter of 27 June 1672 is read, with the six code words glossed by the register's clear copy of the same letter: 52 of 54 cipher words (96.3%). By the key alone, without those code words: 43 of 54 (79.6%). The two holes are slips in the cipher. Not in the catalogue before.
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
2. The rule was found from the ciphertext: in each passage the capital that opens it is taken as the setting of a shifted 24-letter alphabet. Of the 48 settings (24 shifts, either direction), scored with a 4-gram letter model, it comes out first in **6 of 6** passages with a model of Dutch register text, and in **4 of 6** with a modern Dutch model (maintainers' quick test, 22 Dec 2026), where it is second in P3 and P6. The register text is 203 pages of the States General's registers of secret letters: by their titles, 63% of its letters are from 1672 and 1675, the rest from 1682 to the 1790s. With this model the rule scores **-2.182** per letter; the best of 1,000 keys with the 72 numbers shuffled scores **-3.406**. With the 95 pages of 1672 and 1675 alone it is again 6 of 6, -2.235 against -3.334. Script, letter counts, page list and output: `settings_test/`. The rule was frozen (sha256 bdd6e8cc3bd3a8bc..., `settings_test/key_crommon_v1.txt`) before the clear copy was found.
   - **Corrected 22 Dec 2026.** We first gave -2.049 and -3.453. Those figures come out again exactly, but only with a model that holds 62 pages fetched after the test, two of them this letter's own clear copy. So they were not independent. The figures above use the 203 pages on disk when the rule was tested. Most of the change comes from the other 60 later pages: without the clear copy the larger model gives -2.068 and -3.452, so the clear copy itself moves the score by only 0.019. First place is 6 of 6 in every case, also when the eight pages of inv. 11670 are left out.
   - **What it does not show.** The rule was read off these same six passages, so this is a check of fit, not a held-out test. The "chance about 8 x 10^-11" given before is (1/48)^6, the chance for a rule fixed beforehand, and is withdrawn. The independent evidence is the clear copy, item 3.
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
- [o]f (P2) and r[e]nfort (P6), slips in the cipher - blocker: no-key-material; nothing outside can change what was written; the clear copy shows what was meant.
- Letters to the Prince of Orange (`addition_2026-12-26/`): 7 words with a missing, doubtful or lost figure - blocker: illegible; the clear words show what was meant.
- The same: 30 of 46 codes stand on one place - blocker: no-key-material; other letters of this correspondence with clear words would confirm them.

## Escalation
- [x] siblings: the 64 register pages that name Crommon (58 in inv. 11670, 6 in 11671), in the archive's machine-read text (21 Dec 2026): no other passage in cipher; searches for each code number find them nowhere else.
- [x] clear-pages: the register's clear copy of the Maastricht letter (scans 0549-0550) was found; in the letters to the Prince the clear words of the time stand beside the numbers.
- [x] known-keys: the letter rule and the 20 word codes of the letter of 13 October 1672 were applied to the three letters of the Prince. The Maastricht word list is another one (*van* 573 there, 750 here).
- [x] print: none found.
- [x] key-rebuild: six code words from the clear copy, 20 and 46 more from the clear words beside the numbers; the word list to the Prince is alphabetical from about 390 up, and the new codes fit it.
- [x] retry: every word of the three letters that the rule and the earlier codes do not give was compared with the clear words: 88 have a new code, 7 a missing or doubtful figure (`addition_2026-12-26/NOTES.md`).
- [x] check: `docs/_validate.py` (22 Dec 2026, letters of the key only, 114 types for 225 tokens): underdetermined. The key beats every random key (z 8.4), but a free key fitted to shuffled text scores higher, so on this short text the letter model alone does not decide; the evidence is the register's clear copy.
- [x] check: the clear copy's lines that cover the passages were read on the archive's full image (scan 0549 right).

## The same rule in another letter
Amerongen to the Prince of Orange, 13 October 1672 (inv. 8564, scan 0226): the rule reads its 19 letter words unchanged, against the draft in clear on the facing scan. 20 new word codes. See `addition_2026-12-23/NOTES.md` (Brice Dudout, 23 Dec 2026).

Three more letters of Amerongen to the Prince, 4 October 1672 and 20 and 23 February 1673 (inv. 8564, scans 191, 670-671, 686-688), have the clear words of the time beside the numbers: the rule gives 161 of their 168 letter words whole, and 46 more word codes come from the clear words. Their word list is not that of the Maastricht letter (*van* is 750 in the letters to the Prince, 573 in the Maastricht letter). See `addition_2026-12-26/NOTES.md`.

## Provenance and licence
Images: Nationaal Archief, The Hague, open viewing, not included. Machine-read text of the clear copy: the archive's handwriting-recognition transcription, as published at openarchieven.nl. The register pages behind the letter model are the same archive's transcriptions; `settings_test/` holds their page numbers, checksums and 4-letter counts, not their text, and a script that rebuilds the counts. Reading, key and notes: Andrew Beling (ajbeling), with AI agents.
