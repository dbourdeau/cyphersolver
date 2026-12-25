# R4238 (f. 32v-33r): blind transcription against pass5/R4238_trans.txt

23 Dec 2026, KubaFracek, with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek).

Why this letter. Of the short letters, R4238 has the most doubt marks for its length in its pass-5 reading
(9 "?" and 13 brackets in 22 lines of `pass5/R4238_reading.md`; R4240 has 2 and 8, R4247 letter 2 has 2 and 5).
We began with R4240 but dropped it before transcribing, because a file listing had shown us the first lines of
`pass5/R4240_en.md`.

Blind record: `blind_transcription_R4238.txt` (SHA-256 `80c095b55d3a0170408efd56523b745b8f4b5d2b101a56c3fc36d7ac4cf9f03d`,
recorded at 23:14 local time), from Gallica views 63 and 64, made after the R4239 blind record and before the R4238
transcription, reading and translation were opened. What we had seen of R4238 before it, and say here: a search
listing of `R4238.md` that showed its date line, the heading "Passage 1 ... after *et marchoit tousjours en pays sur
luy*" and one line, `L13 (P9) 4 D 7 G o 5 N A W + N q o ... -> CONTE GUILLAUME` (the first 12 signs of f. 33r line 1,
our C01); and the pass-5 decoder `pass5/shapedec.py` with its list of hand-level confusions. Our C01 differs from that
line in 3 of its 12 signs. The order rests on our own record.

Command: `python targets/rome1536/verification_kubafracek/blind_check.py compare R4238`.

## Numbers

```
R4238: blind signs 808, pass-5 signs 808, lines 28
  other sign: 79
  same sign: 708
  other sign, same value: 2
  signs in unequal runs: 31
```

Agreement: 708 of 808 blind signs are the same sign as pass 5 (87.6 %); 2 more have the same value.

Verdicts on the 96 difference rows:

- pass 5 right: 63
- blind right: 5
- null class: 11
- open: 15
- same value: 2

How the verdicts were reached. "pass 5 right" rows were decided by the word the sign must make (*Siennes*,
*faire*, *gaigner*, *gentilhomme*, *Christofle*, *lansquenets*, *Fustemberg*, *Ferdinand*, *allemant* ...), with the
shape classes involved looked at on the image: in this hand we confused (1) the bold saltire N with the plain saltire
L (14 rows), (2) the two 5-shaped signs D and G (the 5 with a hook) in both directions (10 rows), (3) the barred stem
with a loop (F) with the double-barred P (6 rows), (4) the ϑ (H) with the barred ring E (3 rows), and (5) we left the
small d-shaped G unread (5 rows). These are errors of the blind record. The 5 "blind right" rows were checked on the
image. "open" rows are not settled by either record (for example L21 *beaucoup*, where neither U nor H gives the P).

## Rows

