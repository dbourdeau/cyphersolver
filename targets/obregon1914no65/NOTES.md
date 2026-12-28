# Gen. Álvaro Obregón to Venustiano Carranza, no. 65, 16 November 1914 (`obregon1914no65`)

Status: read. 160 of 166 cipher words come straight from the key (96.4%). The clear copy of the time confirms the other six.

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

## Prior art, contemporary decipherment, and credits

- **Not a first break (`first_break: false`).** Two prior readings predate this submission (both identified after our independent ciphertext-only solution):
  1. **Contemporary 1914 decipherment (in the same volume):** PDF pp. 153–154 (stamped 632–633), typed on the letterhead `"EJERCITO CONSTITUCIONALISTA / ESTADO MAYOR DEL PRIMER JEFE"`, preserve the contemporary clear text. Visual verification of pp. 153–154 confirms all six clerk-slip restorations (`repa[r]aciones`, `[c]uarenta`, `obj[et]ivo`, `avan[z]ar`, `tri[n]idad`, `prestigi[o]`). In two places the cipher preserves text that the clear sheet drops or garbles:
     - On p. 153 (stamped 632), the clear sheet skips `"porque habría el peligro de que emprendieran la"` (reading `"cien o mas kilómetros [xxx] diarios en la campaña por los flancos"`).
     - On p. 154 (stamped 633), the clear sheet types `"que há tratado de darle TREINTA a prensa subvencionada"` where the cipher has `30-25` = `l-a` (`"la"`), the clerk having left `30` spelled out as `TREINTA` instead of substituting `l`.
  2. **Daniel Bourdeau (23 December 2026):** Recovered the key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico/held.json`.
- **Independent verification (Brice Dudout, 28 December 2026):** Brice Dudout (`@bdudout`, with Claude agents, PR #4736 review) independently transcribed the telegram and matched all **976/976** groups (including `"7Z"` on p. 156 = `72`), discovered the contemporary clear text on pp. 153–154 and the two cipher-vs-clear differences, corrected the date to 16 November 1914, documented the 4-run shifted-alphabet key structure, and noted Daniel Bourdeau's 23 December 2026 key recovery.
- **Independent verification (Tarruck Wheeler, 28 December 2026, issue #4745):** the same key and 976/976 numbers, and, before the review of PR #4736, the clear text on pp. 153-154 and the date 16 November 1914. One more difference: where the numbers give *los hombres honrados*, the clear sheet has only *los hombres*.
- **Unchecked print sources:** Álvaro Obregón's *Ocho mil kilómetros en campaña* (1917), Juan Barragán Rodríguez, and Isidro Fabela were not checked; the telegram may also appear in print.

## Coverage and verification

- **Transcription:** 976 two-digit cipher numbers across 93 runs (74 distinct numbers), 976/976 mapped (100%). A stray single digit `-7` at the end of run `P157_R13` before `respetuosamente` is omitted as a non-code closing slip.
- **Mechanical replay:** `replay.py` reproduces all 93 runs with 0.0% unmarked differences (6 marked single-token clerk slips: `repa[r]aciones`, `[c]uarenta`, `obj[et]ivo`, `avan[z]ar`, `tri[n]idad`, `prestigi[o]`; plus standard `i/y` equivalence in `ia`/`ya`).
- **Statistical control:** `control.py` runs 5,000 random permutations of the 74 mapped codes in `key.tsv` against `es-modern` 4-gram LM: real = -1.537481, null mean = -5.203731 (sd = 0.315639), z = +11.62, 0/5000 exceedances, p = 0.000200.

## Transcription doubts

- `7Z` (p. 156) - read: 72; checked: image, decode, transcription; two separate copies (PR #4736, Brice Dudout) and issue #4745 agree on all 976 numbers.
- `-7` at the end of run P157_R13 - read: nothing, a stray closing figure; checked: image, decode; it stands before *respetuosamente* and makes no number.
