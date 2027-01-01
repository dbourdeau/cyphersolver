# journalshifts1899: Shifted alphabets in Le Journal, 1899 to 1902 (fourteen notices, eleven headings)

Status: **read in part**
Key state: recovered

Not in the catalogue. Le Journal (Paris), personal column, BnF JOD-220. No image is kept here.

- 29, 2 May 1900, p. 6, [bpt6k7625302t](https://gallica.bnf.fr/ark:/12148/bpt6k7625302t/f6.item): 24 of 26 cipher words, read
- D. 11 (first), 12 July 1899, p. 4, [bpt6k7622553w](https://gallica.bnf.fr/ark:/12148/bpt6k7622553w/f4.item): 14 of 15 cipher words, read
- D. 11 (second), 12 July 1899, p. 4, [bpt6k7622553w](https://gallica.bnf.fr/ark:/12148/bpt6k7622553w/f4.item): 14 of 15 cipher words, read
- D. 11, 19 July 1899, p. 4, [bpt6k76225601](https://gallica.bnf.fr/ark:/12148/bpt6k76225601/f4.item): 13 of 14 cipher words, read
- D. 11, 13 December 1899, p. 4, [bpt6k7622708r](https://gallica.bnf.fr/ark:/12148/bpt6k7622708r/f4.item): 6 of 7 cipher words, read
- B. J. M., 13 December 1899, p. 4, [bpt6k7622708r](https://gallica.bnf.fr/ark:/12148/bpt6k7622708r/f4.item): 7 of 8 cipher words, read
- A. B. R., 10 February 1900, p. 6, [bpt6k7625220d](https://gallica.bnf.fr/ark:/12148/bpt6k7625220d/f6.item): 9 of 9 cipher words, read
- A. E. F. T. Q. M., 8 August 1901, p. 6, [bpt6k76241534](https://gallica.bnf.fr/ark:/12148/bpt6k76241534/f6.item): 8 of 10 cipher words, read
- A. R. L., 16 December 1901, p. 5, [bpt6k7624283m](https://gallica.bnf.fr/ark:/12148/bpt6k7624283m/f5.item): 34 of 34 cipher words, read
- H. X., 16 December 1901, p. 5, [bpt6k7624283m](https://gallica.bnf.fr/ark:/12148/bpt6k7624283m/f5.item): 8 of 8 cipher words, read
- K. 7, 6 October 1902, p. 6, [bpt6k76260965](https://gallica.bnf.fr/ark:/12148/bpt6k76260965/f6.item): 21 of 21 cipher words, read
- Bébé, 1 December 1902, p. 6, [bpt6k7626151x](https://gallica.bnf.fr/ark:/12148/bpt6k7626151x/f6.item): 14 of 14 cipher words, read
- 12, 14 July 1900, p. 8, [bpt6k76232038](https://gallica.bnf.fr/ark:/12148/bpt6k76232038/f8.item): 5 of 6 cipher words, read
- Salve 21, 10 August 1901, [bpt6k7624155z](https://gallica.bnf.fr/ark:/12148/bpt6k7624155z): 17 of 24 cipher words, read in part

194 of 211 cipher words read (91.9%). Method: key recovered from ciphertext-only. A word with a wrong, missing or supplied letter counts as not read; a word cut short by the writer counts as the key gives it. A text of fewer than 40 cipher words with at most 2 holes is read by the short-text floor.

## Found before

This project's own review of French newspaper notices (13 December 2026, PR #2206, research/audit_2026-12-13_french_shifts) lists these notices with their steps, from machine text (12 of 14 July 1900 is its record 10019). The contributor did not know it, copied them again and gives readings and translations.

## The key

The step is given for each notice in key.json: 1 for A. R. L., Bébé, D. 11, K. 7, A. B. R. and B. J. M.; 2 for H. X.; 3 for 29; 7 for Salve 21; 19 for A. E. F. T. Q. M. The notice 12 is moved 7 places the other way, and its cipher alphabet has W and leaves out K: A is T, B is U, C is V, D is W … Z is S.

## Why the key is right

- One step reads each notice from the first word to the last. There are only 25 steps to try, so chance cannot make a French sentence.

## Checked in the review (29 December 2026)

The notices 29 (2 May 1900), D. 11 and B. J. M. (13 December 1899), A. R. L. and H. X. (16 December 1901) were compared with the BnF scans by an AI agent. B. J. M. is given here with its clear words; the others agree. The remaining nine, with 12 of 14 July 1900, were not compared. check.py applies the key and gives decryption.txt. No person has checked the readings.

## Transcription doubts

- none beyond the misprinted words listed below - read: as printed; checked: decode

## Remaining gaps

- misprinted words (*jiur*, *nouvellos*, *Vouz*, *mihtes*, *jeudr* ...) - blocker: illegible; wrong letters on the sheet; each notice is printed once
- *fi* (12 July 1899), *ecr* (8 August 1901) - blocker: too-short; nothing in the notice explains them

## Escalation

- [x] siblings: notices with the same heading in this project's list of 13 December 2026 and in the contributor's issues.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: compared with the keys of the other French newspaper notices here.
- [x] print: Müller's list covers Le Figaro only; nothing found on the web.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: the words left open were tried again with the letters next to them.

## Credit

Bryce Adams (https://bryce.se), with Antigravity (Gemini): copy, key, readings and translations (issues #4932 and #5186, CC BY 4.0). Counts, comparison with the scans and files: the review (AI agent). The first key: this project's review of 13 December 2026 (PR #2206).

## Same key

Some notices here use the key of `targets/lili1899` (chikchikchak, PR #5953, 1 January 2027), which has the full list of notices in that key; see its NOTES.md.
