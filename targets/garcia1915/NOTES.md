# A. G. García to Venustiano Carranza, 13 May 1915 (`garcia1915`)

Status: read. 51 of 53 cipher words (96.2%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4656, an AI agent, 28 December 2026). Compared with PDF pp. 77-78 at the doubtful places, and with a second transcription made from the scan by an AI agent on 27 December 2026 (344 letters equal, 3 different). The sheet has `DKDLB` and `TDWRL`; both corrected here.

- **Catalogue:** `#13001`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/97, tomo III, PDF pp. 77–78 (Memórica México).
- **Correspondents:** Andrés G. García (Mexican consul, El Paso, Texas) to Venustiano Carranza (Veracruz).
- **Date:** 13 May 1915 (received Veracruz 14 May 1915; cable no. 25, Cía. Telegráfica Mexicana "Via Galveston").
- **Cipher system:** Monoalphabetic letter substitution written in five-letter groups interleaved with clear Spanish words; 22 plaintext letters attested (plus `G` as a trailing null/pad letter completing the final five-letter group `JDWCG`).

## External corroboration

A second cable from Andrés G. García to Carranza in the same volume (exp. XI/481.5/97, tomo III, PDF p. 121, dated 18/19 May 1915) uses the identical monoalphabetic substitution table, and its contemporary clear-text transcription is preserved on PDF p. 119. Every letter shared between the two cables agrees (e.g., `QUWONLPJDWCKVUPUKYQQPWJDB` = *cien dolares [a] Philip M[c]Cleary*, `WOIDWRJDWNUOWDL` = *entregare dinero*, `NWCKWQVJNL` = *despechado*).

## Coverage and verification

- **Transcription:** 347 cipher letters across 11 runs (345 mapped to plaintext letters, 1 trailing pad `G`, 1 telegraph slip `H` in `ZPUHI` for `Q` = `c`).
- **Reading:** 51 of 53 cipher words exact under `key.tsv` (96.2%); two have supplied letters (`confli[c]to`, `[Vi]llarreal`). Two words have letters written twice on the sheet (`sondearloss`, `totodo`).
- **Mechanical replay:** `replay.py` reproduces the reading with 0.0% unmarked differences (`replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` runs 5,000 random permutations of the 22 cipher-to-plaintext letter assignments against the `es-modern` character 4-gram language model (`lang/lm.py`).
