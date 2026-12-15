# Cobham 1588: blind shape plates of 2 Dec 2026, protocol and results (Brice Dudout, with Claude)

Two plates, two separate measurements, never merged. The French files are the reference and are kept unchanged in `frozen/`:

| plate | rule (written and hashed before any answer) | results (hashed) |
|---|---|---|
| cobham-0212 (after the PR #1140 adjudication) | `frozen/plate-0212/REGLE-SELECTION.md`, v1 hashed 2 Dec 15:37:49 CET before any crop was cut, v2 hashed 15:39:51 CET before any answer (`REGLE-SELECTION.sha256`, `REGLE-SELECTION-v2.sha256`; v2 = `8273c68a…2609`) | `frozen/ADDENDUM-PLANCHE-0212.md`, SHA-256 `002787b9…c8ef`; answers 21:49 UTC |
| cobham-fable-0212 (after Fable's reading) | `frozen/plate-fable-0212/REGLE-SELECTION.md`, v1 hashed 23:28:34 CET, v2 hashed 23:30:52 CET (`ca6df0ed…9346`), each manifest time-stamped by freetsa.org (RFC 3161, `.tsq`/`.tsr`: 22:28:35 and 22:30:53 GMT) | `frozen/ADDENDUM-PLANCHE-FABLE-0212.md`, SHA-256 `a2c24851…1c14`; answers 22:35:03 UTC |

The plate specifications (`spec*.json`) and scripts are covered by the same SHA-256 manifests but are not in this folder:
they hold crop coordinates on the DECODE scans and local paths. The answer-to-shape keys stay private. The page shown to
Brice never contained a value, a gloss or a proposed clear.

## Method (both plates)

- **Reader**: Brice Dudout, letter by letter, in a local page.
- **One sign per question**: the line with its neighbours visible and the sign framed in red, then the sign alone, enlarged,
  with the rest blurred.
- **Options are shapes of the same hand**: crops of signs from sure words of the same letter. When the letter had none, from
  another Cobham letter in the same hand (R8492, R8495, R8496), and marked so. A target or a control is never used as an option.
- **Text options always offered**: none / other shape; cannot tell; illegible; not a sign; free remark. Remarks are notes,
  never a value.
- **Hidden controls**: mixed with the targets and shown in the same way. With 2 or more controls missed, the plate is not used.
  With 1 missed, only answers that confirm the current reading count.
- **Effects written in advance**: each possible answer has its effect fixed in the hashed rule. Nothing is applied beyond them.
- **One measurement per plate.** Frozen transcriptions are never changed; results go to a dated, hashed addendum.

## Plate cobham-0212 (11 questions: 8 targets + 3 controls)

Targets: the 5 real doubts of shape among the 18 undecided rows of the adjudication (E14, E18a, E24b, R07, R14), and 3
places in R8496 where one sign decides whether a word goes from probable to sure, or from unresolved to read (C02b, C04b, C06d).
Controls: R8496 Roper pos. 3 (L), *of* (R), *the* (7).

**Controls: 3 / 3 passed**, so the whole plate is used.

| code | place | our frozen row -> PR #1140 | answer | verdict / effect |
|---|---|---|---|---|
| T01 | R8492 E14, 2nd letter of "or" | clear r -> cipher 7 | none / other shape | undecided |
| T02 | R8492 E18a pos 2 | `{7\|I}` -> Q | 7 | **ours** (`{7\|I}`); E18a stays unresolved |
| T03 | R8492 E24b last sign (⅃) | `{I\|E}` -> E | none / other shape; remark "reverse of shape 1" (a reversed E) | undecided |
| T04 | R8495 R07, dash after E | B -> extended foot of the E | none / other shape; remark "shape 1 of question 2" (= E) | undecided (the remark leans towards Prabal's "foot of the E", without settling it) |
| T05 | R8495 R14 pos 1 | cipher d -> clear t ("to") | none / other shape | undecided |
| T06 | R8496 C02b `R` | ‹on› | R | transcription confirmed; ‹on› stays unresolved (*within* would need I) |
| T07 | R8496 C04b `S` | {Ihon} probable | h | *Ihon* -> **sure** |
| T08 | R8496 C06d `{Q\|7}` | {Ladi} probable | Q | *Ladi* -> **sure** |

Against PR #1140: 1 for our transcription, 0 for the PR, 4 undecided. R8492 unchanged (20/55).
R8496: 10 sure, 16 probable, 1 restored, 5 unresolved; read by sense unchanged at 26/32 = 81% (see `reading_R8496.md`).

## Plate cobham-fable-0212 (7 questions: 5 targets + 2 controls)

Brice decided to put four of the same places again, with the comparisons proposed by Fable (foot of the E, link of the t, Γ,
all E of the three letters). This breaks the "one measurement" clause of the first plate, and the rule declares it:
- a second, separate measurement;
- the first plate's results are not rewritten;
- Brice had already seen these signs, so this tests the shapes, not a blind reading of the places.

**Controls: 1 / 2** (K2, the 7 of *there*, passed; K1, the t of clear "to" in R8495 l. 11, missed: answer "none / other",
remark "f"; the rule had noted in advance a pale stroke of the clear line above inside the frame). By the rule, only answers
that confirm the frozen reading count.

| code | place | answer | confirms frozen reading? | effect |
|---|---|---|---|---|
| R07P | R8495 R07, the dash "B" alone | end of the foot of an E; remark "not a character but the end of another one" | no | none (does not count) |
| R07E | same place, "E + dash" together | E | yes | no effect on its own |
| R14 | R8495 R14 pos 1 | none / other shape; remark "barred 6 or struck-out f" | no | undecided |
| E14 | R8492 E14, 2nd letter of "or" | Γ | no | none (does not count) |
| E24b | R8492 E24b (⅃) | I | stays `{I\|E}` by the rule | none |

**Effects applied: none.** R8495 12/38, R8492 20/55, R8496 26/32 unchanged by this plate. With 2/2 controls the answers would
have given R07 = {letters} (R8495 13/38) and E14 = Γ ({deliver}, R8492 21/55); this is recorded as information only, not applied.
Brice's two remarks on R07 (both plates) point the same way as Prabal and Fable (the dash is the end of the E), but by the rules
they do not count.

## Status

All four letters stay *read in part*: below the 95% bar, and the documents stay "decoded, not read".
