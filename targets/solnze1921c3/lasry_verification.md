# Verification of George Lasry's readings (30 December 2026)

What was checked: his ww1ciphers reading of S13 (m9558), copied in [ww1ciphers_lasry.md](ww1ciphers_lasry.md). With
what: our `texts/S13/tape.txt` decoded with `key.json` (C3 table) by `replay.py`, and this folder's counting rule.
A word counts as strict only if the key output is the word exactly, it has three letters or more, and every cell has
two or more training occurrences. His group list is the same as ours except at slots that are illegible on our copy
(?533, 647?, 0?01, 867?), where he gives 7533, 647., 0991 and 8675, and the lost first group. Rows are in
[lasry_verification.tsv](lasry_verification.tsv).

| Message | Ours before (strict/words) | His claim | Verified after |
|---|---:|---|---:|
| S13 | 6/17, decoded, not read | 106 groups | 9/17, read in part (3 key-verified: Панафье, воен, Ниссель; франц key-verified but rare, not counted; интервенцию rejected) |

The merged reading, "[?Англиеи]. [?Франц]. посол [?Варшаве] Панафье и воен. миссия генерал Ниссель [?поддерживают]
[?интервенцию] [?Верх]. Силезию. № два два", reads as one sentence: the French envoy in Warsaw and the French
military mission support intervention in Upper Silesia. The verification agent (a model, not a person) graded it B,
and S13 is now read in part.

fraction_read: 102/237 (0.43038, S13 not counted) before, 111/254 (0.437008, all six texts counted) after. The
class stays read in part.
