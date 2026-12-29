# servin1923/box18_beling: bare two-page Clave E cipher report (DCXXI.18.1827.2)

Status: **read** (55 of 55 cipher words / 56 of 56 cipher segments clean, **100.0%**; 213 tokens; `docs/_validate.py` verdict: **pass**, z = 7.7 random keys, z = 11.5 shuffled refit; **bare ciphertext** with zero period glosses on either page). Image-only count matches the main count: 100.0% (0 doubtful signs). An addition to [servin1923](../NOTES.md) placed in its own subfolder without modifying earlier files.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.18.1827.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/18/1827/2/DCXXI.18.1827.2.0001.jpg) (2 handwritten pencil pages numbered `1.-` and `2.-`, filed in the undated section of Box 18).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.18.1827.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/18/1827/2/DCXXI.18.1827.2.0001.jpg) | undated [1926] | unsigned -> Félix Díaz circle | 213 | 56 of 56 segments (100.0%) | read |

## How the cipher works

This two-page handwritten note uses the unmodified **Clave E** homophonic syllabary/alphabet table of [servin1923](../NOTES.md) (`10 = la`, `12 = de`, `13 = que`, `15 = no`, `16 = por`, `18 = un`, `19 = con`, `22 = y`, `90 = ma`, `91 = me`, `92 = mi`, `93 = lo`, single letters `24..79`). Four clear words and three underlined clear numbers (`300`, `80`, `teniendo`, `de` inside `fe-de-rales`, `les`, `80`, and closing `Recibí cartas y espero.`) stand unenciphered in the prose.

**Worked line (p. 1, line 1):**

```
10  27 38 28 55 90   15 28 55 66 35 44
la   u  l  t  i ma   no  t  i  c  i  a
```

That reads: *La última noticia* ("The latest news").

## What was happening

In late 1926 (compare [laredo1926](../../laredo1926/NOTES.md), November 1926, which likewise reports 600 horsemen under General Gallegos in the Cristero/Felicista rising), an unnamed correspondent sends an entirely enciphered two-page pencil report from Mexico: according to arriving travellers and letters (rather than the government-controlled press), rebel forces under **General Gallegos** entered **San Miguel de Allende** (Guanajuato), seizing over 300 head of cattle and 80 horses and clashing with federal troops on whom they inflicted over 80 casualties.

## Prior work

- **1926:** None. Both pages are completely bare of period glosses or decipherments.
- **Repository check (29 December 2026):** Checked upstream `targets/`, `catalogue.json`, `research/leads.json`, and `research/hunt_2026-12-23/`. `DCXXI.18.1827.2` does not appear anywhere upstream. The Clave E table itself is credited to [servin1923](../NOTES.md) (Daniel Bourdeau and Brice Dudout). Roberto Narváez's 2019 book and HCPortal were not checked.

## What was checked

All 213 two-digit groups across both pencil pages (including the top-right groups beneath the CEHM watermark stamp, checked on zoomed corner crops) were transcribed directly from the CEHM-Carso scans. `decode.py --check`, `docs/_replay.py servin1923/box18_beling --check`, and `docs/_validate.py servin1923/box18_beling` all pass cleanly. No person has checked the scans or reading.

## Transcription doubts

- Page 1, end of line 5, under the watermark: the sheet has `14` (*si*), with `15` (*no*) at the start of line 6: *sino*. The first copy had `26 55` (*s*, *i*) there. Corrected on 29 December 2026 in the review of PR #4977 (AI agent); the word does not change. Page 1 was compared with the scan in that review, page 2 was not.
- The other digits are legible on zoomed crops. Note that in p. 2 line 7 the writer left the middle syllable `de` of *federales* in clear script between `42-41` (`fe`) and `49-44-38-41-76` (`rales`), and in p. 1 line 1 inserted `55` above the line between `28` and `90` (*última*). Image-only count matches main count: 100.0%.

## Remaining gaps

- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: applies the published Clave E table of `targets/servin1923` without modifying any upstream file
- [x] clear-pages: both pages opened (`0001.jpg`, `0002.jpg`; `0003.jpg` returns 404); no glosses or clear copy
- [x] known-keys: matches `servin1923/key.tsv` unchanged (100.0%)
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/`; Narváez 2019 and HCPortal not checked
- [n/a] key-rebuild: known key applied unchanged
- [x] retry: top-right stamp zones verified on dedicated zoomed crops
- [n/a] physical: public scans are crisp and fully legible

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
