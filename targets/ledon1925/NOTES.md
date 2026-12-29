# ledon1925: Ignacio Ledón to Félix Díaz, 17 April 1925 (CEHM-Carso DCXXI.11.1113.2)

Status: **read** under the short-text floor (Daniel Bourdeau, 29 December 2026: fewer than 40 cipher words, one hole; 11 of 12 cipher words clean, **91.7%**; 59 tokens, 29 two-digit signs collapsing into 18 three-block grid cells; **first break** — bare ciphertext with no period glosses anywhere on the three pages). Image-only count matches the main count: 11 of 12 cipher words (0 doubtful signs).

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.11.1113.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/11/1113/2/DCXXI.11.1113.2.0002.jpg) (3 pages; page 1 is wholly clear text and all 6 cipher runs sit on pages 2 and 3).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv) · [control](verify_key.py)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.11.1113.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/11/1113/2/DCXXI.11.1113.2.0002.jpg) | 17 April 1925 | Ignacio Ledón -> P. H. Rodríguez [Félix Díaz], New Orleans | 59 | 11 of 12 (91.7%) | read (short-text floor) |

## How the cipher works

Ignacio Ledón uses a **3-block homophonic number grid** (`{1,2,3}` = Block 1, `{4,5,6}` = Block 2, `{7,8,9}` = Block 3; units digit `0..9` = column). Each cell holds one plaintext letter, giving up to three homophones per letter whose tens digits always stay within the same 3-digit block:

| Col | Block 1 (`1,2,3`) | Block 2 (`4,5,6`) | Block 3 (`7,8,9`) |
|---|---|---|---|
| `0` | **l** (`10, 20`) | **n** (`40, 50`) | — |
| `1` | — | **y** (`41`) | **d** (`71, 81, 91`) |
| `2` | **m** (`12`) | **s** (`42, 52`) | **w** (`72`) |
| `3` | — | **c** (`43`) | **e** (`73, 83, 93`) |
| `4` | — | **t** (`44`) | — |
| `5` | **a** (`15`) | — | — |
| `6` | — | **p** (`46`) | — |
| `7` | **i** (`17`) | **b** (`47`) | — |
| `8` | **r** (`18, 28, 38`) | **o** (`48, 58, 68`) | — |
| `9` | **u** (`19`) | **g** (`49`) | — |

This grid is distinct from every previously published `DCXXI` homophonic cipher (`carlos1924`, `charles1922`, `servin1923`, `felicista1922`, `mina1922`). Every multi-homophone cluster in `DCXXI.11.1113.2` obeys the exact 3-block partition with zero exceptions: `l={10,20}`, `n={40,50}`, `d={71,81,91}`, `s={42,52}`, `e={73,83,93}`, `r={18,28,38}`, `o={48,58,68}`.

**Worked line (R01, p. 2):**

```
10-48-18-71  43-58-72-81-28-15-41  73-40  20-68-50-91-38-83-42
 l  o  r  d   c  o  w  d  r  a  y   e  n   l  o  n  d  r  e  s
```

That reads: *Lord Cowdray en Londres* ("Lord Cowdray in London").

## Statistical check

Because the single letter contains 59 cipher tokens (56 scored 4-gram letters, below the 80-letter floor of `docs/_validate.py`), `docs/_validate.py` returns `too short` (`-2.281` per letter under `es-modern`). In an independent 1,000-trial random permutation test over the 18 observed `(block, unit)` grid cells (`verify_key.py`), the recovered key scores **-2.281** against a random mean of **-6.264** (`sd = 0.709`, max `-4.234`, **z = 5.62**, beating **1,000 of 1,000** random keys), and every homophonic pair/triple clusters strictly within `{1,2,3}`, `{4,5,6}`, or `{7,8,9}`.

## What was happening

Writing on 17 April 1925 to Félix Díaz (under his New Orleans cover name P. H. Rodríguez), Ignacio Ledón reports on two confidential tracks in Mexico City during the early presidency of Plutarco Elías Calles:

1. **British oil/financial negotiations:** Following up on a recent letter from Colonel Fuentes, Ledón urges Félix Díaz to approach **Lord Cowdray in London** (Weetman Pearson, 1st Viscount Cowdray, founder of the Mexican Eagle Oil Company *El Águila*) directly and send a strictly commercial, non-political commission to negotiate mutual guarantees against Calles's threatened seizures and Article 27 enforcement. (Other 1924–1925 `DCXXI` correspondence confirms the Felicistas' simultaneous outreach to Pearson/Lord Cowdray in London.)
2. **Catholic clergy contacts:** With Calles's anti-clerical campaign intensifying (a year before the Cristero War), Ledón reports that **the clergy** (*el clero*) is in grave straits, that he held an extensive meeting with **the General of the Missionaries** (*el Gral. de los Misioneros*, written `misoneros`) who promised to seek an interview with the head of the order, and that church leaders have now declared **publicly** (*públicamente*) that they will defend themselves.

## Prior work

- **1925:** None. All three pages are completely bare of period glosses or decipherments.
- **Daniel Bourdeau (28 October 2026):** The CEHM catalogue card (Archivo No. 92,640, *Carta mecanografiada en clave*) appears in `research/latam_mexico/cehm_hits.json`, so the discovery of the shelfmark is credited to him.
- **Repository check (29 December 2026):** Checked upstream `targets/`, `catalogue.json`, `research/leads.json`, and `research/hunt_2026-12-23/`. No target folder, reading, or key mentions `DCXXI.11.1113.2` or Ignacio Ledón's 3-block grid; earlier Box 11–17 page-1 screens missed the cipher because page 1 is entirely in clear text. Roberto Narváez's 2019 book and HCPortal were not checked.

## What was checked

All three pages were inspected via Apple Vision OCR and compact JPEG crops of every cipher run (and of all garbled OCR lines on page 1, confirming page 1 is wholly clear text). `decode.py --check`, `docs/_replay.py ledon1925 --check`, and `verify_key.py` all pass. No person has checked the scan or reading.

## Transcription doubts

- `4020` in R01 (p. 2) - read: 40 20 (`n`, `l`); checked: image, decode; typed without a hyphen between the two numbers, all four digits are crisp on the enlargement. Image-only count matches main count: 11 of 12 cipher words (91.7%).

## Remaining gaps

- `12-17-52-48-50-73-18-58-42` (R05, p. 3) — blocker: `no-key-material` (all 9 groups are crisp on the scan and decode `misoneros`; typist omitted one `17 = i` in *misioneros*).
- Unobserved cells of the 3×10 grid (12 of 30 cells, covering letters such as `f, h, j, k, ñ, q, v, x, z`) — blocker: `no-key-material` (do not occur in `DCXXI.11.1113.2`; the single letter has 59 tokens, below `docs/_validate.py`'s 80-letter floor).
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: checked CEHM catalogue records for Ignacio Ledón and Lord Cowdray across Fondo DCXXI; no second letter in this 3-block grid was found
- [x] clear-pages: all three pages inspected; page 1 is wholly clear and pages 2–3 carry no glosses
- [x] known-keys: tested against every `DCXXI` homophonic key (`carlos1924`, `charles1922`, `servin1923`, `felicista1922`, `mina1922`, `amaya1922`); none fits
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/`; Narváez 2019 and HCPortal not checked
- [x] key-rebuild: every observed sign in `DCXXI.11.1113.2` is mapped and verified by `decode.py` and `verify_key.py`
- [x] retry: every cipher run checked directly against enlarged JPEG crops of pages 2 and 3
- [n/a] physical: public scans are crisp and legible throughout

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
