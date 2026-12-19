# Catalogue 1468 (`DLXXIII.2.41.1-41` & `DLXXIII.2.41.19-41`): 28 April 1914 Veracruz Battle Report — Mutual Rosetta Decipherment

Both **`DLXXIII.2.41.1-41`** (*Clave nº 99*, Rubio Navarrete → Secretary of War Aureliano Blanquet, 3 pages) and **`DLXXIII.2.41.19-41`** (Huerta presidential syllabary, Tamarindo, 28 April 1914, Rubio Navarrete → President Victoriano Huerta, 3 pages) are listed as **unread** in `../NOTES.md` (*"These tables are not in the file; those pieces are not read here"*).

## Core Finding

Comparing the two 3-page telegrams reveals that they are **differently enciphered transmissions of the exact same 28 April 1914 Veracruz battle report** (sent 7 days after the U.S. landing at Veracruz). Because each transmission leaves different words in clear text and enciphers different phrases, cross-aligning them recovers both cipher tables directly from the ciphertexts and clear-text parallels:

| Document | Cipher System | Recovered Key Entries | Mechanical Coverage | Open Tokens |
| :--- | :--- |---:|---:| :--- |
| `DLXXIII.2.41.1-41` (3 pp.) | *Clave nº 99* | `39` (`clave99_key.tsv`) | **79 / 82 (96.3%)** | `8`, `95`, `106` |
| `DLXXIII.2.41.19-41` (3 pp.) | Huerta 1914 syllabary | `46` (`huerta1914_key.tsv`) | **152 / 155 (98.1%)** | `33`, `58`, `79` |

## Contents

- [`sources.tsv`](sources.tsv): Direct CEHM-Carso `visor.cehm.org.mx` URLs for both 3-page telegrams (no archive images committed).
- [`clave99_key.tsv`](clave99_key.tsv): 39 recovered entries of *Clave nº 99* with exact span evidence.
- [`huerta1914_key.tsv`](huerta1914_key.tsv): 46 recovered entries of the Huerta 1914 presidential syllabary with exact span evidence.
- [`texts/`](texts/): Complete raw transcriptions (`*_transcription.txt`) and unedited mechanical decryptions (`*_decryption.txt`) for both telegrams.
- [`reading_es_en.md`](reading_es_en.md): Coherent Spanish plaintext, English translation, historical context, and clerk/transcription notes (with all 2 remaining open slots honestly marked).
- [`scripts/verify_rosetta.py`](scripts/verify_rosetta.py): Reproducible standalone verification script.
