# Civil governor of Évora to the Minister of the Interior, 12 August 1927 (catalogue 11659)

Status: read. 69 of 70 code groups (98.6%) by the strict count; the hole is one group with a wrong figure.
Key state: recovered. A printed code book and a page rule.

[Transcription](transcription.txt) · [key](key.tsv) · [script](decode.py) · [output](decryption.txt) · [reading](reading.md) · [English](translation.md)

## What it says

The civil governor has heard from the commander of the region that Lieutenant Morais Sarmento fired two shots at the President of the Republic (General Carmona) that morning and missed. Few officers of the garrison know it yet. He sends congratulations to the President and asks for news to calm the town, where rumours spread after the afternoon train.

This is the day of the "Fifis" coup attempt.

## Key

The *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890), [on Google Books](https://books.google.com/books?id=zNuWr_gIfCoC): 100 numbered lines on a page. The page heading is blank, so each office numbered the pages as it liked.

Rule, for a group abcde: the line is *ea*, the page number is *bcd*. The numbers run from 288. Up to 405 the printed page is the number minus 287 (pages 1-118); from 406 it is 644 minus the number, so the second half of the book is numbered backwards (406 is page 238). 44755: number 475, page 169, line 54, *Presidente da republica*. The rule was found from the telegram itself.

## What was checked

- The rule gives the page and line of all 61 rows (`python decode.py --check`).
- Eleven or more entries stand in other folders with their own page rules, and all of them agree, for example *Boato*, *Guarnição*, *Official*, *Dois*, *Comboio*, *Commandante*, *Tarde*. The contributor counts 15.
- Clear endings follow the groups and fit them: *Tiro* + s, *Official* + es, *Felicitação* + oes, *Espalhar* + am.
- The review did not open the scans (the viewer is closed to scripts) or the book.

## Prior work

None found: the catalogue search of 21 December 2026 found no reading. The groups on the form are ticked in pen, so somebody looked them up at the time; that decipherment is not known.

## Transcription doubts

- 23348 (line 2) - read: 23348; checked: image (contributor), decode; probably 24348 (*Vida*).

## Remaining gaps

- 23348 - blocker: no-key-material (a wrong figure of the sender or the line; no second copy is known)

## Escalation

- [x] siblings: the same book with other page rules: guine1917, rocha1916, palma1916, bafata1934 and others
- [x] clear-pages: none on the sheet
- [x] known-keys: the book of 1890, new page rule
- [x] print: catalogue search; none
- [x] key-rebuild: not needed
- [x] retry: the one doubtful group, explained

## Provenance and licence

Transcription, rule, reading and translation: Lance Skarada (lskarada) with Antigravity, issue #4285, CC BY 4.0. Book identified by joaocpst-code. Catalogue entry: Daniel Bourdeau. No other person has checked the reading.
