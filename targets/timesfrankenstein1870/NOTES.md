# The FRANKENSTEIN notices in The Times, 1870 (`timesfrankenstein1870`)

Status: read. Four notices, one key: No. 1734 46 of 51 words, No. 1735 38 of 40, No. 1739 33 of 33, No. 1747 25 of 26; together 142 of 150 (94.7%) by the key alone.
Key state: complete (three shifts).

**Prior solution.** Alice Clay printed the text of No. 1734 in 1881, in the introduction to *The Agony Column of the "Times" 1800-1870*. She gave no key. She named Nos. 1735, 1739 and 1747 as the same disguise and did not translate them. So No. 1734 is a re-reading here. We found no earlier reading of the other three, and no earlier key. J. Palmer, *The Agony Column Codes & Ciphers* (2005), was **not checked**; it may have them.

The Times (London), personal column: 8 and 9 April 1870 (Clay 1734), 25 April (1735), 10 May (1739), all headed FRANKENSTEIN, and 28 June 1870 (1747), headed TRUBNER. Not in the catalogue. The sweep `research/sweep_2026-12-13_blackseal` had met the series and left it out because of Clay.

[Cipher](transcription.txt) · [key](key.tsv) · [script](replay.py) · [key output](decryption.txt) · [reading](reading.md)

## What they say

Questions are answered by number. A diary is sent in parts: thirty sheets are ready in April, four sheets were left out by chance in May, and in June an envelope burst because it was so full. The notice of 10 May says "Next cipher Trubner", and the next one stands under that word seven weeks later. Who the writers were is not known. The words are those of people in love (*darling*, *dear pet*); that they were kept apart, and that Caroline and Sarah were servants or go-betweens, would be guesses.

## Key

Each letter is moved forward 3, then 2, then 1 places, and so on: `three` becomes `wjshg`. Spaces do not count. The count starts again with each notice. In No. 1734 it also starts again at *any* (word 29) and at *put* (word 45); there the sender or printer probably lost or added a letter.

## How it was read

Andrew Sabo (lessoteric), with Claude, issue #6066. A machine pass over the McGill corpus "Ciphers of The Times" found the rule on 23 December 2026; the readings were completed from Clay's print on 26 December.

## What was checked

- The four texts equal Clay's print (Project Gutenberg ebook 54658) letter for letter: 206, 174, 158 and 92 letters.
- Our own script gives the readings: 622 of 630 letters fit. A word with one wrong letter is a hole.
- Letter frequency alone, every shift at each of the three places: 3, 2 and 1 win, and the next shift is at least 100 log units behind (see `replay.py`). So the key follows from the cipher.
- Statistical check (`docs/_validate.py`, `validation.tsv`): pass.
- Two web searches and two posts of the McGill library: no reading of Nos. 1735, 1739 and 1747.

Not checked: the pages of The Times, the McGill corpus text, and Palmer 2005. The contributor's machine-read copy has the third notice on 11 May (Clay: 10 May). The contributor's own script was not run. No person has checked the reading.

## Transcription doubts

- none: the text is copied from a printed edition and was compared with it letter for letter; the newspaper itself was not seen.

## Letters that do not fit the key

- letters 67, 85, 146, 151 and 159 of No. 1734 - Clay prints a, h, u, u, i; the key needs x, l, n, n, l (*seizure*, *signature*, *me*, *will*, *give*).
- letters 38 and 70 of No. 1735 - Clay prints q, n; the key needs g, u (*well*, *diary*).
- letter 32 of No. 1747 - Clay prints q; the key needs g (*sheet*).
- *ofyour* (No. 1735) - printed as one word and counted as one word.

## Remaining gaps

- eight letters that do not fit the key - blocker: illegible (slips of the sender, the printer or Clay; the newspaper page was not seen)

## Escalation

- [x] siblings: four notices found; the contributor searched the McGill corpus for 1860 to 1879
- [x] clear-pages: Clay's text of No. 1734 agrees
- [x] known-keys: not needed
- [x] print: Clay 1881. Not checked: Palmer 2005
- [x] key-rebuild: complete
- [x] retry: all four decoded with the full key

## Provenance and licence

Key, readings and texts: Andrew Sabo, with Claude, issue #6066, CC BY 4.0, code MIT. Cipher texts: Alice Clay 1881 (public domain). Corpus: McGill University Library, "Ciphers of The Times". `replay.py` was written by the review.
