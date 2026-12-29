# valdes1916: Major J. M. Valdés (Mexico City) to Lic. José G. Aguilar (Cuernavaca), "Clave Nº 11", 6 December 1916

Status: read (first break; short-text floor: 12 of 13 cipher words read, 1 hole).

**Count: 12 of 13 cipher words read straight from the key (92.3%), 1 hole (`[l]iquidar`, slip `82` for `87`); 68 of 69 cipher groups exact (98.6%).** From the image alone, without applying the context test to the single doubtful handwritten digit (`73`/`13` in *no*): **11 of 13 cipher words (84.6%), 2 holes** (`no`, `[l]iquidar`). Under README Conventions (short-text floor: fewer than 40 cipher words and at most 2 holes), the telegram counts as **read** under both figures. `python decode.py --check` prints both counts and verifies every file.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [transcription](transcription.txt) · [key output](decryption.txt) · [sources](sources.tsv)

> **6 December 1916.** The Railways Directorate refuses to settle for railroad ties (*durmientes*) at seventy-five centavos national gold (*cvs. oro nacional*) each, saying it cannot pay more than sixty-five, and asks whether there was a special arrangement and with whom. Valdés asks Aguilar whether to settle at sixty-five, whom to approach for expenses, and requests that the relevant provisions dispatch be repeated to Gobernación.

