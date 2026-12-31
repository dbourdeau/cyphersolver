# Verification of George Lasry's readings (30 December 2026)

What was checked: his ww1ciphers readings of 9048 (m/2682), 9175 (m/15596), S06 (m9473) and V02 (m9512), copied in
[ww1ciphers_lasry.md](ww1ciphers_lasry.md). With what: our `texts/<doc>/tape.txt` decoded with `key.json` by
`replay.py` (last two digits of each group into the C1 table), and this folder's counting rule. A word counts as
strict only if the key output is the word exactly, it has three letters or more, and every cell has two or more
training occurrences. A unit counts as key-verified when our groups, decoded with our key, give his letters.
His group lists were compared with ours group by group (difflib). Rows are in
[lasry_verification.tsv](lasry_verification.tsv).

Where his transcription differs from ours, ours is used. 9048: his groups differ at slots 2, 6, 14, 69, 71, 127,
134, 202 and 225, and he has one extra group (4516) after slot 164. 9175: his groups come from the earlier copy,
pp. 121-123. That copy lacks the 28-group cover-name clause and has the eight groups of выехал к в that our primary
copy, pp. 125-127, omits, along with about forty other group differences. S06, V02: same groups as ours, apart from
groups that are illegible on both copies.

Words he reads the same way as we do but that our rule leaves uncounted (rare cells: едет, под, застанете, прибытии,
прошу, четыре, агентом, Никита, после, Викторе ...) are not new units and are not listed.

| Message | Ours before (strict/words) | His claim | Verified after |
|---|---:|---|---:|
| 9048 | 22/49 | 231 of 268 groups | 22/49 (0 verified; 8 plausible emendations, 2 rejected) |
| 9175 | 20/45 | 203 of 233 groups | 20/45 (0 verified; 5 plausible, 5 rejected) |
| S06 | 3/8 | 58 groups | 4/9 (1 key-verified: Мартина; дему + миквадации divided after his reading) |
| V02 | 2/19 | 135 groups | 2/19 (0 verified; 9 plausible emendations) |

Most of his fuller reading comes from emendations of single letters, restorations marked in brackets, and, in 9175,
his own transcription of the other copy. Under this folder's rule none of these counts. S06 stays decoded, not read:
its subject (ликвидации from миквадации, делу from дему, a supplied по) rests on emendation. S06 is left out of
fraction_read, so fraction_read stays 205/492 = 0.416667. The class stays read in part.
