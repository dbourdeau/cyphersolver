# Catalogue 9604 · Lwów reception 1637, 23 December 1920, keyword ПАЛЬБА

Status: in progress. Read in part: 20 of 76 cipher words read as the figures stand (26%), measured on `reading.md`.

## The document

The Polish typed copy, CAW-WBH I.301.8.664, part 2, PDF pp. 60-61, headed `rak á 1rv, nr 3, 22, 129 gr, 1222, 1810,
Kwiki, palxba, nr 2, kwik`, sent on from Lwów as no. 1637 on 23 December at 09.17. The header gives 129 groups; the
copy has 121 positions. The nine groups above the header are another text and are left out.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards (first column down, last
column up, second down, next to last up ...). The rule is the Polish cipher bureau's typed sheet, CAW-WBH
I.301.8.631, part 1, PDF p. 80; the same rule gives the bureau's own Kursk table (01 к, 02 а, 03 д, 04 и, 05 о ...).
`python decode.py` writes `decryption.txt`, the unedited output of the key.

The header word palxba is ПАЛЬБА (x for ь) and is the keyword; additives 245013 and 310542 in turn, restarting
after each stop. Tarruck Wheeler tested the header word (issue #3615, 24 Dec 2026); it also ranks first of all
keywords in a lexicon search.

## Control

The review (24 Dec 2026) re-implemented the table rule and the additives from the issue and reproduced the
contributor's decryption exactly. It then tried every Russian word form of 4 to 12 letters found in the repository's
Russian texts (26,834 forms) as the keyword, with the same additives, scored with a 4-gram model built from the same
texts (none of these messages is in it): the claimed keyword ranks first; the bureau's other keywords (КУРСК, КУЗНЕЦ,
ЗВЕЗДА, ЖУРНАЛ) stay at the mean, and shuffled pairs score far lower. Numbers are in `profile.json`, solution steps.

## Reading

Operational report of the staff of the 60th Division to 18 hours on 22 December: the positions of the regiments of the
180th Brigade (538th ... Starokonstantinov ...; 540th ... Krasno...), no reports from the 179th Brigade for lack of
contact with the 535th Regiment, otherwise no change; signed Pomazkin. The copy is badly garbled.

- **Groups ending in 3333** (correction by Tarruck Wheeler, issue #3615, 24 Dec 2026, 20:28 UTC): each carries one letter, the first pair minus the first two figures of the additive whose turn it is; 3333 is filler. This gives час (583333), следующее (533333), полк (573333), бригада (363333) and изменений (453333). Not yet applied to `decryption` or to the count, which stay as first checked.

## Remaining gaps

- Garbled groups (most holes) - blocker: workable; a pencil reception of 1637 in 664/1 (as for 1651 on p. 120) not
  searched.
- Eight groups missing against the header count - blocker: illegible.

## Escalation

- [ ] siblings - pencil receptions not searched.
- [x] clear-pages - header read; no gloss.
- [x] known-keys - Kursk table fails.
- [ ] print - order of battle of the 60th Division not checked.
- [x] key-rebuild - header word tested; lexicon control.
- [ ] retry - not yet.

## Credit

Tarruck Wheeler (issue #3615, CC BY 4.0 for the transcription, reading and translation): keyword, transcription
and reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the
scans (not licensed with this folder).
