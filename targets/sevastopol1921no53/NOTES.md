# Sevastopol radiogram no. 53, 21 February 1921 (catalogue 7004)

Status: read in part (15 Dec 2026), from an external key newly matched: the table "Niemiedlenno" of the Polish book of solved keys, submitted by ragEWHeG (issue #2457). Not on the site yet: write-up owed. The reading is the contributor's; the scan and the key sheet were not opened here.

## The document

CAW-WBH, NDWP Division II, I.301.8.658 part 2, PDF p. 100: Polish intercept of a radiogram of the Black Sea Fleet cipher office, heading in clear `rar de as nr 53 79 gr 1500 ... sewastopolx kowyoeki nemedlenno kowyoeki`. The first 15 six-digit groups carry a red Polish interlinear; the 33 groups that follow carry none. Five-digit groups further down the page are in another system (about 30% of their pairs fall in the table, chance level) and are not counted.

## The key

The word in the clear heading, "Nemedlenno" between quotation marks, names the key. The table is on CAW I.301.8.631 part 2, sheet 200 (PDF p. 100); a copy one code lower in columns 1, 2, 4 and 5 is on part 3, sheet 202 (PDF p. 2). 29 letters in six columns; column 1 is in `key.tsv`, columns 2 to 6 are column 1 minus 13, 14, 3, 13 and 11 (mod 100). Pair n of the text, three to a group, uses column ((n-1) mod 6)+1.

## What was checked here (15 Dec 2026, by the integration agent for the maintainers)

- `replay.py` applies the table from `key.tsv` to the 48 groups of the issue: 132 of the 144 pairs fall in the 29 codes (the issue says 134). It reproduces the issue's group-by-group table (`decryption.txt`). Russian is plain in the output.
- The issue's "blind check" (a column constant fitted on the ciphertext alone) was fitted again by the review and differs by about 10 in three columns where two table positions tie, so it is not counted as reproduced. The sheet constants give the reading.
- Not checked: the 48 groups against the scan (WBH PDF p. 100), the table against sheet 200 or 202 (WBH PDFs), and the contributor's choice, pair by pair, between the two copies of the table where they differ by one code.

## Reading

`reading_ru.md`, `translation_en.md`. The notice states which keys are in force: "Avangard" with the indicator "Nemedlenno", "Barrikada" with "Prestuplenie", and that the cipher "Rekord" sent is [...]. The first two lines agree with the Polish red interlinear on the plate (opening 15 groups), so the beginning is partly a confirmation of that gloss; nothing earlier read the continuation (catalogue 7004 said it was untranslated).

Word count of the reading file: 25 words, 7 holes or supplied letters (18 of 25, 72%): the gap after "пять", the "[м?]", the damaged "чка", the three supplied letters (Не[м]едленно, Пре[с]тупление, По[с]ланный) and the cut-off end.

## Transcription doubts

- The 12 pairs outside the table. read: not valued in the output. checked: output only (replay.py). Ten are one code off the sheet-200 table and match the sheet-202 copy or are slips; the contributor settled them by the word they stand in. Not checked against the scan.

## Remaining gaps

- the 12 pairs outside the sheet-200 table, and the pairs where the two copies differ by one code (the words with a supplied letter) - blocker: workable; open WBH PDF p. 100 (the groups) and 631 part 3 sheet 202 (PDF p. 2), compare pair by pair
- the end of the sentence after "зап[...]" and the gap after "пять" - blocker: workable; depends on the pair check above
- the five-digit groups lower on the page - blocker: no-key-material; a different system, not in this table

## Escalation

- [x] siblings: the two other ragEWHeG readings of the same file (CAW I.301.8.655 part 4: bandit1920, radioservice1920) use the same book of keys; the neighbouring radiograms of 658 part 2 were not opened
- [x] clear-pages: none known; the red Polish interlinear over the opening 15 groups is the only contemporary reading
- [x] known-keys: the Niemiedlenno table is the key; its name is in the heading
- [x] print: Grajek (HistoCrypt) and the UNESCO list are linked from catalogue 7004; no reading of the continuation found
- [ ] key-rebuild: not done; the table is complete for the 29 codes
- [ ] retry: not done; waits on the pair check against sheet 202

## Credit

Maksym Sniezhko (@ragEWHeG, issue #2457): the 48-group transcription, the table, the reading, with Grok (xAI) for finding the key and Claude for the reading. Replay and recount by the integration agent for the maintainers (an AI agent; no person has checked a sign against the scan).
