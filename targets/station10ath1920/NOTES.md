# Station 10 reports 108 and 109, four-figure traffic to ATH, 28 February 1920 (catalogue 10629)

Status: decoded, not read; key partial (labels of the day recovered, code book rebuilt in part). Of the 165 groups of the two reports, 102 (62%) are
read from words the bureau itself glossed on other sheets: 52 of 85 in report 108, 50 of 80 in report 109. This is the count in `profile.json`, the same one as
in `../sovcode-jun1920` and `../sovcode-aug1920`. 10 more groups (112, 68%) are book words settled from running text, and 23 more (82% together) are read after
repairing damaged digits; both kinds count as holes. 13 are valid groups whose word is not known, 17 are damaged beyond repair. Most sentences have holes, so this is not counted as a reading.

- Document: Central Military Archive, Warsaw-Rembertów (CAW-WBH), I.301.8.653 part 3, PDF pp. 54-55.
- Images: https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf (SHA-256
  a17bd547eab5dddae05aac83a47bad403acb7459282e5e8332fd6a8a73152062). Not committed.

## System

A one-part (alphabetical) Russian code book of 1,000 entries: letters, syllables, words, digits, punctuation. A group has four digits:

- digit 1 = block (10), digits 2-3 = page (10), digit 4 = column (10); index = 100 x block + 10 x page + column;
- only ten middle pairs exist, and in them each tens digit and each units digit occurs once, so one wrong digit there shows at once;
- the book stays the same through 1920; only the three sets of labels change;
- the digits 1, 2 ... 9, 0 stand on a diagonal: digit n in block n-1, page 10-n, column n-1.

The bureau knew this check: on the sheet of January 1921 it underlined groups that fall outside the ten pairs.

## Key and method

1. **The book** (`book.tsv`) comes from outside this target: the interlinear glosses the Polish cipher bureau wrote on other sheets
   (654/1, 654/2, 654/4; January 1920 to January 1921). They fall into one alphabetical list once the labels of each period are set.
   48 entries are corrected or added from running text on glossed sheets and other messages. None rests on the target alone; 773 "сп" was
   noticed there and settled by catalogue 6992. Conjectures are marked as such and are not used in the solver.
   A first version had two page labels of September 1920 swapped (55 and 81), which put about 20 glosses in the wrong place. With the swap
   undone, 11 of the 13 September glosses that can be compared with another period agree (before: 0 of 6).
2. **The labels in force on this target** (`key.txt`, feb23-1920) come from the ciphertext alone: `search/ann.cpp` tries label orders and
   scores the text through the book. No plaintext, crib or gloss for this date was used.

So: ciphertext-only break of the daily labels, on a code book taken from adjacent glossed traffic.

## Checks

| Text | Best score | Next different key | Key found |
|---|---|---|---|
| target (107, 108, 109) | 148.1 | 64.6 (earlier run, see below) | - |
| text enciphered here, random labels, 21% damaged groups | 127.3 | 36.4 | exact |
| F43 (4 Feb 1920), left out of the training | 117.6 | 60.4 (earlier run) | exact |
| F47 (Feb 1920), left out of the training | 145.8 | 71.5 (earlier run) | exact |
| six shuffled targets | -9.0 to -22.4 | | none |

- The six best restarts on the target all give the same key, so the last run shows no second key. An earlier run, with a smaller book,
  gave 134.5 with 64.6 as the next different key.
- With a smaller book (before the glosses of September 1920 and January 1921 were added) the target gave the same key (124.1, next 62.5),
  F43 passed and **F47 failed** (best 66.0, true key 45.7). It passes with the present book.
- The ten middle pairs of the target obey the page rule, which the solver does not assume.
- The decode has the armies in order (8, 9, 1-0, 1-1 "и конной"), the same address in both reports, and a date.
- Outside check: the 8th, 9th, 10th and 11th Armies and the 1st Cavalry Army were the armies of the Caucasian
  Front in February 1920 (https://en.wikipedia.org/wiki/Caucasian_Front_(RSFSR), https://en.wikipedia.org/wiki/North_Caucasus_Operation_(1920)). I found
  no source that puts a staff at Millerovo on 17 February; that reading of "Миллер[?]ов" is open.

## What the catalogue entry should change

- 108 and 109 are **not one message sent twice**. Without the line 108 received twice they have 85 and 80 groups, which are the counts in their
  own headers. Address, date and close agree; the middles differ.
- Catalogue 10628 (lower grid of report 107) is in the same key; 21 of the 37 groups of report 107 (57%) read by the strict count, 25 (68%) with the words settled from running text.
- ATH is not shown to be Athens. ATH no. 57 of 13 February (654/1 p. 40) opens "начрад Астрахан...", which points to Astrakhan.

## Remaining gaps

- Book entries not known, with their alphabetical neighbours in `decryption.txt`: 123, 140, 241, 514, 549 (begins with о), 597, 659, 738, 750, 770, 903, 999 - blocker: open-codes; more glossed sheets of any date in 1920 would fill them, since the book does not change.
- 17 damaged groups, `[1234]` in `decryption.txt` - blocker: illegible; digits lost in weak reception, and the parallel report does not help there.
- "инсп[ра]дио" - blocker: illegible; after "представител-" the reports have 8329 9322 .097 and 7329 3322 0977. 8329 = ин and 3322 = 773 are taken, because catalogue 6992 has "ин - 773 - рад" and 773 lies between "сообщите" and "срочн". "ра" itself is not in the groups.
- The signature "Магнушевск-" - blocker: no-key-material; read in both reports, but no source found for the person.

## Escalation

- [x] siblings: volumes 654/1, 654/2 and 654/4 searched for glossed sheets; report 107 (with catalogue 10628) is in the same key.
- [x] clear-pages: in part, done only for the pages transcribed here. The volumes were not searched page by page for a clear copy of these messages.
- [x] known-keys: the labels of January, June, September 1920 and January 1921 do not fit: their ten middle pairs are others.
- [x] print: in part. The project checked DECODE, Cryptiana and the Lasry list on 13 December 2026; two web searches on the groups on 28 December. The
  Two more web searches on 31 December 2026 (Polish) found the general studies (Nowik; Ostanek; HistoCrypt 2020, Documents of the Polish-Soviet War) and nothing on this system. The books themselves were not opened.
- [x] key-rebuild: book extended from the glosses of September 1920 and January 1921 and from other messages; solver and controls run again.
- [x] retry: all groups decoded again with the corrected book; one-digit repairs made where the page table or the parallel report allows them.

Not tried: a search of other volumes of the series for more glossed sheets of 1920.

## Transcription doubts

`repairs.tsv` lists every group read as something else than received, with the reason. In report 108 the repeated line has 0975 in the first
copy and 6975 in the second; 0975 is used. The first group of that line is `644.` in one copy and `7664` in the other; not read.

## Files

`profile.json`, `transcription.txt`, `repairs.tsv`, `key.txt`, `book.tsv`, `decode.py` (writes `decryption.txt`), `reading.md`, `translation.md`, `search/`
(solver, controls, the training messages), `WORKLOG.md`. Other messages of 1920 read with the same book: `targets/sovcode-jun1920/`
(May to July) and `targets/sovcode-aug1920/`.

## Prior work

No reading found: project issues, pull requests and code search, two web searches on the groups. DECODE, Cryptiana and the Lasry list were
checked by the project on 13 December 2026, not again here. The standard Chinese telegraph code was tried on the quoted groups: no sense.

Work done by an AI agent (Claude Code, Claude Opus 5.6) on behalf of chikchikchak.
