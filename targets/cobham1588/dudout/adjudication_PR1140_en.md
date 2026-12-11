# Cobham 1588: the 36 transcription differences of PR #1140, checked on the images (Brice Dudout, with Claude, 2 Dec 2026)

English version of our hashed adjudication. The French file is the reference and is kept unchanged beside the frozen files:
`frozen/ADDENDUM-ARBITRAGE-PR1140.md`, SHA-256 `96c32900c819f81eedd2a37fd527be6b68ee0107e0d9487a944764c38e96c71c`
(`frozen/ADDENDUM-ARBITRAGE-PR1140.md.sha256`). If the two versions differ, the French file holds.

- Source of the differences: `targets/cobham1588/prabal_addendum/transcription_diffs.tsv` in PR #1140 (Prabal), read only.
  36 rows: R8490 1, R8492 15, R8495 13, R8496 7.
- Our frozen files are not changed (`frozen/R849*_chiffre.tsv`, `*.sha256`, `PREREG*`). This table is a correction addendum.
- Images: DECODE R8481, R8488, R8490, R8492, R8493, R8495, R8496 (private research copies). No image, crop or derivative is
  published here; cite "DECODE R<n>".

## Verdict rule

- **ours**: the image supports our frozen row against his on the point that changes the reading.
- **his**: the image supports his row (or he picks, inside one of our own `{a|b}` sets, the shape the image shows, or he applies
  our own addendum or convention).
- **undecided**: the image does not settle it; or the difference is only a label (same glyph, other name: mostly ρ "Y -> M",
  Γ "r -> T"); or the row mixes a point for us and a point for him.

One row = one verdict; secondary points are in the "reason" column.

## General findings (labels)

1. **ρ ("Y" in our files, "M" in his).** In R8490, R8492, R8495 and R8496 our "Y" (or `{Y|h}` in R8492) is a closed ρ with a
   lead-in stroke (loop + descending stem); see the headers of `frozen/R8495_chiffre.tsv` and `frozen/R8492_chiffre.tsv`. It is
   neither the open γ of f. 78r ("barney") nor the ∝ that we write M on f. 78r and that f. 89r has under "may" and "them"
   (checked on DECODE R8493). On R8490 l. 19 the two ρ of C05 (`D 7 Y N O E` and `A h 7 Y`) have the same shape: nothing on
   the image justifies calling one M and keeping the other Y.
2. **Γ (stem on the left, bar going right).** Our label varies from letter to letter (R8492 `{R|T}`, R8495 T, R8496 r). On
   f. 89r (DECODE R8493) Γ stands under e in *entend*, *Pretend*, *proceed*. The centred T (ŧ) of R8490 C06 `A V 7 A T A` is a
   different shape (bar on both sides of the stem), checked on R8490 l. 20.
3. In R8496 the Γ of C01 ("erlle") and the Γ of C02 ("France") have the same shape; the PR puts the first under T (= e) and
   keeps the second under r (= a). Same glyph, two labels.

## The 36 rows

