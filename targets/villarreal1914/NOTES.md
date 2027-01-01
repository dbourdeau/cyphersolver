# villarreal1914: General Antonio I. Villarreal, Laredo, Texas, to Venustiano Carranza, Veracruz, 14 December 1914

Status: read in part (first break; every remaining gap is blocked from outside).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Count: 33 of 39 cipher words straight from the key (84.6%); 185 of 191 cipher groups exact (96.9%).** The remaining six words consist of four single-digit telegraph or encoding slips on the only surviving copy (*gr[a]l*, *[H]errera*, *Sán[c]hez*, *teleg[r]afiando*), one unconfirmed singleton *47* in *cor[r]eos* (probable one-digit slip for *97 = r*, or third homophone for *r* in column 7), and one unsettled singleton word code *69* between *timbres* and *documentos*. From the image alone the count is identical: every number is typed and clear. `python decode.py --check` prints the counts and checks every file.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [transcription](transcription.txt) · [key output](decryption.txt) · [sources](sources.tsv)

> **14 December 1914.** Villarreal asks Carranza in Veracruz whether General M. [Maclovio] Herrera is bringing documentary and postal stamps. He reports that General [Francisco] Murguía held a conference with Gertrudis Sánchez in Charo [Michoacán]; several of Murguía's chiefs and officers have been telegraphing their families and others have gone to Mexico City. He expects to know definitively today what is happening.

