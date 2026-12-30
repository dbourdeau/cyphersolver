# Verification of George Lasry's readings (30 December 2026)

What was checked: his ww1ciphers reading of no. 184 (m9460, NARA M316-042-0611), as given in George Lasry's list of
30 December 2026 (`research/ww1ciphers_lasry_2026-12-30/assigned.json`). With what: [replay.py](replay.py) on our
[transcription.txt](transcription.txt) with the Russian table (`targets/swet1921/key.tsv`) and order 059. His 42
groups are the same as ours. Our key output, `для"томаса"от"кобецкого"прошувыдатьчетыретысячимарокфрау"реихенбахсе"берлинлихтерфеиядевесткарлштрассеодин"нрстопятьдесятодрн`,
is the same as his literal text letter for letter.

The three words we leave as holes (*Рейхенбах*, *Лихтерфельде*, *один*) he also restores in brackets, so none of his
units adds to our count. Rows are in [lasry_verification.tsv](lasry_verification.tsv).

| Message | Ours before | His claim | Verified after |
|---|---:|---|---:|
| no. 184 (12683) | 17/20 words | 42/42 groups | 17/20 (0 verified, 3 plausible) |

fraction_read is unchanged (0.85), and the class stays read in part.