| # | file / id / line | position | our frozen row | PR #1140 | verdict | reason (image) |
|---|---|---|---|---|---|---|
| 1 | R8490 C05 (80r l. 19) | C05c pos 3 | `D 7 Y N O E` | `D 7 M N O E` | **ours** | the ρ of C05c has the same shape as the ρ of C05d, which he keeps as Y; the split is not on the image. If ρ = m, `A h 7 Y` = *them* ("to demaund them surety") |
| 2 | R8492 E01 (88r l. 2) | E01b pos 6 | `{Y\|h}` | `M` | undecided | same ρ; label only; word unread on both sides |
| 3 | R8492 E04 (88r l. 3) | pos 2 | `{Q\|Z}` | `Q` | **his** | ɔ visible; our first choice |
| 4 | R8492 E08 (88r l. 4) | E08d pos 1-2 | `X {c\|R}` | `M R` | **his** | pos 1 = long-stemmed ρ, not an x; pos 2 c or ꞇ makes no difference (c = o and R = o) |
| 5 | R8492 E09 (88r l. 5) | "Italian" pos 4 | `{L\|P}` | `L` | **his** | ϕ with a filled loop; our first choice |
| 6 | R8492 E10 (88r l. 5) | E10a pos 5 | `{Y\|h}` | `M` | undecided | same ρ; label |
| 7 | R8492 E14 (88r l. 7) | before `L I` | "or" in clear | `O 7` in cipher | undecided | o and r joined as in the clear; the sense (*deliver*) is for him |
| 8 | R8492 E15 (88r l. 8) | E15c pos 5 | `{R\|T}` | `T` | **his** | our own note already says "Γ shape"; Γ = e glossed on f. 89r |
| 9 | R8492 E17 (88r l. 9) | pos 3, 5, last | `{Y\|h} … {R\|T} … N` | `M … T … F` | **his** | clear Γ; last = H with two stems = F, as in our R8496 convention (and our "N 2+2 = f" in `frozen/cle_R8492_derivee.tsv`); ρ = label |
| 10 | R8492 E18 (88r l. 10) | E18a pos 2 | `{7\|I}` | `Q` | undecided | stroke like a "1" with a left hook, no clear ɔ; the sense (*large*) is for him; Γ (pos 5) and ρ (×2) = labels; `7 + O` kept on both sides |
| 11 | R8492 E20 (88r l. 12) | pos 4 | `{R\|T}` | `T` | **his** | Γ; our derived key already read Γ = e (B) |
| 12 | R8492 E21 (88r l. 13) | E21a pos 4 | `{Y\|h}` | `M` | undecided | same ρ; label |
| 13 | R8492 E22 (88r l. 13) | E22b pos 1 | `{Y\|h}` | `M` | undecided | same ρ; label |
| 14 | R8492 E24 (88r l. 14) | last sign | `{I\|E}` | `E` | undecided | ⅃ (foot on the LEFT), neither our E nor I; the sense (*France*) is for him |
| 15 | R8492 E25 (88r l. 14) | pos 1-2 | `{U\|c} P` | `U L` | **his** | stem crossing the circle = ϕ (L); U = our first choice |
| 16 | R8492 E29 (88r l. 21) | after W | `W ·` | `W` | **his** | W in three parts (dot, stroke, small mark), as in our R8496 convention |
| 17 | R8495 R01 (92r l. 12) | 2nd word pos 4; ρ ×2 | `{L\|h}`; `Y` | `h`; `M` | **his** | stem rising above = h by our own R8495 convention; ρ = label |
| 18 | R8495 R02 (92r l. 12) | pos 1-4 | `v 8 B W` | `7 D W` | **ours** | pos 1 = cup with a hook (v), not a 7; pos 2 = 8 with two stacked loops (our 8, not ∞); "B W" -> W possible (dash + stroke + dot) but *Edward* fails without pos 1-2 |
| 19 | R8495 R04 (92r l. 13) | 2nd word pos 3 | `+` | `I` | **his** (weak) | very low bar, the stem barely passes it; our derived key already suspected a misreading; cf. R13 |
| 20 | R8495 R05 (92r l. 13) | last | `X` | `G` | **ours** | plain x of two strokes, no bar visible |
| 21 | R8495 R06 (92r l. 14) | 1st word pos 5; 2nd word pos 2 | `P`; `+` | `U`; `I` | **his** (partial) | 2nd word: clear ⊥ (the stem stops on the foot) -> I; pos 5: small loop under the long s of "imprisoned", P or U undecided |
| 22 | R8495 R07 (92r l. 14) | after `n` | `· E B` | `E` | undecided | the dot is visible (for us); the dash after E may be its extended foot (for him) |
| 23 | R8495 R08 (92r l. 15) | ρ; `{+\|X}`; space | `R N Y \| d N v 7 \| {+\|X}` | `R N \| M d N v 7 X` | undecided | ρ = label (the sense *Monday* supports ρ = m); `{+\|X}`: two crossed strokes, X possible; the space between N and ρ is weak |
| 24 | R8495 R09 (92r l. 16) | R09c pos 2, 4, 6 | `+`; `Y`; `{+\|X}` | `I`; `M`; `X` | **ours** | pos 2 = clear + (bar at mid-height); pos 6 = two crossed strokes, X (for him); ρ = label |
| 25 | R8495 R10 (92r l. 17) | `· Y` | `· Y` (frozen) | `W` | **his** | this is our own correction (`frozen/PREREG-B.addendum-B1-R8495-corr.md`) |
| 26 | R8495 R11 (92r l. 18) | R11e pos 4 | `+` | `I` | **ours** | clear +, bar at mid-height, stem on both sides |
| 27 | R8495 R14 (92r l. 21) | `d O` | cipher | clear "to" | undecided | б + o in dark ink like the cipher; clear "to" possible; final `{+\|X}` -> X possible |
| 28 | R8495 R15 (92r l. 21) | "noble" pos 4 | `P` | `L` | **ours** | loop on top of a descending stem; the stem does not cross the loop |
| 29 | R8495 R16 (92r l. 22) | pos 1 | `Y` | `M` | undecided | same ρ; label (the sense *men* supports ρ = m) |
| 30 | R8496 C01 (96v l. 1) | pos 4, 15, 19 | `r`; `Y`; `{Q\|7}` | `T`; `M`; `Q` | undecided | Γ of pos 4 = same shape as the Γ of *France* (C02), which he leaves as r; ρ = label (sense *Westmorland*); `{Q\|7}` fragile (our arbitration) |
| 31 | R8496 C04 (96v l. 3) | pos 2, 5 | `{Q\|7}` ×2 | `7`, `Q` | undecided | fragile curve (declared in our R8496 arbitration); choice by sense (*servant*) |
| 32 | R8496 C06 (96v l. 4) | Γ; `{Q\|7}`; `{U\|v}`; spaces | `r`; `{Q\|7}`; `{U\|v}` | `T`; `Q`; `U` | undecided | same Γ; choice by sense (*for the Ladi*); the image adds no clear space |
| 33 | R8496 C07 (96v l. 8) | `{7\|T}`; `{Q\|7}` | sets | `T`; `Q` | undecided | intermediate shapes, declared; choice by sense (*England*) |
| 34 | R8496 C08 (96v l. 9) | `{8\|P}`; `{Q\|7}`; Γ; `{7\|T}` | sets | `8`; `Q`; `T`; `7` | undecided | choice by sense (*crafti treter*) |
| 35 | R8496 C10 (96v l. 10) | `{Q\|7}`; `{7\|T}` | sets | `Q`; `7` | undecided | choice by sense |
| 36 | R8496 C11 (96v l. 12) | `{8\|P}`; `{Q\|7}`; space | sets | `8`; `Q` | undecided | choice by sense (*captan*) |

