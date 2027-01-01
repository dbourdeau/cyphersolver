# Eight more telegrams of 1910 between Díaz and the governor of Guerrero

A check of the Guerrero table of PR #5680, which came from one sheet (folio 3887). UDLAP, Archivo Porfirio Díaz, Telegramas 1910. The UDLAP record prints the text of each telegram, and the sheets carry words written between the lines. These are pairs of cipher and clear, not new readings.

| folio | date | from, to | numbers |
|---|---|---|---|
| 2086 | 25 June | Díaz to Governor Damián Flores | 20 |
| 1880 | 17 June | Flores to Díaz | 12 |
| 1991 | 21 June | Flores to Rafael Chousal, the President's secretary | 14 |
| 2977 | 13 Aug | Flores to Díaz, sheet 1 only | 12 |
| 4052 + 4053 | 21 Oct | Flores to Díaz | 34 |
| 4068 | 22 Oct | Flores to Díaz | 28 |
| 4566 + 4567 | 19 Nov | Flores to Díaz | 65 |
| 4729 | 21 Nov | Flores to Díaz | 31 |

## The hashed test: criterion not met
The rule was written and hashed before the scans were opened ([PROTOCOL.md](PROTOCOL.md), and [ADDENDUM2.md](ADDENDUM2.md) for 1991, 2977 and 4068, both in French). One main measurement: the 24 numbers of #5680, unchanged, on folio 4566. Asked: S of at least 0.85, and at least 0.30 above the best of 200 shuffles of the order of the groups.

**4566: 14 of the 14 numbers found in the table agree with the UDLAP text (S = 1.00). The best shuffle reaches 0.714. The margin is 0.286, and 0.30 was asked. The criterion is not met.** With that control no result could have met it, because S cannot pass 1. The protocol foresaw this case. The 14 numbers are only 8 different ones, mostly short syllables that find a place in many texts. The rule stands as written.

## Exploratory results, decided beforehand as such
| folio | numbers | in the 24 of #5680 | agree | best shuffle | in the 1886 table with the steps of #5680 | agree | best shuffle |
|---|---|---|---|---|---|---|---|
| **4566** | 65 | **14** | **14** | **0.71** | 25 | 25 | 0.60 |
| 4729 | 31 | 9 | 9 | 0.89 | 14 | 14 | 0.64 |
| 4052 | 34 | 8 | 8 | 0.75 | 20 | 20 | 0.50 |
| 2086 | 20 | 4 | 4 | 1.00 | 13 | 13 | 0.62 |
| 1880 | 12 | 1 | 1 | 1.00 | 5 | 5 | 1.00 |
| 1991 | 14 | 1 | 1 | 1.00 | 7 | 7 | 0.86 |
| 2977 | 12 | 2 | 2 | 1.00 | 10 | 10 | 0.70 |
| 4068 | 28 | 5 | 5 | 1.00 | 6 | 6 | 1.00 |
| all | 216 | 44 | 44 | | 100 | 100 | |

The steps are those published in #5680, within their published bounds (1856-2068: 1706; 2151-2157: 1716; 7272-7891: 1835). On 4566, 4729, 4052 and 2086 they would pass the same threshold. This does not replace the main test. Output: [count.txt](count.txt), [control.txt](control.txt), [result.txt](result.txt).

## Seen afterwards (exploratory)
- **The words on the sheets agree too.** All 44 groups whose number is in the table of #5680 carry the same word. 15 of its 24 numbers are met again; 1868, 1952, 2002, 4083, 4501, 6148, 6360, 7449 and 7578 are not.
- **The numbers are stable.** 131 different numbers, 42 of them seen twice or more, always with the same word.
- **116 numbers are new to the Guerrero table** ([new_values.tsv](new_values.tsv)), kept apart; the table of #5680 is not changed. 94 have a word that is in the 1886 tables. 44 of these fall inside the published steps, and all 44 agree.
- **The constants chosen on all new numbers** are 1706 (48 numbers) and 1835 (32): 80 of 94, against 6 for the best of 200 shuffles. 1835 already holds from 3170, not only from 7272. Between the two there seem to be short steps: 1716 (2122 to 2194), 1816 (2356 to 2537), 1825 (2865, one number).
- **The marks of the 1886 code are used the same way:** 1cs after *sentir* and *juzgar* (*siento*, *juzgo*), 85cs after *introducir* and *aparecer* (past participle). *Quintales*, written in clear on 4566 after *arma*, *munición* and *tal*, and a sign copied as *9s* after *rural*, *punto* and *asunto*, stand where a plural is wanted. The notes of `diaz1886` already have *quintales* as a plural mark.

## Doubtful places
- 1880, *hoy*: 4849 or 4840. 1991, *mucho*: 3776 or 5776. The second copy has 4840 and 5776, which are also what constant 1835 gives. The numbers were not changed for that reason.
- 1991 is a very small scan (473 x 615). 7020 is the least sure number of the lot, and its word is hard to read (UDLAP: *respetable*).
- 4567, 7334: the sheet has *síntoma*, UDLAP has *informe*. The sheet word is kept.
- 2077 is *s* on 4729, where 2074 is *s* on two other sheets.

## Method and limits
- Two agents copied all sheets separately, without key, record or known numbers. They differ on three of the 216 numbers (4849, 3776, 7020). A third agent read eight of the ten sheets, in whole or in part, without seeing the copies. A doubt is kept (?) where at least two of the three have one.
- The words between the lines were visible to all three. The UDLAP text may itself come from those words, so the two are not independent witnesses.
- Sheets were joined in folio order and the UDLAP text was cut at the clear words of the sheet. *Quintales* on 4566 is not in the UDLAP text, so it was not used to cut. This was decided after reading the records and before the measurement; it makes the runs longer. The other cut was not tried.
- The scorer allows gaps of a fixed size around numbers without a value, so short syllables can agree by chance. The shuffles have the same freedom.
- The text of 1991 was given to us with the request and hashed with the addendum.
- The folios were not found in `targets/`, `research/`, `catalogue.json` or `leads.json`. DECODE, HCPortal, Cryptiana and printed work were not searched.
- No person has checked the readings. The scans are not included.

## Run again
From this folder (`K` is `../../KEY_FROZEN.tsv`, `L` is `../../second_pass_2026-12-25/values.tsv`):

    python3 -I -B measure.py measure values_1910_from_5680.tsv $K groups_measure.txt clear_runs.txt
    python3 -I -B pairs.py transcription.txt sheet_words.txt values_1910_from_5680.tsv $K $L .
    python3 -I -B steps_new.py new_values.tsv

`values_1910_from_5680.tsv` is the file of #5680, byte for byte (SHA-256 ae7ef41c...). The 1886 table is Craig Vander Galien's (`diaz1886`), with the later values of the project.

Prepared with Claude agents, for Brice Dudout.
