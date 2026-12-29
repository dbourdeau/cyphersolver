# Gen. Álvaro Obregón to Venustiano Carranza, no. 65, 16 November 1914 (`obregon1914no65`)

Status: read. 160 of 166 cipher words come straight from the key (96.4%). The clear copy of the time confirms the other six. Two telegrams of Plutarco Elías Calles of 1915 in the same table were added on 29 Dec 2026 (35 of 35 cipher words, both read at the time; [beling_1915](beling_1915/NOTES.md)). All three telegrams together: 195 of 201 (97.0%).

- **Catalogue:** `#13047`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/315, vol. 3, PDF pp. 155–157 (cipher telegram) and pp. 153–154, stamped 632–633 (contemporary clear decipherment), Memórica México.
- **Correspondents:** Gen. Álvaro Obregón (Mexico City) → Venustiano Carranza (First Chief of the Constitutionalist Army, Córdoba, Veracruz).
- **Date:** **16 November 1914**, 10:00 p.m. (telegram no. 65, "Urgente"). The cipher sheet (p. 155) is mistyped `"16 Oct 1914"`, which is a clerk's slip:
  - The contemporary clear decipherment immediately preceding it (PDF pp. 153–154, stamped 632–633) is dated `"De México, D.F. Nov. 16 de 1914.-"` and addressed to `"Córdoba. Ver.-"`.
  - Neighbouring telegrams in the same volume are from November 1914 (e.g., p. 139: Mexico City to Córdoba, 11 November 1914).
  - The text presupposes the open break with Villa and plans Obregón's move via Salina Cruz and Manzanillo to Guadalajara; on 19 November 1914, J. W. Belt reported to Washington that Obregón expected to leave for Salina Cruz on the 21st (*FRUS* 1914, document 962).
  - (The catalogue entry `#13047` date should likewise be corrected from October to November 1914.)

## Cipher system and key structure

- **System:** Four-alphabet homophonic two-digit numerical substitution (`01`–`99`; 74 distinct numbers in use), interleaved with clear Spanish over three typed sheets.
- **Regular 4-run shifted-alphabet key:** The recovered table consists of four cyclical `a–z` runs over `1–26`, `27–52`, `53–78`, and `79–100`, starting at **`c`, `i`, `i`, `g`** respectively (`01=c … 26=b`, `27=i … 52=h`, `53=i … 78=h`, `79=g … 100=b`) — the same key family as `carranza1915` and `ahsedena1914`.
- **Numbers in `key.tsv`:** 82, of which 74 occur in no. 65. The other eight (28, 35, 54, 60, 61, 78, 87, 88) come from the two Calles telegrams and fall on the same four runs.

## Two telegrams of Calles in the same table (added 29 December 2026)

