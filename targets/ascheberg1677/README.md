# King Charles XI to Rutger von Ascheberg & Uggla (`ascheberg1677`, Uppsala UB `E 472`)

Previously unpublished Scanian War (*Skånska kriget*) cipher dispatches of **King Charles XI of Sweden** (*Carolus*) from **Uppsala University Library, MS `E 472`** (September 1677 – April 1678), omitted from Alf Åberg's 1951 edition.

- **Cipher:** Bilingual German/Swedish **3×9 transposed alphabetical homophonic grid (`+9` row step, `27–128`)** with a 9th column for **`ä` (`35, 44`), `ö` (`69, 78, 87`), `å` (`103, 112`)** (ä and å used only in the Swedish letter 0021; ö also in the German letters), `1–26` word-boundary nulls, and sparse nomenclators (`191 = Christianstad`).
- **Validation:** Two-stage DigiCert RFC 3161 pre-registered blind cross-letter holdout (`key_v1.tsv` built strictly from 21 Sept 1677, tested one-shot on virgin 8 Apr 1678 page `0012`, 195/198 = 98.48% blind A/B agreement): **`lex = 0.6149`, `z = +11.63`, `0/200` controls, `VALIDATED`** (`tools/holdout/check.py` → `valid`).
- **Coverage:** **1,242 / 1,298 cipher tokens mapped (95.7%)** across four cipher texts (`verify_replay.py` = `REPLAY OK`).

## Documents

1. `0001`–`0002` (Halmstad, 21 Sept 1677, German, partially glossed): Orders Ascheberg to hasten to Kristianstad with troops, baggage, and artillery (`reading_0001_0002.md`, `translation_0001_0002.md`).
2. `0003` (Halmstad, 21 Sept 1677, German, **completely unglossed P.S.**): Warns that the Danes are concentrating their entire force on Zealand near **Køge** to cross into Scania, and orders Uggla's regiment onto the march immediately (`reading_0003.md`, `translation_0003.md`).
3. `0011`–`0012` (Ljungby, 8 Apr 1678, German, **completely unglossed**, duplicate `0015`/`0017`): Spring campaign orders on the expected Danish landing, ordering Uggla (freshly mustered by **Nils Bielke**) to move upon notification from **Sven Ranck** or assemble at the **Västergötland** border (`reading_0011_0012.md`, `translation_0011_0012.md`).
4. `0021` (Ljungby, 8 Apr 1678, **17th-century Swedish, completely unglossed**, to Colonel/Major-General **Uggla**): Companion Swedish order in the exact same cipher, the only text using the `ä` and `å` values (`reading_0021.md`, `translation_0021.md`).
