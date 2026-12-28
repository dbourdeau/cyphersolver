# Gen. Jesús Carranza to Venustiano Carranza, 29 December 1914 (`carranza1914dec`)

Status: read. 100 of 102 cipher words come straight from the key (98.0%); *complet[a]r* and *vi[o]* have a slip.

Earlier key: Daniel Bourdeau recovered this key from the ciphertext on 27 December 2026 and noted a short draft reading (catalogue #12997, `vetting.key_held`). The key and the full reading here were made independently; this is not the first break.

- **Catalogue:** `#12997`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/209, tomo I, PDF pp. 286–289 (Memórica México).
- **Correspondents:** Gen. Jesús Carranza (Salina Cruz, Oaxaca) → Venustiano Carranza (Veracruz).
- **Date:** 29 December 1914 (telegram no. 14, sent two days before Jesús Carranza's capture at San Jerónimo, Oaxaca).
- **Cipher system:** Homophonic two-digit numerical substitution (00–99) with digraph/trigraph codes (`41 = ll`, `42 = con`, `46 = por`, `10 = que`, `50 = que`), interleaved with clear Spanish over four typed sheets.

## Coverage and verification

- **Transcription:** 467 two-digit cipher numbers across 21 runs (50 distinct numbers), 467/467 mapped (100%).
- **Mechanical replay:** `replay.py` reproduces the entire 4-page telegram with 0.0% unmarked differences (only 2 single-letter clerk slips: `completer` → `complet[a]r` and `viy` → `vi[o]`).
- **Statistical control:** `control.py` runs 5,000 length-preserving random permutations of the 50 mapped codes in `key.tsv` against the `es-modern` character 4-gram LM.

## Transcription doubts

- none: the 447 numbers of pp. 286-288 were compared with the scan by an AI agent (review of PR #4705) and none differs; the 20 numbers of p. 289 were not compared, and both runs there make sense with the key.
