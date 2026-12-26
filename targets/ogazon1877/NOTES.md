# ogazon1877: Minister of War Pedro Ogazón to General Francisco Tolentino (Tepic), 9 July 1877 (catalogues 11497 and 11498) [decoded, not read; key proposed, not validated]

**State: decoded, not read; key proposed, not validated.** This is a transcription and partial key-recovery contribution modeled on [`patino1878`](../patino1878/NOTES.md). Two telegrams of 9 July 1877 (catalogues **#11497** and **#11498**) are transcribed directly from full-resolution scans of AHSEDENA `exp. XI/481.4/11826` alongside Tolentino's 14 July 1877 reply witness (PDF p. 109), which bears contemporary pencil glosses. No contemporary decipherment is filed for #11497 or #11498, and no unverified word code is filled in: all 23 word-number tokens on p. 107 and all 7 on p. 108 remain marked `[NNNN]`.

## Key findings

1. **Exact reverse-syllable identity with [`trevino1878b`](../trevino1878b/NOTES.md) (`trevino_idx = 303 - ogazon_idx`).**
   - **14 exact collisions** with `trevino1878b/key.tsv` (`20:ar, 42:ci, 48:d, 50:de, 72:er, 132:ja, 151:lo, 167:n, 175:o, 202:pa, 203:pe, 215:r, 217:re, 223:s`), **0 mismatches**.
   - **7 interpolated slots** all fall inside the exact alphabetical bounds of `trevino1878b` (`15:[al]`, `33:[bl]`, `113:[ig]`, `115:[ij]`, `168:[na]`, `224:[sa]`, `270:[ve]`). Note `50 = de` is **double-confirmed** by both the 1877 pencil gloss on p. 109 and `303 - 50 = 253:de` in `trevino1878b`.
   - Together they read **6 of 7 syllable runs** across pp. 107–109:
     - p. 107: `202, 33, 175` → **`Pablo`**; `203, 217, 223` → **`Peres`** (*Pérez*); `224, 167` → **`San`**; `113, 168, 42, 175` → **`Ignacio`** (**San Ignacio, Sinaloa**, matching the Culiacán dispatch answered on p. 106).
     - p. 108: `15, 115, 72, 20, 151, 223` → **`alijerarlos`** (19th-century spelling of *aligerarlos*; `113 = ig` < `115 = ij` preserves alphabetical order).
     - p. 109: `270, 215, 50` → **`Verde`**, after `2389` (*comandante*).
   - **Independent archival confirmation of `Verde`:** *Archivo del General Porfirio Díaz* (UNAM, letter from Tepic to Mexico City, 8 June 1877) names First Lieutenant **Juan B. Verde**, commander of the national war steamers in the Pacific (San Blas), praising his *"muy buenos servicios e intachable comportamiento"* — an exact match to Tolentino's praise on p. 109 (*comandante Verde ... diariamente da pruebas [de] energía y lealtad*).

2. **Word-number band (`ogazon ≈ 0.9350 × trevino + 1224.2`, `R² = 0.99990`).**
   - Fit on the 6 contemporary pencil glosses of p. 109 against estimated `trevino1878b` alphabetical positions (`comandante` 2389 / ~1260, `embarcar` 3349 / ~2250, `energía` 3399 / ~2320, `lealtad` 4581 / ~3610, `pruebas` 5872 / ~4960, `reclutas` 6024 / ~5140; residuals −18 to +21).
   - Shared grammatical markers across the 1877–1878 War Ministry codebook family: superscript `^c` (`centavos`) verb endings (`3^c` pres. 3sg, `15^c` pret. 3sg `-ó`, `43^c` subj. 3sg, `85^c` part. `-do`; plus unattested `38^c` on p. 108) and `qq` / `q^q` / `q^s q^s` (`quintales`) plural `-s`.

## Documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11826`, on Memórica México ([PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11826.pdf), 349 pp., 96,042,640 bytes; extracted pp. 105–112 and sample pages via HTTP Range requests). No images or crops are committed to the repository.

| id | Catalogue | PDF p. | Date | Route | Numeric tokens (`--measure --digits`) | Word tokens (verified) | Syllable tokens (decoded) | Verb `^c` (in key) | `qq` plural |
|---|---|---|---|---|---:|---:|---:|---:|---:|
| `p107` | #11497 | 107 | 9 Jul 1877 | Pedro Ogazón → Gral. Francisco Tolentino (Tepic) | 40 | 23 (**0**) | 12 (**12**) | 5 (**5**) | 6 |
| `p108` | #11498 | 108 | 9 Jul 1877 | Pedro Ogazón → Gral. Francisco Tolentino (Tepic) | 19 | 7 (**0**) | 11 (**9**) | 1 (**0**) | 2 |
| `p109` | witness | 109 | 14 Jul 1877 | Gral. Francisco Tolentino (Tepic via León) → Minister of War | 9 | 6 (**6**) | 3 (**3**) | 0 (**0**) | 1 |

Measured via `python docs/_check_profile.py --measure <file> --digits` and `python targets/ogazon1877/decode.py --check`.

Note on **p. 109 vs p. 108**: PDF p. 109 has **0 exact word-number overlaps** with p. 107 or p. 108. Its `3,349` (pencilled *Empatar*; context *reclutas / vapores* and alphabetical position 50 below `3399 energía` suggest *embarcar*) differs by 2,000 from `5,349` on p. 108 (`el 5,349 de los 7,207 q^s q^s`). Whether `5,349` is a separate word or a `3↔5` encoding/copy slip cannot be settled without the codebook.

## Surrounding context in `exp. XI/481.4/11826`

- **p. 104 (30 June 1877):** Tolentino telegraphs that he received a cipher message of 29 June and lacked a key (*"repítaseme con la que tengo con Sr Presidente"*); Ogazón replies on 1 July that he will repeat it the next day.
- **p. 105 (2 July 1877):** Ogazón writes that the opportunity for the 28 June cipher message had passed (*"A la llegada de Hurtado, impóngase de clave"*).
- **p. 106 (9 July 1877):** Ogazón answers Col. Francisco Cañedo (Culiacán, Sinaloa) on the exact same day as #11497/#11498: *"ya se libran al Gral Tolentino las órdenes correspondientes para la persecución y castigo de las personas á que U se refiere."*
- **p. 114 (1 August 1877, clear):** Tolentino reports anchoring at San Blas on the steamer *México* with the remainder of the 11th Battalion.

## Unedited decode (`decode.py --check`)

Running `python targets/ogazon1877/decode.py --check` verifies byte-for-byte agreement with `decryption_p107.txt`, `decryption_p108.txt`, and `decryption_p109.txt`.

Counts of strictly verified numeric tokens in `key.tsv` (excluding `qq`):
- **`p107` (#11497):** 17 of 40 numeric tokens (42.5%): 0/23 word numbers, 12/12 syllables (`Pablo`, `Peres`, `San`, `Ignacio`), 5/5 verb endings (`3^c`, `15^c`, `43^c`, `85^c ×2`), plus 6 `qq` plural markers.
- **`p108` (#11498):** 9 of 19 numeric tokens (47.4%): 0/7 word numbers, 9/11 syllables (`alijerarlos` plus `ja`, `n`, `d` in the unread run `132. 167. 48. 187. 43.`), 0/1 verb ending (`38^c` unattested in siblings), plus 2 `qq` plural markers.
- **`p109` (witness):** 9 of 9 numeric tokens (100.0%): 6/6 pencil-glossed words (`comandante`, `Empatar`, `energía`, `lealtad`, `pruebas`, `reclutas`) and 3/3 syllables (`Verde`), plus 1 split `q^s q^s` marker.

Overall across the two catalogued target telegrams (`p107` + `p108`): **26 of 59 numeric tokens (44.1%)** have entries in `key.tsv` (including 7 probable interpolated syllables and 1 probable ending `43^c`). Because **0 of 30 word-number tokens** on #11497/#11498 are verified, no sentence reading is produced and `outcome.class` is **`"not read"`**.

## Speculative alphabetical-neighborhood hypotheses (NOT in `key.tsv`)

Using the linear word-band fit `ogazon ≈ 0.9350 × trevino + 1224.2` only as a diagnostic (never treated as verified decodes), the following Spanish words match both context and approximate `trevino1878b` position:
- `6833` (p. 107, `Por [6833] me`) — est. `trevino ~5999` (`suplicar..todo`): possibly *telégrafo*.
- `2774` (p. 107, `me [2774, 3^c]`) — est. `trevino ~1658` (`coronel..decímetro`): possibly *dice*.
- `3969` / `3971` (p. 107, `el [3969] de 326` / `al [3971] en San Ignacio`) — est. `trevino ~2936–2938` (`gente..guerrero`): possibly *gobernador* / *gobierno*.
- `3915` (p. 107, `con [3915 qq]` / `con las [3915 qq]`) — est. `trevino ~2878` (`fondo..gente`): possibly *fuerzas*.
- `2215` (p. 107, `sean [2215, 85^c]` twice) — est. `trevino ~1060` (`ayudar..caudal`): possibly *castigados* or *capturados* (cf. p. 106 *persecución y castigo*).
- `4850` (p. 107, `con la [4850] actividad`) — est. `trevino ~3878` (`lance..mariscal`, near `3888 mas`): possibly *mayor*.
- `5268` (p. 107, `sus [5268 qq]`) — est. `trevino ~4325` (`ocupar..pagar`): possibly *órdenes*.
- `5991` (p. 107, `los [5991]`) — 33 below `6024 reclutas`: possibly *rebeldes* or *reos*.

None of these appear in `key.tsv` or `decryption_*.txt`.

## Transcription doubts

- `3,349.` (p. 109, line 2) — pencil gloss literally reads *Empatar* (`p` descender, crossed `t`) on a 4× enhanced crop; context (*reclutas ... vapores*) and position 50 below `3399 energía` suggest *embarcar*. Marked `probable` in `key.tsv`.
- `5,349.` (p. 108, line 2) — clearly `5,349` on the scan (flat top flag matching `5,028`, `5,693`, `5,516`), not `3,349` as on p. 109. Left open.
- `151.` (p. 108, line 4) — initially misread as `181`; 3× enhanced crop confirms `151`, matching `303 - 151 = 152:lo` (*alijerarlos*).
- `132. 167. 48. 187. 43.` (p. 108, lines 4–5) — digits confirmed on 3× crop; `132=ja, 167=n, 48=d` give no Spanish word after clear `no lo,`; `187` (`116`, between `on` and `o`) and `43` (`260`, between `cu` and `ci`) remain open.
- `270. 215. 50` (p. 109, line 4) — middle number confirmed as `215` (not `245`) on 4× crop; faint pencil above `270`/`215` shows overwritten/crossed-out attempts, clear `de` above `50`.

## Remaining gaps

- 23 word tokens (21 unique) on p. 107 and 7 word tokens (7 unique) on p. 108 — blocker: `no-key-material`. Requires either the printed 1877 War Ministry codebook or another Tolentino/Ogazón telegram with a decipherment slip in the `ogazon ≈ 0.935 × trevino + 1224` offset.
- `187`, `43` in `132. 167. 48. 187. 43.` and `38^c` on p. 108 — blocker: `no-key-material`.

## Escalation

- [x] `exp. XI/481.4/11826` (349 pp.): full review of pp. 98–122, sampled every 10th page across pp. 10–95 and pp. 125–345, and inspected late-1878 cipher pairs pp. 294/295, 304/305, 334/335/336 (all I. M. Escudero telegrams use a different 2-digit homophonic letter cipher, `10..99`). No other `ogazon1877`-offset telegram found.
- [x] `exp. XI/481.4/9920`: inspected pp. 16–17 (Mier y Terán, 22 Apr 1878), p. 30 (Flores, 17 May 1878), and pp. 38–39 (Flores, 29 May 1878); all use different word-number offsets.
- [x] Repository siblings on `upstream/main`: checked `trevino1878b`, `trevino1878`, `patino1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `canales1878`, `plata1879`, and metadata/NOTES of `charles1878`, `canales1879`, `trevino1879`, `enriquez1879`, `mierteran1879`, `pacheco1879`, `bandala1876`, `carrillo1876`, `escobedo1876`. Only `trevino1878b` shares the exact syllable table (reversed, `K = 303`).
- [x] Web / UNAM *Archivo del General Porfirio Díaz*: independently confirmed **Juan B. Verde** (8 June 1877 letter from Tepic); no printed plaintext of #11497 or #11498 found.

## Credit and AI disclosure

- **1877 pencil glosses (`key or decipherment used`):** contemporary War Ministry clerk (`contemporary`), AHSEDENA `exp. XI/481.4/11826`, PDF p. 109.
- **Transcription, `K = 303` reverse-syllable recovery, linear word-band check, decoder, and write-up (`transcription`, `key recovered`):** Jakub Frąckiewicz (`kubafracek`) with AI assistance (Gemini, Antigravity agent session of 26 December 2026). Single AI-assisted pass over full-resolution PDF scans and enhanced crops; no independent human palaeographic check has reviewed the scans or transcriptions yet.
- **Catalogue entries #11497 and #11498:** Daniel Bourdeau (`bourdeau`).
- **Image reuse:** No scans, PDFs, or crops are committed to git; source links point directly to Memórica México.
