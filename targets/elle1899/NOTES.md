# Le Journal, notices headed "Elle", "6.", "13." and "24.", April to July 1899

Status: read in part, 31 December 2026: 65 of the 82 cipher words (79 %) come straight from the key. The other 17 count as holes: 15 are clear words with a wrong or missing letter in the print, 1 is a proposal and 1 a probable name.

| Date | Heading | Cipher words | Holes | State |
|---|---|---|---|---|
| 12 April | Elle | 10 | 4 | read in part |
| 3 May | Elle | 10 | 2 | read (short-text floor) |
| 6 May | Elle | 9 | 2 | read (short-text floor) |
| 24 May | Elle | 12 | 2 | read (short-text floor) |
| 8 July | 6. | 10 | 0 | read |
| 19 July | 13. | 11 | 4 | read in part |
| 26 July | 24. | 20 | 3 | read in part |
| all | | 82 | 17 | read in part |

Numbers printed as figures are not counted. A text of fewer than 40 cipher words with at most 2 holes is read by the short-text floor.

Seven notices in the *Petite correspondance* of *Le Journal* (Paris), 12 April to 26 July 1899. Four are headed "Elle"; the three of July are headed "6.", "13." and "24.". All seven use one key, and three of the "Elle" notices and one of July close or nearly close with *baisers fous* or *rend fou*, so they are probably one correspondence. That is an inference: only the key is certain.

## Source

BnF, *Le Journal*, `cipher.txt` gives the ark, the view and the transcription of each notice. They were found in the OCR of the Hugging Face dataset PleIAs/French-PD-Newspapers and then read from the BnF page images. On 31 December 2026 the AI agent compared the seven notices again with the scans at full size (pages about 7,000 pixels wide), above all the 17 words that count as holes. Every letter is printed clearly and is as given in `cipher.txt`, so the slips are in the print, not in this copy. The agent knew the text when it did this, and no person has checked it independently.

## Found before

This project's own review of French newspaper notices (13 December 2026, PR #2206, `research/audit_2026-12-13_french_shifts/review.tsv`) already lists five of the seven, with this shift in its 26-letter form and a machine text that is close to readable: records 10265 (3 May), 10351 (24 May), 10356 (8 July), 10373 (19 July) and 10047 (26 July). I did not know this when I read them, and copied them again from the scans. New here are the notices of 12 April and 6 May, which the review does not list, the alphabet without w, the copies from the scans, the readings and the translations.

## The cipher

A shift of six places in an alphabet of 25 letters without w: a is written g, b h, ... s z, t a, ... z f (`key.tsv`). Words are kept apart, accents dropped, and numbers left as figures.

The method is a known one on the project: issue #4932 (bryceadams) reads other *Le Journal* series in 25-letter shifts, among them one with this same shift under another heading. The seven notices here are not in it.

## Text

The 25-letter alphabet explains what the review's machine text gets wrong: with w left out, *baitest* becomes *baisers* and *secv leuuse* becomes *reçu lettre*.

| Date | Reading |
|---|---|
| 12 April | Serai [vendredi] [dix] heures et [trois] heures devant [magasins] Printemps. |
| 3 May | Pensée [posséder] [bientôt] mignonne adorée pendant cinq heures rend fou. |
| 6 May | [Oublié] écrire. [Apporterai] gros journal pas sage. Baisers fous. |
| 24 May | Tâche [coucher] campagne dimanche 28. Irai dix heures soir. Baisers [fous]. Écris Carcassonne. |
| 8 July | Reçu lettre. Serai quinze au 20 Limoges. Organiserons Vichy. Baisers fous. |
| 19 July | Reçu [lettre]. Petit [colonel] sera dimanche Limoges. [Écris] ami mange 3 [amis]. |
| 26 July | Merci lettre {si} adorée. Écris encore. Rien changé. {Loul} [écrira] Vichy et mangera jolie mardi matin et soir. Prévenez 3 amis. |

Marks: [ ] = clear word with a wrong or missing letter in the print; { } = proposed. Both are holes in the count. The punctuation is partly mine. English in `translation_en.txt`; `decode.txt` is the output of the key as it comes; `results/compare.txt` sets the print, the key's output and the reading of every word side by side.

The slips are letters that look alike in handwriting (o and k, d and a, u and n, v and i). In `gwuyaoygc` (6 May) the printed w, a letter the alphabet does not have, is a handwritten *vv*, the double p of *apporterai*.

## Why the reading is right

- `scripts/check.py` tries every shift of the 25- and the 26-letter alphabet. This key turns 49 of the 72 words of four letters or more into French words. The next best is the same shift in 26 letters (7 words); all the others give 0.
- "Dimanche 28" in the notice of 24 May 1899: 28 May 1899 was a Sunday.

## Transcription doubts

- none: the contributor's agent compared all seven notices with the scans at full size and found every letter printed clearly; the wrong letters listed under Remaining gaps are in the print.

## Remaining gaps

- 15 misprinted words, in [ ] above - blocker: illegible; the wrong letters are on the sheet, and each notice is printed once.
- `ro` (26 July) gives *li*; {si} fits the sense but needs a z set as r - blocker: too-short; nothing else in the notice settles it.
- `rubr` (26 July) gives *Loul*, probably a name or a pet name - blocker: no-key-material; it occurs once, and no outside source was searched for it.
- The end of the 19 July notice and the middle of the 26 July one are clear word by word, but their sense is not ("ami mange 3 amis", "mangera jolie") - blocker: too-short; no other notice explains them.
- The writer and the addressee - blocker: no-key-material; the notices give no name but perhaps *Loul*.

## Other notices

Only March to October 1899 was searched, by OCR, and a badly garbled notice could have been missed.

## Escalation

- [x] siblings: Le Journal of March to October 1899 was searched by OCR with this key; the seven notices are what was found.
- [n/a] clear-pages: no clear copy of a newspaper notice is known.
- [x] known-keys: the shift is the one of the notice A. E. F. T. Q. M. of 1901 (journalshifts1899), another heading and year.
- [x] print: this project's list of 13 December 2026 has five of the seven (see Found before).
- [x] key-rebuild: the key is complete, one shift.
- [x] retry: the 17 words that count as holes were looked at again on the scans by the contributor's agent.

Could still be done:

- Search *Le Journal* before March and after October 1899 for the same key (`hgozkyz` = baisers, `nkbykz` = heures).
- A person who has not seen the text should copy the notices from the scans.

An AI agent (Claude) did this work for the contributor; no person has checked it.

## Same key

Some notices here use the key of `targets/lili1899` (chikchikchak, PR #5953, 1 January 2027), which has the full list of notices in that key; see its NOTES.md.
