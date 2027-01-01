# Hieronymus van Beverningk to Johan de Witt, London, 30 June 1653 (not in the catalogue): two number passages left bare in the Thurloe State Papers

Status: read in part. 16 of 19 cipher words come whole from the attested key (84%). The three others have one wrong number each in the print and are marked.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by warrofua (issue #3730; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

An intercepted letter of the Dutch envoy in London to De Witt, printed by Birch in English translation. Birch solved the first number passage ("new representatives", the parliament of 1653) and left the second, 67 numbers, bare.

## The key

Numbers for letters in alphabetical order, two to eight numbers for one letter. warrofua quotes the table from Fruin (1906, p. 72). Two things support it here: Birch's gloss covers 19 signs of it, and it is the same table as De Witt's with Coenraad van Beuningen in targets/beuningen1653, built from interlinear glosses: of the numbers up to 66 in that key, 51 have the same value and 0 differ.

| document | words whole / all | share | state |
|---|---|---|---|
| bev30jun1653: Beverningk to De Witt, London, 30 June 1653 (Thurloe I pp. 308-309) | 16/19 | 84.2% | read in part |

## One key, two folders

Because the table is the same, this letter could also be a document of targets/beuningen1653. It has its own folder because the writer, the place and the source of the key are others. If Fruin's page is confirmed, it also supports the values marked "proposed" there (4 and 5 = a, 20 and 21 = f, 32 = k, 46 = q, 55, 57 and 58 = u).

## Checks

- All 86 numbers compared with the page images of pp. 308 and 309: no difference from issue #3730, which leaves out 15, 59, 60 and 16 of the first passage.
- control.py: 11 of 11 spelled words of three letters or more with the real key; 2,000 shuffled keys give none.

## Transcription doubts

- bev30jun1653.g05 `38. 18.` - read: n[u]; checked: image, decode, transcription; key gives ne; 18 (e) for 58 (u), one digit. Counted as a hole.
- bev30jun1653.g08 `51. 53. 47. 17. 52.` - read: st[a]et; checked: image, decode, transcription; key gives stqet; 47 (q) for 7 or 4 (a), one digit. Counted as a hole.
- bev30jun1653.g16 `11. 29. 49. 53. 17. 37.` - read: c[o]rten; checked: image, decode, transcription; key gives cirten; 29 (i) for 39 (o), one digit. Counted as a hole.

## Remaining gaps

- bev30jun1653.g05 `38. 18.` (n[u]) - blocker: needs-physical-access: 18 (e) for 58 (u), one digit
- bev30jun1653.g08 `51. 53. 47. 17. 52.` (st[a]et) - blocker: needs-physical-access: 47 (q) for 7 or 4 (a), one digit
- bev30jun1653.g16 `11. 29. 49. 53. 17. 37.` (c[o]rten) - blocker: needs-physical-access: 29 (i) for 39 (o), one digit

## Escalation

- [x] siblings: targets/beuningen1653 has the same table.
- [x] clear-pages: Birch's translation fits before and after the passage.
- [x] known-keys: Fruin's table, as quoted.
- [x] print: Birch; Brieven aan Johan de Witt as reported.
- [x] key-rebuild: not needed.
- [x] retry: each of the three wrong numbers is one digit from the right one.
- [ ] physical: the manuscript (presumably Bodleian, MS Rawl. A 4) would show whether the print or the copyist slipped.

## Who

warrofua, with Anthropic Claude: the long passage (issue #3730). R. Fruin (1906) printed the key, as reported there; he is not in contributors.json. The project's hunt of 23 December 2026 had rebuilt most of the key from Birch's gloss. Reviewed for the maintainers by an AI agent.
