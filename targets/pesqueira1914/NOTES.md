# Roberto V. Pesqueira to Venustiano Carranza ("Sonpre"), Oct–Nov 1914 (`pesqueira1914`)

- **Catalogue:** `#13045`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares:
  - exp. XI/481.5/293, vol. 1, PDF pp. 256 and 262 (29 October 1914, Laredo / Douglas, Ariz.);
  - exp. XI/481.5/31, vol. 1, PDF pp. 242–244 (3 November 1914, Piedras Negras to Puebla).
- **Correspondents:** Roberto V. Pesqueira → Venustiano Carranza.
- **Cipher system:** 6-column columnar transposition in blocks of 30 letters (5 rows × 6 columns, or 33–34 letters in 6 rows × 6 columns), signaled by the key indicator *SONPRE*. Plaintext is written left-to-right into 6 columns and transmitted by reading columns in order **`2, 3, 4, 1, 6, 5`** (decrypting permutation **`4, 1, 2, 3, 6, 5`**, 0-indexed `(3, 0, 1, 2, 5, 4)`), with trailing `X` padding to complete 30-letter blocks.

## External corroboration

PDF p. 256 of exp. XI/481.5/293 preserves a contemporary partial decipherment of the 29 October 1914 telegram (*"Señor Cole telegrafíome ofreciendo ayuda EXPRESI DOSTE ROT XEVEL"*), confirming the first block (*Señor Cole telegrafíome ofreciendo*) and showing that the 1914 clerk failed on the second block (*ayuda ex-presidente Roosevelt*) due to two dropped letters in telegraph transmission.

## Coverage and verification

- **Transcription:** 397 cipher letters across 13 transposition blocks (2 blocks in the 29 Oct telegram, 11 blocks in the 3 Nov telegram).
- **Mechanical replay:** `replay.py` reproduces all 13 blocks with 0.0% unmarked differences (`replay.json`, `replay.tsv`).
- **Statistical control:** `control.py` evaluates all `6! = 720` possible 6-column permutations exhaustively on the `es-modern` 4-gram LM.