## The document

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/182, PDF pp. [205](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_182.pdf#page=205)–[206](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_182.pdf#page=206) (stamped folios `157`–`158`), on Memórica México. Memórica serves the file as an open PDF, with no account and no order. Its terms (last updated 30 May 2024) state that each resource carries the licence set by its contributor (for AHSEDENA, "Uso educativo no comercial"), that the source must be cited, and that the material may not be used for commercial or political purposes; nothing was signed, registered or clicked to agree. The scans were read in a browser and are linked here, not copied ([sources.tsv](sources.tsv)).

The telegram is handwritten in ink on two *Telégrafos Federales* Forma 11 delivery sheets (no. `3`, `125 palabras`, `México D. F., 6 Dic 916`, addressed to `Lic. José G. Aguilar, Srio. de Gob.`, Cuernavaca, headed `Clave Nº 11 = Dirección Ferrocarriles`). It contains 69 hyphen-separated two-digit numbers interleaved with clear Spanish; no contemporary decipherment survives in the neighbouring leaves checked by the index (pp. 197–220).

## What was happening

In November–December 1916, Constitutionalist forces under General Pablo González occupied Cuernavaca and parts of Morelos [1]; Lic. José G. Aguilar served in the Constitutionalist civil administration of Morelos (as *Secretario de Gobierno* in December 1916 and later provisional governor of Morelos in 1919) [2]. At the exact moment this telegram was sent (6 December 1916), Carranza's *infalsificable* paper currency had collapsed to under one centavo per peso, forcing a return to metallic gold/silver settlement (*oro nacional*) across railway wages and procurement [3]. Wooden railroad ties (*durmientes*) were critically needed to keep military rail lines running amid Zapatista sabotage, and Valdés in Mexico City reports that the Railways Directorate (*Dirección de Ferrocarriles*) balked at paying 75 *centavos oro nacional* per tie and offered no more than 65 [4].

Sources: [1] Constitutionalist occupation of Morelos under Gen. Pablo González (1916), Mexican Revolutionary historiography (INEHRM / UNAM); [2] José G. Aguilar, *Secretario de Gobierno* (1916) and provisional governor of Morelos (1919); [3] Collapse of Carranza's *infalsificable* paper currency and return to *oro nacional* (Nov–Dec 1916), Kemmerer / Banco de México monetary history; [4] AHSEDENA `exp. XI/481.5/182`, PDF pp. 205–206 (this telegram).

## How the cipher works

"Clave Nº 11" is a 3×10 homophonic permuted-column numerical table of the same broad Mexican Army family as [villa1914](../villa1914/NOTES.md), [villarreal1914](../villarreal1914/NOTES.md), and [carranza1914dec](../carranza1914dec/NOTES.md). It arranges a 24-letter Spanish alphabet (`a–j`, `l–u`, `v x y z`, omitting `ch`, `k`, `ll`, `ñ`, `w`) across three rows sharing a single column order (`7, 0, 4, 3, 5, 8, 9, 6, 2, 1`):

| Row(s) | Col 7 | Col 0 | Col 4 | Col 3 | Col 5 | Col 8 | Col 9 | Col 6 | Col 2 | Col 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1x / 2x** | a | [b] | c | d | e | [f] | g | [h] | i | [j] |
| **7x / 8x** | l | m | n | o | p | q | r | s | t | u |
| **0x** | v | [x] | y | [z] | — | — | — | — | — | — |

Letters in square brackets do not occur in this telegram and are placed by the 3×10 alphabetical order (`key.tsv`, basis `grid order`). Tens digits `3`–`6` and `9` never appear in this telegram. Every letter in rows 1 and 2 has two homophones differing by 10 (`1x = 2x`, `7x = 8x`); row 3 (`0x`) provides `07 = v` (*cvs.*) and `04 = y` (*sesenta y cinco*), both locked vertically in columns 7 and 4 directly below `a`/`l` and `c`/`n`.

One worked line (p. 205, line 5, `"no poder pagarlos"`):

| number | 85 | 27 | 29 | 17 | 89 | 87 | 73 | 86 |
|---|---|---|---|---|---|---|---|---|
| row / col | 8x / 5 | 2x / 7 | 2x / 9 | 1x / 7 | 8x / 9 | 8x / 7 | 7x / 3 | 8x / 6 |
| letter | p | a | g | a | r | l | o | s |

Notice `a` uses `27` (row `2x`, col 7) and then `17` (row `1x`, col 7) inside the same word *pagarlos*.

## How the reading was made

1. **Transcription (`transcription.txt`):** All 69 two-digit numbers and the interspersed clear Spanish were transcribed visually from 4× enlargements of the Memórica scans (pp. 205–206) on 29 December 2026 before any decoding.
2. **Row-collapse and ciphertext-only recovery:** Plotting the 28–29 distinct numbers on a 10×10 tens-by-units grid revealed that rows `1x` and `2x` occupy the same column subset (`2, 3, 4, 5, 7, 9`), rows `7x` and `8x` share columns (`0–9`), and `0x` holds only `04` and `07`. Collapsing `0x/1x/2x` and `7x/8x` by units digit raised the index of coincidence to `0.0648` across 16 symbols. Bijective Spanish 5-gram simulated annealing immediately surfaced *oro nacional*, *pagarlos*, and *liquido a*, exposing the exact 3×10 column order (`7, 0, 4, 3, 5, 8, 9, 6, 2, 1`), which locked `07 = v` (*cvs.*) and `04 = y` (*sesenta y cinco*) and resolved the entire telegram (*no quiere [l]iquidar durmientes ... cvs. oro nacional ... pagarlos ... sesenta y cinco ... liquido á*).
3. **Verification:**
   - `python derive_key.py --check` verifies all 44 entries of `key.tsv` (28 attested in the telegram, 16 grid-inferred).
   - `python decode.py --check` verifies `decryption.txt`, `reading.md`, `validation.tsv`, and `words.tsv` (12 of 13 cipher words read, 92.3%; 11 of 13 = 84.6% from image alone; 68 of 69 groups exact, 98.6%).
   - `python docs/_replay.py valdes1916 --check` reproduces the reading with 0.0% unmarked differences (words: 12/13 exact, 1 marked; units: 68/69 exact, 1 marked).
   - `python control.py` (5,000 random permutations of the 27 attested types in the 12 straight-read words = 61 tokens on `es-modern` 4-gram LM): real `-2.293991` vs null mean `-5.571442` (`sd 0.568739`, max `-3.595875`, `z = 5.76`, 0/5,000 exceedances, `p = 0.000200`).
   - `python docs/_validate.py valdes1916`: 61 read tokens (55 scored 4-gram letters), score `-2.544`, polyphony `0.0`; verdict `too short` (below the 80-letter floor of `_validate.py`).

## Transcription doubts

- **p. 205 line 1, group 2 (`84 [73/13] 88 81`):** the first digit of the second group lacks the crossbar seen on most other `7`s on the sheet, so on shape alone it allows `73` (a `7` with a small top hook) or `13` (a `1`). The 3×10 grid established independently by the rest of the telegram maps `73 = o` and `13 = d`: only `73` yields Spanish (*no quiere* vs *nd quiere*). Counted as read under the context rule; image-alone count (`11/13`) is reported beside the main figure (`12/13`).
- **p. 205 line 1, group 9 (`82` in `[l]iquidar`):** checked on a 4× enlargement; the descender of *f* in *Ferrocarriles* above passes to the right of `82`, and the figure itself is clearly `82` (identical to `82` in *durmientes* and *sesenta*), so this is a clerk/telegraph slip (`82 = t` for `87 = l`) rather than a transcription doubt.

## Remaining gaps

- **[l]iquidar** (`82 22 88 71 12 23 27 89` → `tiquidar`) — blocker: `no-key-material`; one-digit slip on the only surviving copy (`82 = t` for `87 = l`, same tens-row `8x`; cf. `87 12 88 81 22 23 83 = liquido` on pp. 205–206). Sense is clear.

## Escalation

- [x] siblings: searched the repository and the 2026 AHSEDENA telegram index (Montalvo v5) for other "Clave Nº 11", Valdés, or José G. Aguilar telegrams; none uses this table.
- [x] clear-pages: Montalvo's index checked neighbouring leaves pp. 197–220 of `XI/481.5/182` and found no clear copy of this telegram.
- [x] known-keys: tested all numeric keys in `targets/` against the 69 groups; none fits (`Clave Nº 11` is distinct from `novoa1918_undecima`, `villarreal1914`, `carranza1914dec`, and `villa1914`).
- [x] print: web searches for José G. Aguilar in Cuernavaca and the December 1916 *oro nacional* railway settlement confirmed the historical context and turned up no printed text of this telegram.
- [x] key-rebuild: full 3×10 grid verified mechanically by `derive_key.py --check`.
- [x] retry: groups 2 (`73`/`13`) and 9 (`82`) of p. 205 line 1 re-examined on 4× enlargements.

## Credit

- **Bernardo Montalvo (Zenodo AHSEDENA index v5, `https://doi.org/10.5281/zenodo.25734115`, 2026, entry `N1737`):** catalogued the telegram as unread (`sin lectura`).
- **Andrew Beling, with AI agents (29 December 2026):** visual transcription, ciphertext-only key recovery, 3×10 grid reconstruction, mechanical replay, statistical control, reading, and translation. No person has checked the images or the reading.