**Count: ours 6, his 12, undecided 18 (total 36).**
Of the 18 undecided rows, 7 are only labels (ρ, Γ: E01, E10, E21, E22, R08, R16, C01), 6 are choices by sense inside our own
`{a|b}` sets in R8496 (C04, C06, C07, C08, C10, C11), and 5 are real doubts of shape (E14, E18, E24, R07, R14).

## Corrections we accept (frozen files unchanged)

The 12 "his" rows count as transcription corrections on our side: E04 Q; E08 ρ (not X); E09 L; E15, E17, E20 Γ; E17 last = F;
E25 U L; E29 W; R01 h; R04 I; R06 2nd word I; R10 W (already declared).
Ours: R8490 C05 (no difference of shape), R8495 R02 pos 1-2 (v 8), R05 (x), R09 pos 2 (+), R11 (+), R15 (P).

## What happened next to the 5 real doubts (for information)

- Blind shape plate of 2 Dec (`plate_0212_en.md`): E18a pos 2 = the 7 shape, so `{7|I}` (ours) holds and E18a stays
  unresolved; E14, E24b, R07 and R14 stayed undecided by shape.
- Daniel's review of 3 Dec asks Prabal to take E18a pos 2 back to `{7|I}` and to mark E14, E24b, R07 and R14 as doubtful.
  Those changes belong to Prabal's files; this folder does not touch them.
- Independent reading by Fable (Anthropic API) of the same four places: `fable_0212_en.md` (probable only).

## Other findings on the images (2 Dec)

- **Postscript of f. 96v** (DECODE R8496, lower left, under the signature): the 4th line of the clear postscript reads
  "yow : w^t hym comyth one roper". Not in our earlier files (our two passes transcribed only the cipher).
- **f. 89r** (DECODE R8493): Γ under e in *entend*, *Pretend*, *proceed*; "may" = ∝ U X; "them" = Λ ϸ 7 ∝; "they" = Λ ϸ 7 X;
  "hoped": 3rd sign = loop on a descending stem (our P; Prabal's L).
- **Code ·V·** (R8492 E11, f. 88r l. 6: V between two dots): **absent** from the glossed cipher of R8481 (lower recto),
  R8488 (f. 75r) and R8493 (f. 89r). Other dotted codes there: .10., .15., .16. (R8488), .14. (R8481), .f. twice under
  "Andwerp" (R8493). The apparent ":V" of f. 89r l. 4 and of R8481 are *u s* ("upon us") and *fourth*, not codes.
  ·V· stays unglossed, with one occurrence: it cannot be measured.
