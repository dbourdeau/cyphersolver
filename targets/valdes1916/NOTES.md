# valdes1916: two part-cipher telegrams in "Clave Nº 11" (Morelos / 2nd Division of the East), December 1916 – January 1917

Status: read in part (first break; Document 1 **read** under the short-text floor: 12 of 13 cipher words read, 1 hole; Document 2 **decoded, not read**: 4 of 8 cipher words exact, 40 of 40 letter-row groups exact confirming the key on a held-out telegram, 2 open word codes and 2 omitted-letter slips).

**Measured counts (`python decode.py --check`):**
- **Combined (2 telegrams):** **16 of 21 cipher words read straight from `key.tsv` (76.2%)**, 5 holes; **108 of 109 mapped letter groups exact (99.1%)** out of 111 total groups (2 unmapped singleton word codes `36`, `44`). From the images alone (without settling the single doubtful handwritten digit `73`/`13` in *no* in Document 1): **15 of 21 cipher words (71.4%)**.
- **Document 1 (`182 p. 205-206`, 6 December 1916):** **12 of 13 cipher words read (92.3%)**, 1 hole (`[l]iquidar`, slip `82` for `87`); **68 of 69 groups exact (98.6%)**. Image alone: **11 of 13 (84.6%)**, 2 holes. Under README Conventions (short-text floor: fewer than 40 cipher words and at most 2 holes), Document 1 counts as **read** under both figures.
- **Document 2 (`183 p. 61`, 26 January 1917):** **4 of 8 cipher words read straight from `key.tsv` (50.0%)**, 4 holes (`[36]`, `trei[n]ta`, `[44]`, `completamen[te]`); **40 of 40 letter-row groups exact (100.0%)**, confirming four previously grid-inferred cells (`13 = d`, `19 = g`, `70 = m`, `72 = t`). Classified as **decoded, not read** (half of its 8 cipher words have holes).

| | Telegram | Groups | Cipher words | Read | Holes | State | Texts |
|---|---|---|---|---|---|---|---|
| t1 | 6 December 1916, Maj. J. M. Valdés (Mexico City) → Lic. José G. Aguilar (Cuernavaca), `XI/481.5/182`, PDF pp. 205–206 | 69 | 13 | 12 (11 image-only) | 1 | read (short-text floor) | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [output](texts/t1_decryption.txt) |
| t2 | 26 January 1917, Gen. D. Carreón (Cuernavaca) → Lt. Col. Pedro Alcalá (Mexico City), `XI/481.5/183`, PDF p. 61 (upper telegram) | 42 | 8 | 4 | 4 | decoded, not read | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [output](texts/t2_decryption.txt) |

[Key](key.tsv) · [word by word](words.tsv) · [transcription](transcription.txt) · [sources](sources.tsv)

