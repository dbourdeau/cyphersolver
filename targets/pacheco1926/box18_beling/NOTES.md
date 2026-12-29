# pacheco1926/box18_beling: bare Box 18 letter to "B. Flowers" resolving the cipher signature (DCXXI.18.1832.2)

Status: **decoded, not read** (6 of 9 cipher words clean, **66.7%**; 6 of 8 body words = 75.0%; 59 cipher letters; **bare ciphertext** with only a two-word pencil start `tiene in` and undeciphered shorthand marks below the line). Image-only count equals main count: 6 of 9 clean (0 doubtful signs). An addition to [pacheco1926](../NOTES.md) placed in its own subfolder without modifying earlier files.

Mexico City, Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), [DCXXI.18.1832.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/18/1832/2/DCXXI.18.1832.2.0001.jpg) (1 typed page in blue-violet ribbon, undated [1926], filed in Box 18).

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [transcription](transcription.txt) · [decryption](decryption.txt) · [sources](sources.tsv)

| Document | Date | From, to | Tokens | Clean cipher words | State |
|---|---|---|---|---|---|
| [DCXXI.18.1832.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/18/1832/2/DCXXI.18.1832.2.0001.jpg) | undated [1926] | `EPTTNVMNTSA` (Enrique Pacheco Toledo) -> Mr. B. Flowers | 59 | 6 of 9 (66.7%) | decoded, not read |

## How the cipher works

This letter uses the unmodified eight-pair reciprocal substitution table of [pacheco1926](../NOTES.md): `A↔R`, `B↔U`, `C↔X`, `E↔M`, `G↔Z`, `I↔T`, `L↔W`, `O↔S`; all other letters stand for themselves.

**Worked line (p. 1, line 7–8):**

```
i t m n m   t n f w u m n x t r   x s n   w r   m o p s o r   e t n t o i a s   r e m a t x r n s
t i e n e   i n f l b e n c i a   c o n   l a   e s p o s a   m i n i s t r o   a m e r i c a n o
```

That reads: *tiene infl[u]encia con la esposa [del] ministro americano* ("has influence with the wife of the American minister"), with one typist slip (`u` typed instead of `b` in *influencia*, leaving `u` -> `b` instead of `b` -> `u`).

**Signature resolution:** The typed signature `EPTTNVMNTSA.` splits into the clear initials `E.P.T.` (Enrique Pacheco Toledo) followed by cipher `TNVMNTSA` -> `invenior` (*inventor* with one `T`/`I` typist slip). This resolves the uncounted handwritten signatures `Ptnvmn` (`DCXXI.13.1273.2`) and `Pitnvmn` (`DCXXI.13.1288.1`) in [pacheco1926/flowers_letters_1926](../flowers_letters_1926/NOTES.md) as abbreviated forms of `P. [T.] inven[tor]`.

**Note on upstream `DCXXI.12.1219.1`:** The 15-letter run `xinxbentryxtmtm` left unread in `flowers_letters_1926` uses the same pair table with five single-letter typist slips (`i`->`t`, `e`->`m`, `t`->`i`, `x`->`c`, `t`->`i`) for **cincuenta y siete** (referring to the *Constitución de 57*, a recurring theme in Pacheco Toledo's correspondence).

## What was happening

Writing from Mexico City (c. 1926, during U.S. Ambassador James R. Sheffield's contentious tenure in Mexico, 1924–1927), Enrique Pacheco Toledo instructs "Mr. B. Flowers" (a cover address in New Orleans used by the Félix Díaz circle) to acknowledge receipt by ordinary mail if the envelope shows no sign of tampering (secured internally with a 2-cent stamp). He asks whether Flowers is in touch with a *Sra. [drperchi]* who has influence with the wife of the American minister (Edith Tod Sheffield), and adds a postscript noting the opening that evening of a Monte Carlo–style gambling house named *Pierrot* alongside the Calles government's severe cash shortage.

## Prior work

- **1926:** Bare of period decipherments, apart from a partial two-word pencil start (`tiene in`) and an incomplete pencil scribble (`drero`) under the line, plus a short line of handwritten shorthand strokes.
- **Repository check (29 December 2026):** Checked upstream `targets/`, `catalogue.json`, `research/leads.json`, and `research/hunt_2026-12-23/`. `DCXXI.18.1832.2` does not appear anywhere upstream. The pair key is credited to [pacheco1926](../NOTES.md) (PR #3299) and [pacheco1926/flowers_letters_1926](../flowers_letters_1926/NOTES.md). Roberto Narváez's 2019 book and HCPortal were not checked.

## What was checked

All 59 cipher letters were transcribed directly from a full-page crop (`1832_2_p1.jpg`) and a 2x enlarged crop of the cipher lines (`1832_2_zoom.jpg`). `decode.py --check` and `docs/_replay.py pacheco1926/box18_beling --check` both pass cleanly (59/59 exact replay). `docs/_validate.py` reports `too short` (59 tokens < 80 minimum). The rest of Box 18 was checked and contains no further `pacheco1926` cipher letters. No person has checked the scan or reading.

## Transcription doubts

- None: every typed letter in `dapmaxht`, `itmnmtnfwumnxtrxsnwrmopsoretntoiasrematxrns`, and `EPTTNVMNTSA` is sharp and unambiguous on the 2x crop. Image-only count equals main count: **6 of 9 cipher words clean (66.7%)**.

## Remaining gaps

- `drperchi` (`dapmaxht`) — blocker: `no-key-material` (plainly typed; unconfirmed surname, likely a single-letter `a`/`r` or `a`/`m` typist slip for *Daperchi* or *De Perchi*).
- `inflbencia` (`tnfwumnxtr`) and `invenior` (`TNVMNTSA`) — blocker: `no-key-material` (two single-letter typist slips plainly visible on the scan: `u` for `b`, `T` for `I`).
- Text length under statistical validation threshold — blocker: `too-short` (59 tokens < 80 required by `docs/_validate.py`; key already validated on four longer letters in `flowers_letters_1926`).
- No check by a person — blocker: `workable`.

## Escalation

- [x] siblings: applies the published `pacheco1926` pair key unchanged; other pages of Box 18 checked, nothing further
- [x] clear-pages: single-page letter (`0002.jpg` returns 404); no clear copy
- [x] known-keys: matches `pacheco1926/key.tsv` unchanged
- [x] print: checked upstream `targets/`, `catalogue.json`, `research/`; Narváez 2019 and HCPortal not checked
- [n/a] key-rebuild: known key applied unchanged
- [x] retry: every letter of all three cipher runs verified on a 2x zoomed crop
- [n/a] physical: public scan is sharp and legible

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". The scan is linked in `sources.tsv` and not copied into the repository.
