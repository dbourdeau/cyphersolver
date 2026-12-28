# Result: the sibling test of 84, 37, 71, 75 and 98, 28 Dec 2026

Run as pre-registered in [PREREG.md](PREREG.md) (sha256 in `PREREG.sha256`, committed before any letter was opened).
An AI agent of this project, which knows the key, opened the letters in the order of the list and copied only the
runs in which a tested group occurs. **Every copy below is key-aware**, made from the CEHM scans; no second copy was
made. Images in `img/` (git-ignored), not committed.

## Letters opened

The stopping rule (15 letters with Clave E runs) was reached at letter 16 of the list; DCXXI.5.474.1 was skipped.

| # | Letter | Pages | Clave E runs | Tested groups found |
|---|---|---|---|---|
| 1 | DCXXI.2.143.1 | 2 (slip of glosses, letter) | yes, with a gloss slip | 37 |
| 2 | DCXXI.3.310.1 | 1 | yes, glossed under every run | 84, 84 |
| 3 | DCXXI.8.734.1 | 2 | yes, pencil decipherment | none |
| 4 | DCXXI.1.114.2 | 2 | yes, ink glosses | none |
| 5 | DCXXI.1.117.2 | 2 (page 2 is page 1 seen through) | yes, no gloss | 84 |
| 6 | DCXXI.2.124.2 | 2 | yes, ink glosses | none (see note) |
| 7 | DCXXI.2.149.2 | 3 | yes, pencil glosses | 84 |
| 8 | DCXXI.3.248.2 | 2 | yes, pencil letters over the groups | none |
| 9 | DCXXI.4.332.2 | 2 (image 1 is a typed clear) | yes | none |
| 10 | DCXXI.4.384.2 | 1 | yes, ink glosses | none |
| - | DCXXI.5.474.1 | 1 | **no**: Torres, 7 May 1922, another key (86, 89, 83 ...; glosses *Irapuato*, *Gabay*); skipped by the rule | - |
| 11 | DCXXI.6.586.1 | 2 | yes, pencil letters over the groups | 98 (doubtful figure) |
| 12 | DCXXI.7.648.1 | 1 | yes, pencil glosses | 98 |
| 13 | DCXXI.7.687.2 | 1 | yes, faint pencil letters | none |
| 14 | DCXXI.8.761.1 | 3 (image 3 a typed clear) | yes, typed clear | none |
| 15 | DCXXI.8.816.2 | 2 | yes, ink glosses | none |

## Occurrences

| Group | Letter, place | Run as copied (key-aware) | Key gives, with the tested value | Period gloss or clear | Class |
|---|---|---|---|---|---|
| 84 | 3.310.1, "Ayer llegó un ..." | 84-12 | ENVIADO de | typed under the groups in another ribbon: *enviado de* (Juan Pratz) | supports |
| 84 | 3.310.1, "Hay aquí, ..." | 84-26-12 | ENVIADO s de | typed under the groups: *enviados de* (Lindoro Hernández) | supports |
| 84 | 2.149.2, "Ayer salieron ..." | 84-26-17-30-33-69-41-93-26 | ENVIADO s para morelos | pencil: *Enviados para Morelos* | supports |
| 84 | 1.117.2, "me ofreció que mandarían ..." | 44-38-81-18-84 | al jefe un ENVIADO | none; Spanish in context | supports |
| 37 | 2.143.1, "las condiciones ... son las ..." | 30-44-26-29-41 37-28-44 j-33-26-44-26 | mas ve K tajosas | slip: *Más ventajosas* (37 = N) | **contrary** |
| 98 | 7.648.1, "Complemento ..." | 92-66-44-69-28-44-12-98-17-11-81-13 | mi carta de 98 para el jefe que | pencil: *mi Carta de hoy para el Jefe* (98 = HOY) | supports HOY |
| 98 | 6.586.1, "para ..." | 96-9?-69-12-33-65-28-41-31-41-69 | tra ? r de obtener | pencil: *tra*, then *t* and a crossed word over the group | not counted: the second figure is written over another (8 over 6 or a blot); with 98 = HOY the word would be *trahoyr*, so if the figure is 98 the place is against HOY |

Note on 2.124.2: in *normaliza[rá] el movimiento* the typed groups after *normaliza* are blotted by the ink gloss *rá*;
the last figure reads as 84 or 44. The gloss gives *rá* = 69-44, so the group is most likely 44; not an occurrence.

No 71 and no 75 was found in the 15 letters.

## Verdicts (by the criterion of PREREG.md)

| Group | Proposed | Supporting | Contrary | Verdict |
|---|---|---|---|---|
| 84 | ENVIADO | 4, in three letters (3.310.1 twice, 2.149.2, 1.117.2); three under a period gloss | 0 | **passes** |
| 37 | K | 0 | 1 (2.143.1: the slip has *ventajosas*, 37 = N) | **fails**: stays a hole. A typist's 37 for 31 (N) is possible; *Kellog* and *Norfolk* in 12.1214.2 still point to K, but the pre-registered rule is not met |
| 71 | X | 0 | 0 | **not confirmed** (no occurrence): stays a hole |
| 75 | Q | 0 | 0 | **not confirmed** (no occurrence): stays a hole |
| 98 | open | 1 glossed (7.648.1: HOY), and HOY gives *que hoy abundan* at DCXXI.1.115.2 p1.08 | 0 counted (one doubtful place, 6.586.1, would be against HOY if its figure is 98) | **not confirmed**: one glossed place, the rule asks for two. Stays a hole; HOY is the value to test next |

## What follows

- **84 = ENVIADO** is in `../../key.tsv` from 28 Dec 2026, with this test as its source. Words gained: DCXXI.10.980.1
  three (*los enviados* ×3; 69 -> 72 of 74; the letter stays decoded, not read, for its missed control),
  11.1110.1 one (31 -> 32 of 33), 12.1200.1 one (22 -> 23 of 23), 6.609.1 one (12 -> 13 of 13). Recount by
  `../combined_2026-12-27/count.py` (its `v84()` for sets B and D, counted with keys without 84): all 81 documents
  3,119 -> 3,125 of 3,347 (0.934); the 76 counted 2,973 -> 2,976 of 3,161 (0.941). 95% would need 3,003: the target
  stays "read in part, open avenues". No document changed state.
- **37, 71, 75, 98** stay holes. The 15 letters are recorded in the NOTES as found, not counted.