> **6 December 1916 (t1).** The Railways Directorate refuses to settle for railroad ties (*durmientes*) at seventy-five centavos national gold (*cvs. oro nacional*) each, saying it cannot pay more than sixty-five, and asks whether there was a special arrangement and with whom. Valdés asks Aguilar whether to settle at sixty-five, whom to approach for expenses, and requests that the relevant provisions dispatch be repeated to Gobernación.
>
> **26 January 1917 (t2).** General Carreón promises to send the muster rolls and asks Lt. Col. Alcalá to arrange with General Carlos García for `[36] thirty [44] Mauser` to be sent to him because he has it completely exhausted (`por tenerlo completamen[te] agotado`).

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/182, PDF pp. [205](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_182.pdf#page=205)–[206](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_182.pdf#page=206) (stamped folios `157`–`158`) and exp. XI/481.5/183, PDF p. [61](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_183.pdf#page=61) (upper telegram, stamped `49`/`50`), on Memórica México. Memórica serves both files as open PDFs, with no account and no order. Its terms (last updated 30 May 2024) state that each resource carries the licence set by its contributor (for AHSEDENA, "Uso educativo no comercial"), that the source must be cited, and that the material may not be used for commercial or political purposes; nothing was signed, registered or clicked to agree. The scans were read in a browser and are linked here, not copied ([sources.tsv](sources.tsv)).

- **t1 (`182 p. 205-206`):** Handwritten in ink on two *Telégrafos Federales* Forma 11 delivery sheets (no. `3`, `125 palabras`, `México D. F., 6 Dic 916`, addressed to `Lic. José G. Aguilar, Srio. de Gob.`, Cuernavaca, headed `Clave Nº 11 = Dirección Ferrocarriles`). Contains 69 hyphen-separated two-digit numbers interleaved with clear Spanish; no contemporary decipherment appears on the sheets or in the neighbouring leaves checked in the index.
- **t2 (`183 p. 61`):** Typewritten copy (upper telegram on the sheet, headed `TELEGRAMAS.- Enero 26 de 1917. Al C. Tte. Corl. Pedro Alcalá, J.D.E.M. de la 2a. D. de O. Av. Juárez 97.- México`, signed `El Gob y Comte. Mitr. Gral. D. Carreón`, marked `=Clave 11-`). Contains 42 hyphen-separated two-digit numbers in one contiguous run; no contemporary decipherment appears on the sheet or in the neighbouring leaves checked in the index.

## What was happening

In late 1916 and early 1917, Constitutionalist forces of the 2nd Division of the East (*2a. División de Oriente*, part of General Pablo González's Army Corps of the East) held Cuernavaca and parts of Morelos against Zapatista guerrillas. General Dionisio Carreón served as Constitutionalist Governor and Military Commander of Morelos in early 1917, with Lic. José G. Aguilar as *Secretario de Gobierno* in Cuernavaca and Lt. Col. Pedro Alcalá representing the 2nd Division's General Staff (*Jefe de Estado Mayor*) in Mexico City (Av. Juárez 97).

In December 1916 (t1), Carranza's *infalsificable* paper currency had collapsed to less than one centavo per peso, forcing government agencies and the Constitutionalist Railways (*Dirección de Ferrocarriles*) back onto metallic gold-peso settlement (*oro nacional*) for wages and critical supplies such as wooden railroad ties (*durmientes*) needed to repair Zapatista-damaged track. Seven weeks later (t2, 26 January 1917), Carreón urgently requests replenishment of ammunition (*trei[n]ta* and *Mauser*, i.e., .30-30 and 7 mm Mauser rifle cartridges, the two standard infantry calibres of the Mexican Revolution) because his stocks are completely exhausted.

## How the cipher works

"Clave Nº 11" is a 3×10 homophonic permuted-column numerical table of the Mexican Army family seen in [villa1914](../villa1914/NOTES.md) and [carranza1914dec](../carranza1914dec/NOTES.md). It places a 24-letter Spanish alphabet (`a–j`, `l–u`, `v x y z`, omitting `ch`, `k`, `ll`, `ñ`, `w`) across three rows sharing one column order (`7, 0, 4, 3, 5, 8, 9, 6, 2, 1`):

| Row(s) | Col 7 | Col 0 | Col 4 | Col 3 | Col 5 | Col 8 | Col 9 | Col 6 | Col 2 | Col 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1x / 2x** | a | [b] | c | d | e | [f] | g | [h] | i | [j] |
| **7x / 8x** | l | m | n | o | p | q | r | s | t | u |
| **0x** | v | [x] | y | [z] | — | — | — | — | — | — |

Letters in square brackets do not occur in either telegram and are placed by the 3×10 alphabetical order (`key.tsv`, basis `grid order`). Every letter in rows 1 and 2 has two homophones differing by 10 (`1x = 2x`, `7x = 8x`); row 3 (`0x`) supplies `07 = v` (*cvs.*) and `04 = y` (*sesenta y cinco*), locked directly below `a`/`l` and `c`/`n`. Rows `3x` and `4x` carry word codes outside the letter grid: two singletons (`36` and `44`) appear in t2 and stay open without a second witness.

**Worked line (t2, `80-27-71-76-15-79-85-83-79-82-25-84-15-79-77-83`):**
`80`=m, `27`=a, `71`=u, `76`=s, `15`=e, `79`=r (`mauser`); `85`=p, `83`=o, `79`=r (`por`); `82`=t, `25`=e, `84`=n, `15`=e, `79`=r, `77`=l, `83`=o (`tenerlo`). Notice how both tens rows alternate freely on the same letter (`15`/`25 = e`, `73`/`83 = o`, `77`/`87 = l`, `17`/`27 = a`).

## How the reading was made

1. **Transcription (`transcription.txt`):** Document 1 (69 groups) was visually transcribed from 4× enlargements of the Memórica scans (pp. 205–206) before decoding; Document 2 (42 groups) was visually transcribed from 3× and 4× contrast-enhanced crops of p. 61.
2. **Ciphertext-only recovery on t1:** Plotting the 28 distinct codes of t1 on a 10×10 grid showed paired tens-rows (`1x = 2x`, `7x = 8x`) plus `0x` (`04`, `07`). Collapsing by units digit raised the index of coincidence to `0.0648` across 16 symbols. Bijective Spanish 5-gram simulated annealing recovered *oro nacional*, *pagarlos*, and *liquido a*, exposing the exact 3×10 column order (`7, 0, 4, 3, 5, 8, 9, 6, 2, 1`), which locked `07 = v` (*cvs.*) and `04 = y` (*sesenta y cinco*).
3. **Held-out confirmation on t2:** Applying the frozen 3×10 grid from t1 unchanged to t2 (`=Clave 11-`, 26 January 1917) decoded all 40 letter-row groups on the first pass (`trei[n]ta`, `mauser`, `por`, `tenerlo`, `completamen[te]`, `agotado`) and directly attested four cells that had previously been inferred solely from the 3×10 grid order: `13 = d` (*agotado*), `19 = g` (*agotado*), `70 = m` (*completamen[te]*), and `72 = t` (*trei[n]ta*, *completamen[te]*, *agotado*).
4. **Verification:**
   - `python derive_key.py --check` verifies all 44 entries of `key.tsv` (32 attested across t1+t2, 12 grid-inferred; `36` and `44` open).
   - `python decode.py --check` verifies `texts/t1_*`, `texts/t2_*`, `validation.tsv`, and `words.tsv` (16/21 cipher words read = 76.2%; 15/21 = 71.4% from image alone).
   - `python docs/_replay.py valdes1916 --check` reproduces both readings with 0.0% unmarked differences (108/109 mapped letter units exact = 99.1%, 1 marked slip, 2 open word codes).
   - `python control.py` (5,000 random permutations on `es-modern` 4-gram LM):
     - **Combined straight-read words (t1 + t2, 84 tokens, 31 types):** real `-2.095788` vs null mean `-5.409541` (`sd 0.521240`, max `-3.427034`, `z = 6.36`, 0/5,000 exceedances, `p = 0.000200`).
     - **Held-out t2 (all 40 letter-row tokens, 22 types):** real `-2.087207` vs null mean `-4.923086` (`sd 0.583103`, max `-2.765358`, `z = 4.86`, 0/5,000 exceedances, `p = 0.000200`).
     - **Held-out t2 (4 straight-read words, 23 tokens, 16 types):** real `-1.570119` vs null mean `-3.806551` (`sd 0.691834`, max `-1.582014`, `z = 3.23`, 0/5,000 exceedances, `p = 0.000200`).
   - `python docs/_validate.py valdes1916`: 84 read tokens (72 scored 4-gram letters across 4 contiguous runs), score `-2.445`, polyphony `0.0`; verdict `too short` (below the 80-letter floor of `_validate.py`).

## Transcription doubts

- **t1, p. 205 line 1, group 2 (`84 [73/13] 88 81`):** the first digit lacks the crossbar seen on most other `7`s on the sheet, so on shape alone it allows `73` (a `7` with a small top hook) or `13` (a `1`). The 3×10 grid maps `73 = o` and `13 = d` (the latter independently confirmed in t2 *agotado*): only `73` gives Spanish (*no quiere* vs *nd quiere*). In review (29 Dec 2026) the first digit looked on an enlargement like a narrow `8` with a small closed loop: `83` is also `o` in the table, so the word is *no* whether the number is `73` or `83`. Counted as read under the context rule; image-alone counts (`11/13` for t1, `15/21` combined) are reported beside the main figures (`12/13`, `16/21`) - read: 73 (or 83; both are o); checked: image, decode
- **t1, p. 205 line 1, group 9 (`82` in `[l]iquidar`):** checked on a 4× enlargement; clearly `82` (`t`), a clerk/telegraph slip for `87` (`l`, same tens-row `8x`) - read: 82; checked: image, decode
- **t2, p. 61 (`36`, `44`, `74-17`):** checked on 3× and 4× contrast-enhanced crops. `36` has an unmistakable open-left `3`, `44` is clearly two `4`s, `72-79-15-12-82-17` omits `n` (`74`/`84`), and `74-17` (`completamen agotado`) omits `te` (`72`/`82`, `15`/`25`). All four are genuine on the typed copy - read: 36, 44, 74-17, as typed; checked: image, decode

## Remaining gaps

- **`[l]iquidar` (t1, `82 22 88 71 12 23 27 89` → `tiquidar`)** - blocker: no-key-material; one-digit slip on the only surviving copy (`82 = t` for `87 = l`, same tens-row `8x`; cf. `87 12 88 81 22 23 83 = liquido` on pp. 205–206).
- **`[36]` and `[44]` (t2)** - blocker: no-key-material; singleton codes outside the letter rows (`3x`, `4x`) with no second witness or surviving code list. Masculine singular agreement (*se me mande ... por tenerlo ... agotado*) points to a singular noun such as *parque* ("ammunition") for `36`, and *y* (.30-30 and Mauser) or *mil* for `44`.
- **`trei[n]ta` and `completamen[te]` (t2)** - blocker: no-key-material; typist omissions on the only surviving copy (`treita` missing `n`, `completamen` missing `te`).

## Escalation

- [x] siblings: searched the repository and the 2026 AHSEDENA telegram index (Montalvo v5) for other "Clave Nº 11" / "Clave 11" telegrams; found t2 (`XI/481.5/183`, p. 61) and added it here; other pages checked, nothing further in this key.
- [x] clear-pages: neighbouring leaves in both volumes (`XI/481.5/182` pp. 197–220 and `XI/481.5/183` pp. 49–85) were checked in Montalvo's index with no clear copy found.
- [x] known-keys: tested all numeric keys in `targets/` against both telegrams; none fits.
- [x] print: searched online for Valdés, José G. Aguilar, Dionisio Carreón, and Pedro Alcalá in Morelos (December 1916 – January 1917); confirmed the historical context and found no printed text of either telegram.
- [x] key-rebuild: full 3×10 grid verified mechanically by `derive_key.py --check` across both documents.
- [x] retry: all doubtful groups in t1 and t2 re-examined on 3×–4× enlargements.

## Credit

- **Bernardo Montalvo (Zenodo AHSEDENA index v5, 2026, entries `N1737` and `N1748`):** catalogued both telegrams as unread (`sin lectura`).
- **Andrew Beling, with AI agents (29 December 2026):** visual transcription of both telegrams, ciphertext-only key recovery on t1, held-out confirmation and 4-cell attestation on t2, 3×10 grid reconstruction, mechanical replay, permutation controls, readings, and translations. No person has checked the images or the readings.
