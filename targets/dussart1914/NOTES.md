# dussart1914: Constitutionalist Agent (Veracruz) to Venustiano Carranza (Saltillo), 25 June 1914

Status: **read in part** (27 of 32 cipher words exact literal = **84.4%**; 186 of 189 cipher numbers mapped = **98.4%**, 184 of 189 exact = **97.4%**, 3 occurrences of open code `[64]`, 2 single-digit typist slips, 0 transcription doubts).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Documents:** CEHM-Carso, Fondo XXI (*Manuscritos del Primer Jefe del Ejército Constitucionalista*), `XXI.9.962.2-2` (Archivo No. 5,506, 5 typed pages, ciphers in 18 runs on pp. 2–4; signature on p. 5 unread in the CEHM catalogue) and enclosed printed calling card `XXI.9.962.1-2` (*"Felipe Dussart / Comandante militar del Istmo de Tehuantepec."*). No contemporary decipherment appears on any page.
- **Prior work & credit:** First read in `research/hunt_2026-12-21/cehm/held.json` (Daniel Bourdeau, `first_break: false`), which described the cipher as three shifted 26-letter bands (`10–35`, `36–61`, `62–87`). Our non-circular structural recovery shows that the system is in fact a **3×10 homophonic coordinate grid** (columns `1..9, 0`), explaining `10 = j`, `40/70 = t`, and `21/23/25/29 = a/c/e/i` with zero exceptions. Web and repository searches found no published reading or prior target folder.

| Document | Shelfmark | Date | Cipher runs | Cipher words | Exact | Open (`[64]`) | Slips | Image-only | State |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| [XXI.9.962.2-2](reading.md) | CEHM-Carso `XXI.9.962.2-2` | 25 June 1914 | 18 | 32 | 27 (84.4%) | 3 | 2 | 27/32 | read in part |

*(If the repeated 5-token name `17.78.21.72.64` is counted as one word rather than two (`Gral.` + `[64]`), the word count is 24 of 29 exact = 82.8%.)*

## How the cipher works

A **3×10 homophonic coordinate table** over the 26-letter alphabet (`A–Z`, no `Ñ`), where the **units digit** gives the column (`1, 2, 3, 4, 5, 6, 7, 8, 9, 0`) and the **tens digit** gives the row:

| Row tens digits | `1` | `2` | `3` | `4` | `5` | `6` | `7` | `8` | `9` | `0` |
|---|---|---|---|---|---|---|---|---|---|---|
| `1`, `2` | A | B | C | D | E | F | G | H | I | J |
| `4`, `7` | K | L | M | N | O | P | Q | R | S | T |
| `3` (`6`?) | U | V | W | X | Y | Z | — | — | — | — |

Attested homophones: `a = 11, 21`; `c = 13, 23`; `e = 15, 25`; `i = 19, 29`; `l = 42, 72`; `n = 44, 74`; `o = 45, 75`; `r = 48, 78`; `s = 49, 79`; `t = 40, 70`.

Worked line (`p2`, `R01`):
- `14`(d) `.` `31`(u) `.` `79`(s) `.` `49`(s) `.` `21`(a) `.` `48`(r) `.` `70`(t) -> **`Dussart`**

## What was happening

Written from US-occupied Veracruz on 25 June 1914 to First Chief Venustiano Carranza at Saltillo, the five-page report covers five intelligence subjects (three partly enciphered):
1. **Dr. Felipe Dussart (`p2`, `R01–R08`):** The agent encloses Dussart's calling card (`XXI.9.962.1-2`, styling himself *"Comandante militar del Istmo de Tehuantepec"*) to expose his *"bombastic and spurious title"*, reporting that Dussart is walking into a trap by traveling to **Tuxpan** with **Colonel [Heriberto] Jara** (named in clear on p. 5 as Veracruz's Secretary of Government).
2. **Confidential agent for the Government of Veracruz (`p2`, `R09–R13`):** **Colonel Jara** delivered a letter signed by **General [64]** (historically consistent with Veracruz Governor and Military Commander General Cándido Aguilar, headquartered at Tuxpan, though code `64` itself is kept open) appointing **Francisco Malpica Silva** (general manager of the Veracruz newspaper *El Dictamen*) as confidential agent.
3. **The June 1914 break with General Felipe Ángeles (`p3–p4`, `R14–R18`):** Referring to the mid-June 1914 crisis between Carranza and Pancho Villa's División del Norte before Zacatecas, the agent reports that *"the friction and dismissal of your until recently loyal friend"* (**General Ángeles**) stemmed from his having *"drafted [the] telegram addressed to you and signed by various Villista generals"*, dismissing the dissenters as *"a small group of disloyal men"* (`desleales`).

## Key recovery and statistical controls

