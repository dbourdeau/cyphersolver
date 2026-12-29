# figaro1879dia: DIA in Le Figaro, 24 and 30 July 1879

Status: **read**
Key state: recovered

Catalogue 12794. Le Figaro (Paris), personal notices. No image is kept here.

- 24 July 1879, DIA: [18790724-DIA](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790724-DIA.jpg); 72 signs; 11 of 12 cipher words read (91.7%, short-text floor): read
- 30 July 1879, DIA: [18790730-DIA](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790730-DIA.jpg); 17 signs; 2 of 2 cipher words read (100.0%): read

Together 13 of 14 cipher words read (92.9%). Words printed in clear are not counted. Method: key recovered from ciphertext-only.

## The key

The letters without W stand in a square of five by five. For the letter in row r and column c (counted from 0), the second figure is r minus c (modulo 5) and the first figure is 4 plus the rest of (4 minus r minus c) divided by 5; a first figure 4 is left out. So 0 to 4 are single figures (M, E, Q, I, U), 50 to 84 are pairs, and 9 is the space. The table is in key.json.

## Why the key is right

- The table is a rule, not a free choice of 24 signs. It reads both notices, and the words fit the clear French around them (*Je jure, ai écrit tous les jours et t’adore*).
- The same correspondent’s later table (14 August 1879 on, read by Didier Müller) has five letters as signs, and they stand for A, G, M, S and Z: the five letters of the column 0 here. The review checked this in Müller’s table.
- 24 July 1879 was a Thursday, and the later notices have *let.*, *mille bais.* and *touj.* in the same style.

## How sure the words are

A word counts as read only when the key gives it exactly. A word with a wrong, missing or extra letter is a hole, also when the meaning is plain; in reading.md it carries square brackets where we put a letter right. Words that the writer cut short are completed by us in round brackets.

## Checked in the review (29 December 2026)

An AI agent compared every sign with the crops on Didier Müller's site and ran the key by script. Differences are listed below. No earlier reading was found. No person has checked the signs or the reading.

## Transcription doubts

- 1638137096473464 (24 July) - read: 6 before the last 4; checked: image, decode; the figure is faint and looks like C or 6. The key gives *tout*.
- 035454197480370 (24 July) - read: 5454; checked: image, decode; the key gives *mihhe*; 5151 (mille) is wanted. Counted as a hole.

## Remaining gaps

- 24 July 1879: 035454197480370 - blocker: too-short; a wrong, missing or worn sign; the notice was printed once, so nothing can prove the correction

## Escalation

- [x] siblings: the project's lists of French newspaper notices and the contributor's sweep were searched for the same heading; what was found is named above.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: the keys of the French newspaper notices in this repository were compared.
- [x] print: Müller's list and Reinhard's list have no reading of these two notices.
- [x] key-rebuild: the key is a rule.
- [x] retry: the open words were read again on the scan.

## Credit

Bryce Adams, with Antigravity (Gemini): transcription, key, reading and translation (issue #4963, CC BY 4.0). Counts, comparison with the scan and files: the review (AI agent).
