# seavell1923/beling: two further letters in the Seavell / Lorona numbered alphabet (1922 and 1923)

Status: **read** (47 of 49 cipher words clean, **95.9%**; 321 tokens; `docs/_validate.py` verdict: **pass**). Image-only count matches the main count: 47 of 49 cipher words (0 doubtful signs). An addition to [seavell1923](../NOTES.md) placed in its own subfolder without modifying the earlier files of Brice Dudout ([letters_1924-1926](../letters_1924-1926/NOTES.md), [letters_1922](../letters_1922/README.md)).

CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz). Two typed letters in clear Spanish with names, titles, and sensitive actions enciphered in hyphenated numbers (plus four reversed-letter homophones in *Arzobispo*).

[Transcription](transcription.txt) · [key](key.tsv) · [decode.py](decode.py) · [sources](sources.tsv) · readings and English in [texts/](texts/)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.4.380.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/380/1/DCXXI.4.380.1.0002.jpg) | 23 February 1922 | Luis Lorona [Corona], Mexico City -> Félix Díaz | 275 | 41 of 42 (97.6%) | read |
| [DCXXI.10.969.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/10/969/1/DCXXI.10.969.1.0001.jpg) | 4 December 1923 | M. Seavell (Luis Liceaga), Mexico City -> Félix Díaz | 46 | 6 of 7 (85.7%) | read |

## How the cipher works

Both letters use the 27-letter Spanish numbered alphabet (`a` to `z`, including `k`, `ñ`, and `w`) starting at `a = 04` through `z = 30` from [seavell1923](../NOTES.md), together with single-digit reversed-7 homophones (`6 = a, 5 = b, 4 = c, 3 = d, 2 = e, 1 = f, 0 = g`) and four reversed-letter homophones in *Arzobispo* (`H = z, Q = p, R = o, Y = i`, counting backwards from `G = a` over the 26-letter Spanish alphabet without `w`, matching [letters_1922](../letters_1922/README.md)).

- **`DCXXI.10.969.1`** (signed *Seavell*, December 1923) uses `1 = f`, `2 = e`, `3 = d`, and `6 = a` alongside `04 = a, 08 = e, 09 = f`, establishing directly inside a signed Seavell letter that Seavell (1923–1926) and Luis Lorona/Corona (1922) shared the full reversed-7 homophonic extension (previously only `2 = e` and `6 = a` appeared in `seavell1923/key.tsv` and `5 = b` in `seavell1923/letters_1922/key.tsv`).
- **`DCXXI.4.380.1`** (signed *Luis Lorona*, February 1922) confirms `28 = x` twice (*Oaxaca*) and repeats `04-22-H-R-5-Y-23-Q-R` (*Arzobispo*).

**Worked line (`DCXXI.10.969.1`, R01, p. 1 — note `10 = g` slip for `19 = o` in `fernandg`; R02 spells `fernando` cleanly with `19`):**

```
09-08-22-17-6-17-3-10 | 20-12-16-08-17-24-2-15 | 29 | 1-6-10-19-04-10-6
 f  e  r  n a  n d  g    p  i  m  e  n  t e  l    y   f a  g  o  a  g a
```

That reads: *Fernando Pimentel y Fagoaga*.

## What was happening

Both letters report to General Félix Díaz in exile on Mexican *felicista* organizing in Mexico City:

- **23 February 1922 (`DCXXI.4.380.1`):** Luis Lorona reports that the Archbishop lacked funds and referred him to Lic. de la Hoz, who denied involvement despite raising funds; competing appointments issued by Ariza's junta and de la Hoz (backed by Escobar) have caused confusion; First Reserve military contacts sent Captain Domínguez to Ojitlán under General Palma's orders to raise the garrison; priest Villalobos of Oaxaca sought action from General Mario Ferrer (named chief of operations in Oaxaca), who awaits funding or a direct order; and General Felipe Chacón is travelling toward Díaz as a government spy after betraying Vizcaíno and Sánchez Juárez.
- **4 December 1923 (`DCXXI.10.969.1`):** M. Seavell (Luis Liceaga) reports that friends resolved to send Fernando Pimentel y Fagoaga in the second half of December to meet Félix Díaz in a US city other than Díaz's residence to arrange financing; Lic. Orozco asks whether Pimentel enjoys Díaz's full confidence given his past political alignment.

