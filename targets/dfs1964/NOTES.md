# Governor Raymundo Abarca Alarcón to Luis Echeverría, Chilpancingo, 5 November 1964: cipher circular I-396 (AGN, DFS caja 2851-A-60-10-08 a 69-05-20, item 42550; catalogue 5467)

Status: in progress (round-33 review, 10 Dec 2026). The telegram decodes in full with the Gobernación letter table
rebuilt from eight cipher-and-clear pairs of the same folder, and it reads as Spanish, but by the read bar 57 of its 287
cipher words carry a letter the key does not give (clerk's and telegraphist's slips corrected in the reading), so
230 of 287 (80.1%) are read; and nothing could be compared with the scans from here: the archive host
(biblioteca.archivosdelarepresion.org) is refused by this session's network proxy, which is not an outside blocker.

Archivo General de la Nación (Mexico), Dirección Federal de Seguridad, caja 2851-A-60-10-08 a 69-05-20, digitised by the
Biblioteca Digital de los Archivos de la Represión, item 42550 ("Telegramas cifrados y descifrados ... 1964", 47 images),
images 15-19 (pencilled ff. 18-22): Telégrafos Nacionales circular I-396, Chilpancingo, 5 Nov 1964, Dr. Raymundo Abarca
Alarcón, Governor of Guerrero, to Lic. Luis Echeverría Álvarez, Subsecretario de Gobernación encargado del despacho.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1699 and issue #1700,
10 Dec 2026**, with AI agents. Files kept as sent: `README.md`, `KEY.md`, `SOURCES.md`, `transcription.txt`,
`blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt`, `key.tsv`, `decryption.txt`, `reading.tsv`, `reading.md`,
`relabel_checks.md`, `verify_replay.py`, `verification/` (two pre-registered held-out tests, RFC 3161 tokens).

## What the contributor reports

- System: two-digit numbers 01-99 in four shifted alphabets (01-26 with A = 04, 27-52 with A = 33, 53-78 with A = 60,
  79-99 with A = 93); 84 values seen in eight cipher-and-clear pairs of item 42550 (1964 - Jan 1965) and the held-out
  Oaxaca pair, 2 (42 and 69 = J) from the shift alone.
- 2,108 groups, 287 cipher words; "282 of 287 pure W" counts the 57 words with a slip as read.
- Held-out tests (RFC 3161): H1 `char` on the Oaxaca pair (177 groups) 0.943, best control 0.331, validated; H2 `lex`
  on the bare telegram 0.620, best control 0.081, validated.

## Count at the review (read bar, README Conventions 16 and 19 Nov 2026)

From `reading.tsv` (status column): 225 words W (the key gives every letter), 5 S (a J from 42 or 69, given by the
shifted table; counted as read), 57 W_typo (the reading corrects or supplies a letter: the run of 07 for 08 on pp. 1-2,
one-digit slips such as 01 for 02 in *apoyo*, 98 for 93 in *Puebla*, dropped letters, three doubled-digit groups), and
3 line-break repetitions left out of the count. Corrected and supplied letters are holes; the one-digit rule does not
apply (it needs the surviving period key, and this table is rebuilt here, however regular). **230 of 287 = 80.1%**.
The reading marks every correction with [ ] (checked on the first page); the decryption is the unedited key output.

## Checked at the review

- `python tools/holdout/check.py dfs1964`: 2 results valid (RFC 3161 tokens). `verify_replay.py`: 2,108 groups, 0
  mismatches.
- The shifted-alphabet table is internally regular (every value in `key.tsv` follows the four offsets).
- Not checked: the scans of I-396 and of the sibling pairs (host refused), so neither the 07/08 slips nor the
  transcription were seen on the image here.

## Transcription doubts

- the six overstruck groups at the end of p. 3 l. 17 (read 97 73 41 37 17 23, *convenientes*) - read: as given;
  checked: decode, transcription (contributor's 6x crop); not seen here.
- p. 1 l. 15 "0.7" / "0,7" (stray mark inside 07) - read: 07; checked: transcription; not seen here.
- the 15 places of 07 for 08 on pp. 1-2 - read: 07 as written (reading supplies e); checked: decode, transcription;
  not seen here.

## Remaining gaps

- 57 words with a corrected or supplied letter - blocker: workable; seen as the writer's slips by the contributor, to
  be checked on the scans (each stays a hole by the read bar even when confirmed)
- Transcription and slips against the scans - blocker: workable; host refused by this session's network proxy
- Cipher snip for a page - blocker: workable; same host

## Escalation

- [x] siblings: eight cipher-and-clear pairs and one held-out pair of item 42550 used by the contributor
- [x] clear-pages: the clear halves of the sibling pairs are the plaintext the table comes from
- [ ] known-keys: no printed Gobernación table searched
- [ ] print: not searched
- [x] key-rebuild: every group of I-396 has a value
- [ ] retry: after the image check
