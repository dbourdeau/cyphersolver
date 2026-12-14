# Two Soviet radio-service messages, Zvezda II no. 49 (21 Nov 1920) and Zurnal no. 2 (2 Dec 1920)

Status: in progress.

Two short Soviet radio-service messages in the Polish intercept file CAW I.301.8.655 part 4, both in pair-and-additive
cipher: each Russian letter is a two-digit pair 01-29 from a table, and a six-digit additive (245013 and 310542,
alternating) is added to each three-pair group. They list radiogram numbers and the operators' names, not operations.
Maksym Sniezhko (@ragEWHeG) transcribed both, matched the tables and the additive from the Polish book of solved keys,
and read them (issues #2188, #2189, 13 Dec 2026). Both decodes reproduce. A 1920 Polish decipherment of each is in the
same PDF (p. 87 for Zvezda, p. 52 for Zurnal), so the outcome method is "read from existing decipherment", with his
independent matching of the key recorded. No page: the reception slips are still workable and the word share is not
yet measured against the bar.

**One folder, two keys.** The two tables differ (key words ZVEZDA and ZHURNAL); only the additive is shared. The
maintainers asked for these two messages to be one small target; if "one key, one entry" is applied strictly they
split into `zvezda1920no49` and `zurnal1920no2`.

## The documents

| | Zvezda II, no. 49 | Zurnal, no. 2 |
|---|---|---|
| Heading | `9vr a 1ap = 77 nr 49 94 38gr 2111 2030 = zwezda wtoroj` (p. 85) | `9cf a 0cf = nr 2,14. 57 gr 0212, 0953 = nr wtoroj vurnal` (p. 51) |
| Date | 21 Nov 1920, 20:30 | 2 Dec 1920, 09:53 |
| Copies | p. 74 typed ("odpis depeszy ... z 14 dp 679 21/11", relayed by Dow. 4 Armii Oddz. II, 22 Nov); p. 85 handwritten (Pluton Radiotelegraficzny nr 7, received 21.11 20:30). Further copies pp. 69, 73, 86, 89-91 not used. | p. 51 handwritten (Pluton Radiotelegraficzny nr 8, "Nr 43 2/12 13.35", signed kpr. Z. Abram); p. 52 typed tape with pencil Cyrillic under the groups; p. 54 typed tape forwarded by the Third Army (228, 3/12, "grup 54", red "245013"); p. 55 not used |
| Groups | 36 (p. 85 has 36, p. 74 has 37 with 563366 typed twice; the heading says 37 / 38) | 54 on p. 51; 53 on p. 54 |
| Table | `key_zvezda.tsv` | `key_zurnal.tsv` |
| Content (contributor's reading) | numbers 408, 484, 370, 470, 461, signed Ignatovich, 21 November | "Radio of the 3rd Army", communication of 1 December: nos. 370, 449, 408; no. 197; chief of radio 6 Mikhaylovsky; enciphered at ten o'clock, Nikitin |

The same radiogram numbers (370 and 408) occur in both messages; the contributor takes them to be radiogram numbers of
one radio net. Not checked.

## The key

- Tables: built by the contributor from the key words ЗВЕЗДА (N = 5) and ЖУРНАЛ (N = 6) by the route recorded in the
  Polish book of solved keys (CAW I.301.8.631 part 1, p. 80). He reports that the book's "Zwiezda wtoraja" sheets (pp.
  25 and 27) agree with his table in 17 of 21 filled cells (differences at 13, 15, 16, 25, cells that are hard to read on
  the sheets) and that the "Zurnal" sheet (p. 38) agrees in all 29. Not checked: the volume was not opened.
- Additive: 245013 / 310542, which the contributor takes from the book (p. 27) and which is written in red on p. 54 of the
  file ("245013"). The 13 Dec audit (`research/audit_2026-12-13_wbh655_relays/README.md`) gives the first three Zvezda
  subtractions (527440 - 245013 = 282427, 480966 - 310542 = 170424, 397724 - 245013 = 152711).
- Zurnal runs with the additive's two halves swapped after group 15 (`decode.py`): groups 1-15 take 245013 on the odd
  groups and 310542 on the even ones; from group 16 the two halves are interchanged (odd groups 310542, even groups 245013). The contributor attributes this to the encipherer; the same swap is
  needed on p. 54 (which lacks one group, 286625, but whose key count runs over it).
- Method: read from existing decipherment (`outcome.method`); the key was matched by the contributor from the book, and
  whether he looked at pp. 52 and 87 is not stated (asked in the issue comment).

## Checks made at intake (13 Dec 2026, AI agent for the maintainers)

- Scans viewed: pp. 51, 52, 54, 74, 85, 87 of `I_301_8_655_4.pdf` (SHA-256
  `5d755440bbf48d50fdcf5709bc779b71b51562975faa112f054ce579e6141661`).
- `python targets/radioservice1920/decode.py`:
  - Zvezda, contributor's merged groups (36): 107 of 108 pairs in the table; the one outside is the last pair, [91].
  - Zvezda, p. 74 typed (36 groups, the duplicate left out): 104 of 108; p. 85 as read at intake: 103 of 108.
  - Zurnal, p. 51 (54 groups): 162 of 162 pairs in the table with the swap after group 15; without the swap 74 of 162.
    All 54 group decodes equal the contributor's list.
  - Zurnal, p. 54 (53 groups, by row number): 155 of 159; the five differences from p. 51 (293270, 003353, 382365,
    395447, 539929) are reception slips on the tape; p. 51 is right at each of them.
- p. 51 transcription checked against the scan for all 54 groups (readable, clear hand); it equals the contributor's
  list. p. 54 checked for the five differences and the missing group. The heading number of p. 51 reads "Nr 43", not 93
  (p. 52's tape says "dp 43").
- p. 74 (typed) read from the scan for all 37 groups; p. 85 (handwritten, sevens crossed) read at 100 dpi, with 5 and 3 and
  1 and 7 uncertain. The contributor's merged column is his choice, by fit to the table, of one copy's value at each of 20
  groups (p. 74 differs from his text at 17, p. 85 as read at intake at 6); the intake check did not confirm that choice group by group.

## Prior solutions in the same file

- **Zurnal, p. 52.** The typed tape of the same message, with the Russian plaintext written in pencil under the groups
  ("скарад ... нр один девять семь дробь ... начрадио шесть михайловский зашифровал десять час никитин"), the whole
  struck through with a red cross, and small figures under each group that look like the key subtractions. The
  pencil follows the same letter groups as our decode as far as it can be read at this scale; it was not compared
  letter by letter. Listed in the 13 Dec audit ("pencil Cyrillic underneath").
- **Zvezda, p. 87.** A sheet of squared paper, turned clockwise, with the message deciphered group by group: the three
  pair values of each group after subtraction and the Cyrillic letter under each (28 24 27 = ч е т, 17 04 24 = ы р е,
  15 27 11 = с т а, 12 21 15 = в о с, 24 14 06 = е м ь ...), in black pencil with red corrections, running to
  "ноября". The first five groups equal our subtractions. The audit lists p. 87 for its first three triples only.
- Whether the contributor used them is not stated; his key route (book of keys) does not need them. Contamination: yes.

## Transcription doubts

- Zvezda p. 85, groups 7, 11, 13, 15, 21, 28 - read: 576717, 576717, 577717, 585639, 267634, 573352; checked: image, decode; the hand writes 3 and 5, 1 and 7 alike, five pairs fall outside the table; left as read, not re-read at full resolution.
- Zvezda group 18 (merged 592969) - read: 592969; checked: image, decode; p. 74 types 522969, p. 85 looks like 592969 on the scan (the contributor reports 397969 for p. 85); not resolved.
- Zvezda p. 74 group 2 - read: 480966 for the typed letters dgjiff (the typewriter was left in letter case); checked: image, decode.
- Zvezda p. 74 groups 6-7 - read: 563366 twice; checked: image; the second is a duplicate (p. 85 has it once) and is left out, which keeps the key count in step.
- Zurnal p. 54, groups 6, 10, 29, 33, 37 - read: 293270, 003353, 382365, 395447, 539929; checked: image, decode; reception slips, p. 51 is used.
- Zurnal p. 54 - read: group 286625 absent; checked: image; the p. 51 and p. 52 copies have it.

## Remaining gaps

- the 20 Zvezda groups where p. 74, p. 85 and the merged text are not all equal (including group 18) - blocker: workable; compare the further copies pp. 69, 73, 86, 89-91 and re-read p. 85 at full resolution.
- the Zvezda `Ж` after "четыреста восемь" and the last group's pair [91] (the closing "Ч...") - blocker: too-short; one letter and a cut-off word with no context.
- Zurnal, the opening "СКА" and the closing "РС" - blocker: too-short; abbreviations with no context in the message; the pencil on p. 52 gives the same letters.
- Zurnal, p. 55 and the letter-by-letter comparison with the pencil of p. 52 - blocker: workable; not done.
- tables and additive against the book of solved keys - blocker: workable; CAW I.301.8.631 part 1 pp. 25, 27, 38 and 80 not opened here.
- strict word count of both readings - blocker: workable; by the contributor's marks the Zurnal reading has 7 marked words of 32 and further unmarked restorations (восем, сем, дроб), the Zvezda reading about 21 words with `семь` restored and two stretches open; neither is recounted.

## Escalation

- [x] siblings - copies on pp. 69, 73, 86, 89-91 (Zvezda) and pp. 52, 55 (Zurnal) located; the p. 52 tape compared in outline, the others not opened
- [x] clear-pages - p. 87 worksheet and p. 52 pencil are the contemporary decipherments; both read
- [x] known-keys - the two tables and the additive of the book, as reported by the contributor; the control without the swap fails (74 of 162)
- [ ] print - not searched
- [n/a] key-rebuild - tables are built from key words by the book's route, not fitted
- [ ] retry - the copies' differences and the word counts are open

## Sources

- Issues #2188 and #2189, https://github.com/dbourdeau/cyphersolver/issues/2188 and /2189 (transcriptions, tables, additive, readings).
- Scans: https://web.archive.org/web/20200703143502id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_4.pdf#page=51 (also 52, 54, 74, 85, 87).
- Not opened: CAW I.301.8.631 part 1, the Polish book of solved keys (pp. 25, 27, 35, 38, 80).
