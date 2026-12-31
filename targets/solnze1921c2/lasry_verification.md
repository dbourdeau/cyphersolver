# Verification of George Lasry's readings (30 December 2026)

What was checked: his ww1ciphers readings of S09 (m9503) and S14 (m9560), copied in
[ww1ciphers_lasry.md](ww1ciphers_lasry.md). With what: our `texts/<doc>/tape.txt` decoded with `key.json` (C2 table)
by `replay.py`, and this folder's counting rule. A word counts as strict only if the key output is the word exactly,
it has three letters or more, and every cell has two or more training occurrences. His group lists are the same as
ours, apart from the trailer and slot 52 of S14, where he reads 6481 and we read 648?. Rows are in
[lasry_verification.tsv](lasry_verification.tsv).

| Message | Ours before (strict/words) | His claim | Verified after |
|---|---:|---|---:|
| S09 | 4/11, decoded, not read | 69 groups | 6/12, read in part (2 key-verified: тов, Янеля; завинформ key-verified but rare, not counted) |
| S14 | 5/14, decoded, not read | 81 groups | 5/14 (0 verified; 1 rejected, 4 plausible) |

S09: *кбкзавинформ* is divided as *кбк* + *завинформ* after his reading, which adds one word to the count. The
merged reading, "[…] Прошу срочно [?выслать] тов. Янеля для работы [?как] {завинформ}. № [?двенадцать] […]", reads
as one request. Its three restorations each change one letter. The verification agent (a model, not a person) graded
it B, and S09 is now read in part. Yanel is not identified.

fraction_read: 84/194 (0.43299) before, 90/206 (0.436893) after. The class stays read in part. S14 and 044-0821 stay
decoded, not read.