General Plutarco Elías Calles, Douglas, Arizona, to Carranza at Veracruz, AHSEDENA exp. XI/481.5/97: 30 January 1915 (vol. 1, PDF p. 178, 35 numbers) and 17 March 1915 (vol. 2, PDF p. 49, 200 numbers). Andrew Beling, with AI agents, found and transcribed them (PR #4952; sent as a folder of its own, `calles1915`, and moved here in the review, because the table is the same). Files, comparison with the clear copies and doubts: [beling_1915](beling_1915/NOTES.md).

- **Read at the time.** A typed clear copy stands on the leaf before each telegram (vol. 1 p. 177; vol. 2 p. 48). No first reading is claimed.
- **Same table.** 50 of their 58 different numbers are in the key of no. 65 with the same value; the other eight fall on the same runs. The clear copies give the runs C, I, I, G without the use of no. 65 (`beling_1915/derive_key.py`), and so confirm the key from outside.
- **Also in Montalvo's index.** Bernardo Montalvo (Zenodo, version 5, 28 Dec 2026, 10.5281/zenodo.25734115) gives the rows C, I, I, G for three more telegrams from Mexico City to Carranza at Córdoba, exp. XI/481.5/96, vol. 6: N1266 (17 Nov 1914, PDF pp. 163-164), N1267 (Obregón, 17 Nov 1914, pp. 168-169) and N1276 (Obregón, 22 Nov 1914, pp. 226-227). They are not in this folder and were not checked here.

| telegram | numbers | cipher words | straight from the key | counted as read |
|---|---:|---:|---:|---:|
| Obregón, 16 Nov 1914, no. 65 | 976 | 166 | 160 | 160 |
| Calles, 30 Jan 1915 | 35 | 5 | 4 | 5 |
| Calles, 17 Mar 1915 | 200 | 30 | 29 | 30 |
| **Together** | **1,211** | **201** | **193 (96.0%)** | **195 (97.0%)** |

The two Calles words that are not straight from the key (*Truj[il]lo*, *abastecim[i]ento*) are given by the clear copies and are counted as read. The six such words of no. 65 are given by its clear copy too; they stay outside the count of no. 65, as it was first published.

## Prior art, contemporary decipherment, and credits

- **Not a first break (`first_break: false`).** Two prior readings predate this submission (both identified after our independent ciphertext-only solution):
  1. **Contemporary 1914 decipherment (in the same volume):** PDF pp. 153–154 (stamped 632–633), typed on the letterhead `"EJERCITO CONSTITUCIONALISTA / ESTADO MAYOR DEL PRIMER JEFE"`, preserve the contemporary clear text. Visual verification of pp. 153–154 confirms all six clerk-slip restorations (`repa[r]aciones`, `[c]uarenta`, `obj[et]ivo`, `avan[z]ar`, `tri[n]idad`, `prestigi[o]`). In two places the cipher preserves text that the clear sheet drops or garbles:
     - On p. 153 (stamped 632), the clear sheet skips `"porque habría el peligro de que emprendieran la"` (reading `"cien o mas kilómetros [xxx] diarios en la campaña por los flancos"`).
     - On p. 154 (stamped 633), the clear sheet types `"que há tratado de darle TREINTA a prensa subvencionada"` where the cipher has `30-25` = `l-a` (`"la"`), the clerk having left `30` spelled out as `TREINTA` instead of substituting `l`.
  2. **Daniel Bourdeau (23 December 2026):** Recovered the key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico/held.json`.
- **Independent verification (Brice Dudout, 28 December 2026):** Brice Dudout (`@bdudout`, with Claude agents, PR #4736 review) independently transcribed the telegram and matched all **976/976** groups (including `"7Z"` on p. 156 = `72`), discovered the contemporary clear text on pp. 153–154 and the two cipher-vs-clear differences, corrected the date to 16 November 1914, documented the 4-run shifted-alphabet key structure, and noted Daniel Bourdeau's 23 December 2026 key recovery.
- **Independent verification (Tarruck Wheeler, 28 December 2026, issue #4745):** the same key and 976/976 numbers, and, before the review of PR #4736, the clear text on pp. 153-154 and the date 16 November 1914. One more difference: where the numbers give *los hombres honrados*, the clear sheet has only *los hombres*.
- **Unchecked print sources:** Álvaro Obregón's *Ocho mil kilómetros en campaña* (1917), Juan Barragán Rodríguez, and Isidro Fabela were not checked; the telegram may also appear in print.

## Coverage and verification (no. 65)

- **Transcription:** 976 two-digit cipher numbers across 93 runs (74 distinct numbers), 976/976 mapped (100%). A stray single digit `-7` at the end of run `P157_R13` before `respetuosamente` is omitted as a non-code closing slip.
- **Mechanical replay:** `replay.py` reproduces all 93 runs with 0.0% unmarked differences (6 marked single-token clerk slips: `repa[r]aciones`, `[c]uarenta`, `obj[et]ivo`, `avan[z]ar`, `tri[n]idad`, `prestigi[o]`; plus standard `i/y` equivalence in `ia`/`ya`).
- **Statistical control:** `control.py` runs 5,000 random permutations of the 74 codes of `key.tsv` that no. 65 uses against `es-modern` 4-gram LM: real = -1.537481, null mean = -5.203731 (sd = 0.315639), z = +11.62, 0/5000 exceedances, p = 0.000200.

## Transcription doubts

- `7Z` (p. 156) - read: 72; checked: image, decode, transcription; two separate copies (PR #4736, Brice Dudout) and issue #4745 agree on all 976 numbers.
- `-7` at the end of run P157_R13 - read: nothing, a stray closing figure; checked: image, decode; it stands before *respetuosamente* and makes no number.
- The two Calles telegrams - read: all numbers plain, none doubtful; checked: image, decode; see [beling_1915](beling_1915/NOTES.md). An AI agent compared the 35 numbers of 30 January with the scan in the review of PR #4952 and found no difference.
