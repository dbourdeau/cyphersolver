# carlos1924/beling: DCXXI.11.1070.1 (4 December 1924) — closing open key gap 46 = y and adding 59 = c, 98 = h

Status: **already solved** (deciphered in 1924 in the left margin; 19 of 20 cipher words clean, **95.0%**; 86 tokens, 40 distinct signs). Image-only count matches the main count: 19 of 20 cipher words (0 doubtful signs). An addition to [carlos1924](../NOTES.md) placed in its own subfolder without modifying Brice Dudout's files.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.11.1070.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/11/1070/1/DCXXI.11.1070.1.0002.jpg) (3 pages; page 1 is wholly clear text, which is why earlier Box 11–17 page-1 screens missed the 7 cipher runs on pages 2 and 3).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.11.1070.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/11/1070/1/DCXXI.11.1070.1.0002.jpg) | 4 December 1924 | Carlos [Charles Moneglia] -> Félix Díaz | 86 | 19 of 20 (95.0%) | already solved |

## How the cipher works and what this letter adds

This letter uses the exact homophonic number table of [carlos1924](../NOTES.md) (where the last digit groups homophones of the same letter) and **settles three key values missing from `../key.tsv`**:

- **`46 = y`** — closes the open gap listed in [carlos1924/NOTES.md](../NOTES.md) (`46 (11.1098.2) - blocker: no-key-material; one occurrence; y by the sense`). In `DCXXI.11.1070.1` p. 3, `79-26-17-94-59-76-14-34-67-37-46` decodes *Lord Coudray* (margin gloss: *Lord Caudry*), directly confirming `46 = y` (joining `16 = y`).
- **`59 = c`** — new homophone of `c` in the `*9` column alongside `39 = c` and `99 = c`, attested twice (*a la casa Pearson* on p. 2 and *Lord Coudray* on p. 3).
- **`98 = h`** — new homophone of `h` in the `*8` column alongside `38 = h` and `58 = h` (*ha [he]cho*, p. 2).

**Worked line (R04, p. 3):**

```
79-26-17-94  59-76-14-34-67-37-46
 l  o  r  d   c  o  u  d  r  a  y
```

That reads: *Lord Coudray* (Lord Cowdray / Weetman Pearson, 1st Viscount Cowdray, in London).

## What was happening

Writing on 4 December 1924, Carlos (Charles Moneglia) reports that British backers have stored large quantities of arms in Belize from three ships and await only Félix Díaz's acquiescence to the proposals made through London friends including Lord Cowdray. He urges Díaz to show flexibility toward Britain ("la abuela") amid diplomatic tensions between the Calles/Sonora government and London, and reports that Colonel Gálvez has departed to brief the Generals of the South.

## Prior work

- **1924 margin notes:** Contemporary pencil notes stand in the left margin beside all cipher blocks on pages 2 and 3 (*a la Casa / Pearson*, *aquiescencia / a las proposiciones que le ... hecho*, *Lord Caudry*, *Crnl. Galvez / del Sur*). Accordingly, this document is classified `already solved`.
- **Brice Dudout (25–26 December 2026):** Recovered and validated the `carlos1924` homophonic table across eight other letters (`targets/carlos1924`), leaving `46` as an open gap (`y` by sense in `11.1098.2`).
- **This addition (29 December 2026):** Supplies `DCXXI.11.1070.1` (missed by page-1 sweeps because page 1 is wholly clear), confirms `46 = y`, and adds `59 = c` and `98 = h`. Roberto Narváez's 2019 book and HCPortal were not checked.

## What was checked

All 7 cipher runs (86 tokens, 40 distinct signs) on pages 2 and 3 were transcribed directly from compact JPEG crops (and page 1 verified clear text). `decode.py --check`, `docs/_replay.py carlos1924/beling --check` (86/86 units exact), and `docs/_validate.py carlos1924/beling` all run cleanly. No person has checked the scans or reading.

## Transcription doubts

- None: every digit of all 86 tokens is crisp on the typed pages 2 and 3. Image-only count matches main count: 19 of 20 words (95.0%).

## Remaining gaps

- `98-95-38-86` (R03, p. 2) — blocker: `no-key-material` (clear on the scan; decodes `heho`, typist omitted `c` in *hecho*).
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: extends `targets/carlos1924` without modifying any of its files
- [x] clear-pages: all 3 pages inspected; 1924 pencil margin notes recorded honestly
- [x] known-keys: applies `carlos1924/key.tsv` and resolves `46 = y`, `59 = c`, `98 = h`
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/`; Narváez 2019 and HCPortal not checked
- [x] key-rebuild: every observed sign in `DCXXI.11.1070.1` is in `key.tsv`
- [x] retry: every run verified directly against enlarged JPEG crops of pages 2 and 3
- [n/a] physical: public scans are crisp and legible

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
