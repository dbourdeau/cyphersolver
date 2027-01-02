# Catalogue 9604 · Lwów reception 1637, 23 December 1920, keyword ПАЛЬБА

Status: in progress. Read in part: 26 of 67 cipher words read as the figures stand (38.8%), measured on `reading.md` (28 Dec 2026, after the rules for groups ending in 3333 and 33; issue #3615). One of the 26 (Помазкин) rests on a choice of sense, see Reading.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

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
`python decode.py` writes `decryption.txt`, the unedited output of the key. Groups named in `rules.tsv` are read by another rule (one letter for a group ending in 3333, two letters and a filler for a group ending in 33, or the last pair taken off by itself); the filler shows as |.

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

- **Groups ending in 3333** (correction by Tarruck Wheeler, issue #3615, 24 Dec 2026, 20:28 UTC): each carries one letter, the first pair minus the first two figures of the additive whose turn it is; 3333 is filler. This gives час (583333), следующее (533333), полк (573333) and бригада (363333, under 245013 as the turn asks; the transcription gives 310542). 4533333 has seven figures and stays unread.
- **Groups ending in 33, and the last pair alone** (Tarruck Wheeler, issue #3615, 28 Dec 2026, 12:08 and 15:04 UTC). Under 310542 a final 33 cannot be a letter, so the eight such groups are two letters and a filler: 552833 and 552833 ль (ноль twice), 571733 ка (полка), 562233 ды (бригады), 550933 ло (поступало), and 382733, 356833 and 571733 at the ends of the three place names. Under 245013 the 33 can be т: seven such groups stay three letters (пят three times, чет, тст, сшт, пгт), 387033 is left open, and 385933 is read as ин and a filler (Помазкин) by the sense: catalogue 9603 (poezd1920) ends the same name with 275933, where pair 20 is у, and only the filler reading gives the same name in both. Where only the last pair is garbled, the first four figures and the last pair are taken off separately: 431617 gives аб· (штаб[р]игом). Brice Dudout's test of a general rule (issue #4634) was negative, so `rules.tsv` names each group.
- Applied 28 Dec 2026 (review of the follow-up on #3615): `rules.tsv`, `decode.py`, `decryption.txt`, `reading.md` and the count. Words that now come out whole: ноль, полка, бригада (twice), бригады, поступало, Помазкин; сг after декабр[я] is read as in 9603. The contributor's further proposals (one-figure changes for the garbled words, Кузьмин, Красноселка) are not counted.
- The figures (Tarruck Wheeler, 28 Dec 2026, not checked by the review): all 121 typed groups compared with the scan (664/2, PDF pp. 60-61) agree with `transcription.tsv`; in 52166? a trace of a sixth figure is too faint to read. A pencil reception of 1637 is not on 664/1 PDF pp. 88-126.

## Remaining gaps

- Garbled groups (most holes) - blocker: workable; a pencil reception of 1637 in 664/1 (as for 1651 on p. 120) searched
  on PDF pp. 88-126 only; the order of battle of the 60th Division not found in print.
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

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [RAK to 1 RV, Warsaw, CAW-WBH I.301.8.664, part 2, 22 December 1920](https://www.ww1ciphers.com/m/4293). 51% of the words of his text stand without brackets. Our own key on our own transcription gives 32% letter for letter. State kept.