| # | row | verdict | note |
|---|---|---|---|
| 1 | `A00/L01 pos 1: blind q | pass5 n` | pass 5 right |  |
| 2 | `A01/L02 pos 12: blind b | pass5 +` | pass 5 right |  |
| 3 | `A01/L02 pos 13: blind U | pass5 =` | pass 5 right |  |
| 4 | `A01/L02 pos 19: blind = | pass5 F` | pass 5 right |  |
| 5 | `A01/L02 pos 23: blind S? | pass5 6` | open |  |
| 6 | `A01/L02 pos 32: blind T | pass5 N` | pass 5 right |  |
| 7 | `A01/L02 pos 34: blind C | pass5 6 (same value)` | same value |  |
| 8 | `A01/L02 pos 35: blind g | pass5 5` | pass 5 right |  |
| 9 | `A02/L03 pos 6: replace blind [[?]] | pass5 [D V]` | pass 5 right |  |
| 10 | `A02/L03 pos 29: blind = | pass5 F` | pass 5 right |  |
| 11 | `A02/L03 pos 35: blind X | pass5 N` | pass 5 right |  |
| 12 | `A03/L04 pos 18: blind X | pass5 N` | pass 5 right |  |
| 13 | `A04/L05 pos 9: blind G | pass5 T (same value)` | same value |  |
| 14 | `A04/L05 pos 17: blind 7? | pass5 R` | pass 5 right |  |
| 15 | `A05/L06 pos 15: blind b | pass5 S` | pass 5 right |  |
| 16 | `A05/L06 pos 22: blind U | pass5 f` | pass 5 right |  |
| 17 | `A05/L06 pos 31: replace blind [h] | pass5 [8 g o]` | pass 5 right |  |
| 18 | `A05/L06 pos 33: delete blind [o b] | pass5 []` | open |  |
| 19 | `A06/L07 pos 10: blind 4? | pass5 q` | pass 5 right |  |
| 20 | `A06/L07 pos 36: insert blind [] | pass5 [o 6]` | pass 5 right |  |
| 21 | `A07/L08 pos 8: blind ?δ | pass5 g` | pass 5 right |  |
| 22 | `A07/L08 pos 24: blind X | pass5 N` | pass 5 right |  |
| 23 | `A08/L09 pos 11: blind X | pass5 N` | pass 5 right |  |
| 24 | `A08/L09 pos 21: blind X | pass5 N` | pass 5 right |  |
| 25 | `A08/L09 pos 27: blind [?] | pass5 o` | pass 5 right |  |
| 26 | `A09/L10 pos 4: replace blind [S] | pass5 [6 b]` | pass 5 right |  |
| 27 | `A09/L10 pos 16: blind U | pass5 =` | pass 5 right |  |
| 28 | `A09/L10 pos 21: blind 6? | pass5 b` | open |  |
| 29 | `A09/L10 pos 27: blind g | pass5 5` | pass 5 right |  |
| 30 | `A09/L10 pos 33: blind U | pass5 f` | pass 5 right |  |
| 31 | `B01/L12 pos 1: replace blind [G n] | pass5 [q]` | pass 5 right |  |
| 32 | `B01/L12 pos 4: blind n | pass5 r` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 33 | `B01/L12 pos 7: blind ?δ | pass5 g` | pass 5 right |  |
| 34 | `B01/L12 pos 13: blind b | pass5 h` | pass 5 right |  |
| 35 | `B01/L12 pos 20: insert blind [] | pass5 [b]` | open |  |
| 36 | `B02/L13 pos 1: blind f | pass5 M` | pass 5 right |  |
| 37 | `B02/L13 pos 11: blind b | pass5 h` | pass 5 right |  |
| 38 | `B02/L13 pos 17: blind =? | pass5 F` | pass 5 right |  |
| 39 | `B02/L13 pos 20: blind g | pass5 5` | pass 5 right |  |
| 40 | `B02/L13 pos 24: blind n | pass5 r` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 41 | `B02/L13 pos 29: blind 8 | pass5 ?` | open |  |
| 42 | `B02/L13 pos 31: blind b | pass5 h` | pass 5 right |  |
| 43 | `B03/L14 pos 7: blind w | pass5 P` | blind right | w-shaped sign (PP), not the hairpin P: *cappitaine* |
| 44 | `B03/L14 pos 14: blind g | pass5 5` | pass 5 right |  |
| 45 | `B03/L14 pos 18: blind X | pass5 N` | pass 5 right |  |
| 46 | `B04/L15 pos 15: blind X | pass5 N` | pass 5 right |  |
| 47 | `B04/L15 pos 18: blind ?δ | pass5 g` | pass 5 right |  |
| 48 | `B04/L15 pos 26: blind g | pass5 5` | pass 5 right |  |
| 49 | `B04/L15 pos 28: blind = | pass5 F` | pass 5 right |  |
| 50 | `B04/L15 pos 36: blind z | pass5 R` | pass 5 right |  |
| 51 | `B04/L15 pos 37: blind 5 | pass5 g` | pass 5 right |  |
| 52 | `B04/L15 pos 38: blind n | pass5 r` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 53 | `B05/L16 pos 1: delete blind [n] | pass5 []` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 54 | `B05/L16 pos 5: blind 4 | pass5 R` | pass 5 right |  |
| 55 | `B05/L16 pos 7: blind b | pass5 6` | open |  |
| 56 | `B05/L16 pos 8: blind s | pass5 9` | open |  |
| 57 | `B06/L17 pos 16: replace blind [n &] | pass5 [r]` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 58 | `B07/L18 pos 1: blind q | pass5 5` | pass 5 right |  |
| 59 | `B07/L18 pos 4: blind n | pass5 r` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 60 | `B07/L18 pos 17: blind = | pass5 F` | pass 5 right |  |
| 61 | `B07/L18 pos 21: blind o | pass5 A` | pass 5 right |  |
| 62 | `B08/L19 pos 3: blind X | pass5 N` | pass 5 right |  |
| 63 | `B08/L19 pos 10: blind f | pass5 U` | blind right | long-stemmed f (O): *vouloir* |
| 64 | `B08/L19 pos 16: blind b | pass5 h` | open |  |
| 65 | `B08/L19 pos 22: blind o | pass5 D` | pass 5 right |  |
| 66 | `B08/L19 pos 23: blind X | pass5 N` | pass 5 right |  |
| 67 | `B08/L19 pos 24: blind X | pass5 N` | pass 5 right |  |
| 68 | `B09/L20 pos 5: blind 3 | pass5 s` | blind right | clear 3 (A): *qu'il a eu* |
| 69 | `B09/L20 pos 22: blind ?δ | pass5 g` | pass 5 right |  |
| 70 | `B09/L20 pos 28: blind g | pass5 5` | pass 5 right |  |
| 71 | `B10/L21 pos 28: blind U | pass5 H` | open |  |
| 72 | `B10/L21 pos 29: blind g | pass5 5` | pass 5 right |  |
| 73 | `B10/L21 pos 37: blind 6? | pass5 G` | pass 5 right |  |
| 74 | `B11/L22 pos 8: blind = | pass5 F` | pass 5 right |  |
| 75 | `B11/L22 pos 15: blind T? | pass5 N` | pass 5 right |  |
| 76 | `B11/L22 pos 17: delete blind [o] | pass5 []` | open |  |
| 77 | `B12/L23 pos 6: blind 5 | pass5 g` | pass 5 right |  |
| 78 | `B12/L23 pos 9: blind T | pass5 N` | pass 5 right |  |
| 79 | `B12/L23 pos 36: blind X? | pass5 T` | open |  |
| 80 | `B13/L24 pos 9: blind n? | pass5 r` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 81 | `B13/L24 pos 12: blind w | pass5 P` | blind right | w-shaped sign (PP): *cappitaines* |
| 82 | `B13/L24 pos 17: blind X | pass5 N` | pass 5 right |  |
| 83 | `C01/R01 pos 23: insert blind [] | pass5 [5 3 N N]` | open |  |
| 84 | `C01/R01 pos 24: replace blind [3 X ?δ D g] | pass5 [s 5]` | open |  |
| 85 | `C01/R01 pos 34: blind g | pass5 5` | open |  |
| 86 | `C01/R01 pos 36: blind X | pass5 T` | open |  |
| 87 | `C01/R01 pos 37: blind & | pass5 f` | blind right | the fe ligature (ET) at the line end: *et Jehan* |
| 88 | `C02/R02 pos 9: blind g | pass5 5` | pass 5 right |  |
| 89 | `C02/R02 pos 12: blind X | pass5 N` | pass 5 right |  |
| 90 | `C02/R02 pos 18: delete blind [n] | pass5 []` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 91 | `C02/R02 pos 21: blind ?δ | pass5 g` | pass 5 right |  |
| 92 | `C03/R03 pos 2: blind X | pass5 N` | pass 5 right |  |
| 93 | `C03/R03 pos 20: insert blind [] | pass5 [r]` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 94 | `C03/R03 pos 21: delete blind [n &] | pass5 []` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 95 | `C04/R04 pos 2: blind n | pass5 r` | null class | Ꞃ-shaped sign: pass 5 Rr, blind null; read as a null in both readings |
| 96 | `C04/R04 pos 17: blind X | pass5 N` | pass 5 right |  |

## Result

The blind check does not overturn the pass-5 reading of R4238. It finds five signs that pass 5 transcribed wrongly,
none of which changes the sense: PP twice (*cappitaine*, *cappitaines*, pass 5 P), O in *vouloir* (pass 5 U), A in
*qu'il a eu* (pass 5 a sign of class Sr/Z), and the ET ligature before *Jehan* (pass 5 F). The f. 33r names
(rows 83-86, *Nolgang ... Otingen/Otinden*) stay open. Most differences are errors of our blind record; on R4239 the
picture is the other way round, and the D/G pair is where the two records go wrong in opposite letters.