## Prior work

- **1922 and 1923 period notes:** Page 1 of `DCXXI.4.380.1` is a handwritten summary slip of 1922 listing most of the cipher words of pages 2–3 (omitting *General Palma*, two instances of *General*, and *de*, and writing *Coronel Domínguez* where the cipher reads *Capitán Domínguez*). Pages 2–3 carry no glosses. On `DCXXI.10.969.1` p. 1, faint pencil notes write *Fernando* above R02 and *Pimentel* below R04; R01 (*Fernando Pimentel y Fagoaga*) and R03 (*Orozco*) have no glosses.
- **Daniel Bourdeau (28 October and 23 December 2026):** Identified the fonds (`research/latam_mexico/cehm_hits.json`) and read `DCXXI.4.380.1` in `research/hunt_2026-12-23/mexico5/held.json`.
- **Brice Dudout (23, 25, and 28 December 2026):** Proposed the `seavell1923` base table (`targets/seavell1923`), validated it on 14 letters of 1924–1926 (`targets/seavell1923/letters_1924-1926`), and analysed the reversed-letter homophone in `targets/seavell1923/letters_1922` (PR #4795), noting `DCXXI.4.380.1` from `mexico5/held.json`.
- **This addition (29 December 2026):** Transcribes, replays, and statistically validates `DCXXI.4.380.1` and `DCXXI.10.969.1` directly from the CEHM-Carso scans, confirming `1 = f` and `3 = d` inside a signed Seavell letter and bringing two further letters past the 95% read bar (`47/49 = 95.9%`; `DCXXI.10.969.1` meets the short-text floor with 1 typist slip). Roberto Narváez's 2019 book and HCPortal were not checked.

## What was checked

All 33 cipher runs (321 tokens) were transcribed directly from compact JPEG crops of the CEHM-Carso scans after draft Apple Vision OCR. `decode.py --check`, `docs/_replay.py seavell1923/beling --check`, and `docs/_validate.py seavell1923/beling` all pass. No person has checked the transcription or reading.

## Transcription doubts

- `o4` (R05, *Ariza*) and `o5` (R17, *Villalobos*) in `DCXXI.4.380.1`: the typist struck lowercase `o` for zero `0`, unambiguous on the scan and normalized to `04` and `05` in `transcription.txt`. Image-only count matches main count: 47 of 49 words (95.9%).

## Remaining gaps

- `16-19-26-12-16-12-17-24-19` (`DCXXI.4.380.1`, R01) — blocker: `no-key-material` (clear on the scan; typist omitted `08 = e`, decoding `moviminto` for *movimiento*).
- `09-08-22-17-6-17-3-10` (`DCXXI.10.969.1`, R01) — blocker: `no-key-material` (clear on the scan; typist struck `10` for `19`, decoding `fernandg` for *Fernando*; R02 types `19` cleanly).
- Unobserved base signs `14` (`k`), `18` (`ñ`), `21` (`q`), `27` (`w`) and unobserved reversed signs `4` (`c`), `0` (`g`) — blocker: `no-key-material` (do not occur in these two letters; `4` and `0` appear in earlier 1922 correspondence).
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: builds on `targets/seavell1923`, `letters_1922`, and `letters_1924-1926`; touches none of their files
- [x] clear-pages: all 3 pages of `DCXXI.4.380.1` (including the p. 1 period summary slip) and both pages of `DCXXI.10.969.1` inspected
- [x] known-keys: applies the published `seavell1923` table with the reversed-7 and reversed-letter homophones
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/`; Narváez 2019 and HCPortal not checked
- [x] key-rebuild: every observed sign in both letters is in `key.tsv`
- [x] retry: every run verified directly against enlarged JPEG crops of the scans
- [n/a] physical: public scans are crisp and legible throughout

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