- **Non-circular exhaustive grid recovery (`derive_key.py`):** Searching all valid `3×10` coordinate assignments over the five recurring tens digits `{1, 2, 3, 4, 7}` and both column orderings (`1..9,0` and `0..9`) on the deduplicated cipher runs (zero cribs, `es-modern` 4-grams) selects `cols=1..9,0`, `tens->row={1:0, 2:0, 3:2, 4:1, 7:1}` at **`-47.3866`** against runner-up `-53.0240` (margin **`+5.6375`**), reproducing all 33 mapped entries of `key.tsv` identically.
- **Permutation null (`control.py`):** On deduplicated cipher runs, the recovered grid scores `-2.5093` log-prob/char against 5,000 random permutations of its values (mean `-6.1070`, sd `0.4189`, max `-4.5955`), **z = 8.59**, `0/5000` exceedances (`p <= 0.00020`).
- **Repository validation (`docs/_validate.py`):** `186` read tokens (`3` unread `[64]`), `33` types (`5.64` tokens/type), `es-modern` order 4: reading **`-2.805`** per letter; 200 random keys mean `-6.602` (sd `0.603`, max `-4.933`, **z = 6.3**, `p = 0.005`); 6 shuffled refits mean `-3.115` (sd `0.103`, max `-2.976`, **z = 3.0**); annealer power `-2.809`. Verdict: **`pass`**.

## Transcription doubts

No doubt is left open. Every digit was checked on high-resolution crops (`1921x2487` to `1964x2514` px). Two typist-cancelled mistakes on page 3 were verified at zoom and excluded from the cipher token sequence:
- `p3`, `R15` - read: `y destitución`; checked: enlarged image, decode; a two-digit mistype between `15.` and `49.` is struck through with `xx` by the typist.
- `p3`, `R17` - read: `varios generales villistas`; checked: enlarged image, decode; a mistyped `21` between `44.` and `15.` is struck through with `xx` by the typist.
- `p2`, `R09` - read: `Gobierno Ve[r]acruz`; checked: enlarged image, decode; `18` is clearly typed on the scan (single-digit row slip for `48 = r`).
- `p3`, `R16` - read: `redactó telegra[m]`; checked: enlarged image, decode; `42` (`l`) is clearly typed before the clear letter `a` (`...17.48.11.42. a dirijido`, single-digit slip for `43 = m`).


Note on replay count: `docs/_replay.py` reports 27/29 (93.1%) exact alphabetic words in `replay.json` because it excludes the three open-code `[64]` tokens from the word denominator and tracks them separately under `units.no-value = 3`; counting all 32 enciphered word tokens gives our strict 27/32 (84.4%) figure.

## Remaining gaps

- `64` in `17.78.21.72.64` (`Gral. [64]`, three occurrences: `R02`, `R07`, `R11`) — blocker: no-key-material; tens digit `6` occurs nowhere else in the letter. Under row-step `+3` symmetry (`4, 7` and `3, 6`), `64` would decode as `x` (`Gral. X`, a cover initial for General Cándido Aguilar at Tuxpan), while row-0 or row-1 assignment would give `d` or `n`; left open until another document in this grid or its key sheet is located.
- Two single-digit typist slips (`18` for `48` in `Ve[r]acruz`, `R09`; `42` for `43` in `telegra[m]`, `R16`) — blocker: no-key-material; both digits are plainly typed on the unique surviving sheet.

## Escalation

- [x] siblings — `XXI.9.962.1-2` (Dussart's calling card) and all five pages of `XXI.9.962.2-2` inspected; no other letter in this 3×10 grid was found in our search of `research/latam_mexico/cehm_hits.json`.
- [x] clear-pages — all five pages of `XXI.9.962.2-2` inspected; no contemporary decipherment present.
- [x] known-keys — checked against upstream 3×10 numeric keys; distinct row-tens layout (`1,2 / 4,7 / 3`).
- [x] print — web searches for Felipe Dussart, Francisco Malpica Silva, and June 1914 Veracruz found historical context but no published reading of this letter.
- [x] key-rebuild — all 33 recurring-tens codes recovered automatically by `derive_key.py`; singleton tens-digit `6` (`64`) left open.
- [x] retry — high-resolution crops checked for all overstrikes and typist slips (`R09`, `R15`, `R16`, `R17`).

## Sources and rights

Public viewer scans from Centro de Estudios de Historia de México Carso (CEHM-Carso), no login required (`visor.cehm.org.mx`, footer states "Todos los derechos reservados"). Scans are linked in `sources.tsv` and not committed.

## Reproduce

```sh
python3 targets/dussart1914/derive_key.py --check
python3 targets/dussart1914/decode.py --check
python3 targets/dussart1914/control.py
python3 docs/_replay.py dussart1914 --check
```

## Credit

First read in `research/hunt_2026-12-21/cehm/held.json` (Daniel Bourdeau). Structural 3×10 coordinate-grid recovery, verified transcription, statistical controls, reading, and translation by Andrew Beling (ajbeling), with AI agents. No person has checked the transcription against the scans.