## The document

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/96, tomo 7, PDF pp. [85](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_96_7.pdf#page=85)–[86](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_96_7.pdf#page=86) (stamped folios `1582` and `1583`), on Memórica México. Memórica serves the file as an open PDF, with no account and no order. Its terms (last updated 30 May 2024) state that each resource carries the licence set by its contributor (for AHSEDENA, "Uso educativo no comercial"), that the source must be cited, and that the material may not be used for commercial or political purposes; nothing was signed, registered or clicked to agree. The scans were read in a browser and are linked here, not copied ([sources.tsv](sources.tsv)).

The telegram is typed on two delivery forms of the Compañía Telegráfica Mexicana "Via Galveston" (cable no. `359`, word count `401/210 LCR`, stamped received at Veracruz `DIC 14 1914`; sheet 2 headed `4/359`), with 191 two-digit cipher numbers (10–99) interleaved with clear Spanish (*Sírvase decirme si*, *en*, *Va-*, *de*, *esta-*, *definitivamente*, and the closing signature *Salúdolo Gral. A. I. Villarreal Salúdolo el Gob. Militar de N. L. / A. I. Villareal*). A 1914 reader in Carranza's Veracruz office added pencil checkmarks at phrase boundaries and running 10-word check tallies (`20` through `200`, matching `150 WDS` on sheet 1 and `210` total words with the signature). No clear copy or contemporary decipherment survives on the neighbouring leaves checked in the volume (pp. 83–84 and 87–88).

## What was happening

In mid-December 1914, following the rupture between Venustiano Carranza's Constitutionalists and the Convention of Aguascalientes (led militarily by Pancho Villa and Emiliano Zapata), Carranza had moved his government to Veracruz while Conventionist forces occupied Mexico City [1]. General Antonio I. Villarreal, who had presided over the Convention before siding with Carranza, served as military governor of Nuevo León and communicated with Veracruz via the Laredo, Texas–Galveston cable [1][4].

- **General Maclovio Herrera (*Gral. M. Herrera*):** Having broken with Villa and rallied to Carranza, Maclovio Herrera travelled to Veracruz in early December 1914 to meet the First Chief before returning to the northern front [2]. Because the split cut Constitutionalist states off from Mexico City's printing presses, revenue stamps (*timbres de documentos*) and postage stamps (*timbres de correos*) were in acute shortage; Villarreal asks whether Herrera is bringing a supply north [4].
- **Murguía and Gertrudis Sánchez at Charo:** General Gertrudis G. Sánchez had captured Morelia on 31 July 1914 and served as provisional governor and military commander of Michoacán; Charo lies just northeast of Morelia [3]. General Francisco Murguía's parley with Sánchez at Charo alarmed Constitutionalist observers because officers of Murguía's command were already wiring their families and travelling to Convention-held Mexico City, raising doubts over loyalties in Michoacán [4].

Sources: [1] Constitutionalist–Conventionist rupture and Carranza government in Veracruz (Nov–Dec 1914), INEHRM / UNAM Mexican Revolution chronology; [2] Maclovio Herrera's break with Villa and visit to Carranza in Veracruz (Dec 1914); [3] Gertrudis G. Sánchez, provisional governor of Michoacán (1914); [4] AHSEDENA `exp. XI/481.5/96`, tomo 7, PDF pp. 85–86 (this telegram).

## How the cipher works

The telegram uses a Mexican 3×10 homophonic permuted-column numerical table of the same broad family as [villa1914](../villa1914/NOTES.md) and [carranza1914dec](../carranza1914dec/NOTES.md), with two homophonic tens-rows per alphabetical row and one extra tens-row (`6x`) for short high-frequency words:

| Row pair | Col 5 | Col 3 | Col 1 | Col 0 | Col 9 | Col 8 | Col 6 | Col 4 | Col 2 | Col 7 |
|---|---|---|---|---|---|---|---|---|---|---|
| **2x / 7x** | a | b | c | d | e | f | g | h | i | j |
| **1x / 9x** | [k] | l | [ll] | m | n | [ñ] | o | p | [q] | r |
| **4x / 5x** | con | s | t | u | [v] | [w] | x | y | z | (open) |
| **6x** (words) | — | — | — | **que** (`60`) | *(open `69`)* | — | — | — | — | — |

Letters in square brackets do not occur in this telegram and are placed by the 3×10 alphabetical order (`key.tsv`, basis `grid order`). The tens digits `3` and `8` never appear. All 10 columns share the single permutation `5, 3, 1, 0, 9, 8, 6, 4, 2, 7`, so row `2x` equals `7x` (+50), row `1x` equals `9x` (+80), and row `4x` equals `5x` (+10). The digraph/word slot `45`/`55 = con` occupies column 5 of row 3 (both `45` in *con Gertrudis* and `55` in *conferencia* are attested), and `60 = que` sits in row `6x` (*definitivamente qué pasa*, parallel to `10`/`50 = que` in `carranza1914dec`).

One worked phrase (p. 86, closing clause `"definitivamente qué pasa"`):

| number | 60 | 14 | 25 | 53 | 75 |
|---|---|---|---|---|---|
| row / col | 6x / 0 | 1x / 4 | 2x / 5 | 5x / 3 | 7x / 5 |
| value | que | p | a | s | a |

Notice `a` alternates between `25` (row `2x`, col 5) and `75` (row `7x`, col 5) inside *pasa*, and word-code `60 = que` sits inline right before it.

## How the reading was made

1. **Transcription (`transcription.txt`):** All 191 two-digit cipher numbers and the interspersed clear Spanish were transcribed visually from the Memórica scans (pp. 85–86) on 29 December 2026 before any decoding, cross-checked against the telegrapher's 10-word check tallies (`20`–`200`, exact to the token).
2. **Structural row collapse:** Plotting the 45 distinct numbers on a 10×10 tens-by-units grid immediately exposed zero occurrences in `30–39` and `80–89` and strong column-by-column frequency and bigram-context alignment between rows `2x` and `7x` (cosine 0.924, 9 pairs), `1x` and `9x` (cosine 0.855, 5 pairs), and `4x` and `5x` (cosine 0.679, 5 pairs). Collapsing `9x → 1x`, `7x → 2x`, and `5x → 4x` reduced the 45 symbols to 26 and raised the index of coincidence from `0.0347` to `0.0623` (plain Spanish monoalphabetic range).
3. **Ciphertext-only recovery:** Bijective simulated annealing on the collapsed symbols using the repository's Spanish 5-gram language model recovered the entire plain Spanish text on the first run (`VArios jefes y oficiales de Murguía han ESTAdo teleg[r]afiando sus familias y otros han ido Ciudad de México hoy espero saber DEFINITIVAMENTE que pasa`). Inspection of the recovered letter assignments revealed the exact 3×10 alphabetical column order (`5, 3, 1, 0, 9, 8, 6, 4, 2, 7`), which independently locked the singletons `77 = j`, `52 = z`, and `56 = x`, as well as `45`/`55 = con` and `60 = que`.
4. **Verification:**
   - `python derive_key.py --check` verifies all 59 entries of `key.tsv` (43 attested in the telegram, 16 grid-inferred; `47` and `69` kept unmapped).
   - `python decode.py --check` verifies `decryption.txt`, `reading.md`, `validation.tsv`, and `words.tsv` (33 of 39 cipher words verbatim from `key.tsv`, 84.6%; 185 of 191 groups exact, 96.9%).
   - `python docs/_replay.py villarreal1914 --check` reproduces the reading with 0.0% unmarked differences (words: 33/38 exact + 5 bracket-marked + 1 open code `69`; units: 185/189 exact + 4 marked + 2 open codes `47`, `69`).
   - `python docs/_validate.py villarreal1914` (only the 33 straight-read words = 152 read tokens, 42 types, 142 scored letters, `es-modern` 4-gram model; all 6 hole words excluded as `?`): reading `-2.352` vs random keys `-6.422` (`sd 0.483`, `z = 8.4`, `p = 0.005`, `n = 200`) and shuffled-ciphertext refit `-3.028` (`sd 0.155`, max `-2.804`, `z = 4.4`, `n = 6`); **verdict: pass**.
   - `python control.py` (5,000 length-preserving random permutations on `es-modern` 4-gram LM): real `-2.127129` vs null mean `-5.817411` (`sd 0.433115`, max `-4.219838`, `z = 8.52`, 0/5,000 exceedances, `p = 0.000200`).

## Transcription doubts

- none: no doubt changes a reading. Every number on both sheets is typed and readable on enlarged crops. Four overtyped or edge-adjacent digits were re-checked on 2× enlargements: p. 85 line 1 `29` (first digit struck heavily), line 3 `17` (overstruck), line 4 `51` (second digit overstruck), and line 6 final `28` (partially behind the vertical folio stamp `1582`); each is clear and yields the exact letter required by its word. A struck-out character (`#`) on p. 85 line 5 between `53` and `77` is an operator erasure excluded by the telegrapher's own 150-word tally. All four single-digit slips (`24`, `14`, `79`, `16`) and the two unmapped singletons (`47`, `69`) are unmistakably typed as transcribed on the received delivery form.

## Remaining gaps

All six gaps are blocked from outside (`no-key-material`): only the received Veracruz delivery copy is available, and no key sheet or second telegram in this table has been found.

- **gr[a]l** (`76 17 24 93` → `grhl`) - blocker: no-key-material; one-digit slip on the received form (`24 = h` for `25 = a`, adjacent in row `2x`; cf. `26 17 75 13 = gral` in line 2–3).
- **[H]errera** (`14 29 17 97 79 17 75` → `perrera`) - blocker: no-key-material; one-digit slip on the received form (`14 = p` for `24 = h`, directly above it in column 4).
- **[?]** (`69`, between *timbres* and *documentos*) - blocker: no-key-material; unsettled singleton word code in row `6x`. The 1914 clerk's pencil checkmark sits immediately before `69`, grouping it with *documentos y correos*. Both *de* (*timbres de documentos y correos*, documentary and postal stamps) and *para* or *y* fit the syntax; a key sheet or a second telegram in this table is needed to settle it.
- **cor[r]eos** (`21 96 17 47 29 96 53` → `cor?eos`) - blocker: no-key-material; singleton `47` sits in column 7 (directly under `17`/`97 = r`) and is most likely a one-digit slip for `97 = r` (or an unconfirmed third homophone for `r` in the 30th cell of the 3×10 grid).
- **Sán[c]hez** (`53 25 19 79 24 29 52` → `sanehez`) - blocker: no-key-material; one-digit slip on the received form (`79 = e` for `71 = c`, same tens-row `7x`).
- **teleg[r]afiando** (`51 79 13 29 26 16 25 28 72 25 19 70 16` → `telegoafiando`) - blocker: no-key-material; one-digit slip on the received form (`16 = o` for `17 = r`, adjacent in row `1x`).

## Escalation

- [x] siblings: searched the repository and the 2026 AHSEDENA telegram index (Montalvo v5) for other telegrams from Villarreal, Laredo, Monterrey, Nuevo León, or December 1914; no second telegram in this key was found.
- [x] clear-pages: checked neighbouring leaves in `XI/481.5/96, tomo 7` (PDF pp. 83–84 and 87–88); no clear copy or contemporary decipherment is filed with this telegram.
- [x] known-keys: tested all numeric keys in `targets/` against the 191 groups; none fits (this table is distinct from `carranza1914dec`, `villa1914`, `villarreal1895`, `villarreal1920`, and the four-row tables of `carranza1915` and `ahsedena1914`).
- [x] print: web searches for Villarreal, Maclovio Herrera, Murguía, Gertrudis Sánchez, and Charo in December 1914 confirmed the historical actors and setting and turned up no printed text of this telegram.
- [x] key-rebuild: full 3×10 grid verified mechanically by `derive_key.py --check`; singletons `47` and `69` left unmapped rather than guessed.
- [x] retry: every slip and overtyped digit re-examined on 2× enlargements; all four slips and both singletons are clearly typed as transcribed on the delivery form.

## Credit

- **Carranza's office, Veracruz (December 1914):** pencil checkmarks and running 10-word check counts on the received form (no contemporary decipherment sheet survives in the file).
- **Bernardo Montalvo (Zenodo AHSEDENA index v5, `https://doi.org/10.5281/zenodo.25734115`, 2026, entry `N1299`):** catalogued the telegram as unread (`sin lectura`) and noted that it was not one of the known four-alphabet tables.
- **Andrew Beling, with AI agents (29 December 2026):** visual transcription, ciphertext-only key recovery, 3×10 grid reconstruction, mechanical replay, statistical validation, reading, and translation. No person has checked the images or the reading.
