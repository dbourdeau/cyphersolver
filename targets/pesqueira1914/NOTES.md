# Roberto V. Pesqueira to Venustiano Carranza ("Sonpre"), Oct–Nov 1914 (`pesqueira1914`)

Status: in progress (`53 / 76` exact cipher words = `69.7%`, `23` holes: `4 / 9` on 29 Oct and `19 / 67` on 3 Nov; below the 95% read bar with workable gaps). Independent re-solution and full write-up; prior key recovery and unpublished draft reading by Daniel Bourdeau (`cyphersolver`, 23 December 2026).

- **Catalogue:** `#13045`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares:
  - exp. XI/481.5/293, vol. 1, PDF pp. 256 and 262 (29 October 1914, Laredo / Douglas, Ariz.);
  - exp. XI/481.5/31, vol. 1, PDF pp. 242–244 (3 November 1914, Piedras Negras to Puebla).
- **Correspondents:** Roberto V. Pesqueira → Venustiano Carranza.
- **Cipher system:** 6-column columnar transposition in blocks of 30 letters (5 rows × 6 columns, or 33–34 letters in 6 rows × 6 columns), signaled by the key indicator *SONPRE*. Plaintext is written left-to-right into 6 columns and transmitted by reading columns in order **`2, 3, 4, 1, 6, 5`** (decrypting permutation **`4, 1, 2, 3, 6, 5`**, 0-indexed `(3, 0, 1, 2, 5, 4)`), with trailing `X` padding to complete 30-letter blocks.

## Prior work

Catalogue `#13045` (`vetting.key_held`) records that Daniel Bourdeau / the `cyphersolver` project recovered the transposition key during source screening on 23 December 2026 and held an unpublished draft reading. The present target is an independent re-solution and full write-up (transcription, mechanical replay, exhaustive `6!` statistical control, reading, and translation), filed without `first_break`.

## External corroboration

PDF p. 256 of exp. XI/481.5/293 preserves a contemporary partial decipherment of the 29 October 1914 telegram (*"Señor Cole telegrafíome ofreciendo ayuda EXPRESI DOSTE ROT XEVEL"*), confirming the first block (*Señor Cole telegrafíome ofreciendo*) and showing that the 1914 clerk failed on the second block (*ayuda ex-presidente Roosevelt*) due to two dropped letters in telegraph transmission.

## Coverage and verification

- **Transcription:** 397 cipher letters across 13 transposition blocks (2 blocks in the 29 Oct telegram, 11 blocks in the 3 Nov telegram).
- **Mechanical replay:** `docs/_replay.py` reproduces all 13 blocks with `0.0%` unmarked differences (`replay.json`, `replay.tsv`): `53 / 76` exact cipher words (`69.7%`) and `23` bracketed holes (`4 / 9` exact = `55.6%` on 29 Oct; `48 / 67` exact = `71.6%` on 3 Nov); `372 / 397` exact cipher letters (`93.7%`).
- **Statistical control:** `control.py` evaluates all `6! = 720` possible 6-column permutations exhaustively on the `es-modern` 4-gram LM: real = `-2.606652` vs null mean = `-4.399806` (sd = `0.254228`, z = `+7.05`, rank `#1/720`, `0/719` exceedances, p = `0.001389`).

## Remaining gaps

- **29 October 1914 telegram (`OCT29_B1`–`OCT29_B2`, 4 bracketed words, workable):** `ofre[c]ie[nd]`, `expresid[en]te`, `ro[os]evel[t]`, and `[xxx]`. While the contemporary office decode on p. 256 confirms telegraph letter drops in `OCT29_B2`, re-checking the typed scan of p. 262 is needed to verify each individual letter against the transcription.
- **3 November 1914 telegram (`NOV03_B1`–`NOV03_B10`, 19 bracketed words, workable):** Single-letter discrepancies across 19 words (recurring cursive confusions such as `c`/`e`, `n`/`u`, `o`/`a`, `m`/`i`, `q`/`n`). Because the handwritten scans on exp. XI/481.5/31 vol. 1 pp. 242–244 are public, these gaps remain workable by re-checking the transcription against high-resolution crops.

## Escalation

- Re-check all 23 bracketed words against high-resolution crops of AHSEDENA `exp. XI/481.5/293` vol. 1 p. 262 and `exp. XI/481.5/31` vol. 1 pp. 242–244 (Memórica México) to separate LLM transcription misreads from genuine 1914 telegraph/handwriting slips and determine which gaps are permanently blocked by the received text.
