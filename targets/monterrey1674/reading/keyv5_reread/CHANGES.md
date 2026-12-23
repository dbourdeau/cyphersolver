# The six letters with no clear, re-read with key v5 (Spanish letters only), 20 Dec 2026

Reader: the lead agent of the second 20 Dec follow-up (Claude Opus 5.5), which built key v5 and wrote protocol H6.
Method fixed in `verification/PROTOCOL_v6.md` before key v5 existed: key v5 (`verification/key_v5.tsv`; passed H6,
char 0.8622 against a best control of 0.2296) applied unchanged to the same blind transcriptions as `decryption/`
(`scripts/decode.py`; decodes in this folder, `*_keyv5_decode.txt`); the two decodes aligned group by group
(`reading/keyv4_reread/diffdec.py`); every word whose groups decode differently looked up in the key v3 reading and its
status re-judged by the conventions of those readings (spelling kept as decoded where it is a spelling of the time, as
`imstante`, `imdispensable` in `09xx_f247_reading.md`). No image opened; no period decipherment used.

Key v5 differs from key v3 in 6 values (81 ba to ua, 4 quatro to i, 28 im to in, 2 a to null, ~72 pe to ne,
~184 simosenory to imosenory) and adds 12 codes (112 aunque, ~93 ostende, 198 infante, 111 audenarda, ~27 gi, ~i mo,
~70 goue, `)` para; nulls 890, ~130, ~381, `(`). Each of the six changed values rests on a near-tie in the alignments
(for example 81: ua 6 against ba 5; 4: i 4 against quatro 3).

| Letter | Place | Key v3 | Key v5 | Status change |
|---|---|---|---|---|
| 0509 | 160R l3 "se ba" | ba | ua | none (both spell *va*) |
| 0509 | 160R l4 «piedra» | pe | ne | none (emended either way) |
| 0509 | 160R l14 «gouernadores» | ~70 not in key | goue | none (still supplied: "goue" + "es") |
| 0509 | 160R l16 «pidiere» | pe/pi | ne/pi | none (disputed either way) |
| 0509 | 161L l22-24 `(` ... `)` | not in key | null / para | none ("sando" stays an unread stretch; "para sando" is no reading) |
| 0509 | 161R l10 «quatro» | quatro | i | none (already a departure) |
| 04xx | 340R l14 "por quatro partes" | quatro | i | **strict to departure (-1)** |
| 04xx | 340R l18 «batalla», «de» | ba | ua | none (already departures) |
| 04xx, 0505 | "exercito imperial" | im | in | none ("inperial" kept as decoded, a spelling of the time) |
| 09xx_f247 | imstante, imformar, imdispensable | im | in | none (strict either way) |
| 09xx_f247 | 251R parenthesis before "como lo ofrecio" | not in key | null | none |
| 09xx_f247 | "al baron de Hoensbroeck)" | not in key | `)` para | **strict to departure (-1)**: a spurious "para" must be dropped |
| 09xx_f247 | "las «tropas») para que" | not in key | `)` para | none (the spurious "para" falls on «tropas», already emended) |
| 09xx_f247 | unread stretch "es ta n n principe a l" | a | null | none (still unread) |
| 09xx_f247 | «otra» (two places) | a | null | none (emended either way) |
| 0629, undated_343R | | | | decodes identical |

**Result.** Key v5 gives 2 fewer strict words than key v3 over the six letters (557 against 559 of 779), and closes no
hole. Under the rule fixed in PROTOCOL_v6.md before key v5 was built, the key v3 readings stay counted. The six letters
are not improved by a Spanish-only key: their holes are codes seen once or never in any training letter (~80, ~13, 74,
~111, 234, n4, the λ number mark) and sense emendations of values the training letters fix the other way, which no
further training on the same letters can change. Only a clear of the time, or more cipher letters of 1674 with clears,
would close them.
