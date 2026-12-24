# D.156 and D.164: blind re-reading of the images, 24 December 2026

Prepared with Claude agents for Brice Dudout. Images: PARES 12878189, frames 3-6 (D.156) and 24-29 (D.164), not
republished here. Base: the two blind passes of PR #1689 and the readings of `../../d156_d164/`. Key: the 1635 sheet of
`../../vandergalien/key1635/` (Craig Vander Galien), unchanged.

The readers were blind. The preparer was not: Claude Opus 5.6 knew the reading, the key and the score, and had looked at
all ten pages, some of the doubtful places enlarged, before writing the rule. The word-by-word result was drawn up by the
preparer and not checked by a second person.

## Files
- `copy_a.txt`, `copy_b.txt`: the two copies as given, put back in the order of the pages.
- `merge.py`: merges them with the two passes; writes `changes.tsv` and `../../d156_d164/*_reread.txt`.
- `changes.tsv`: every place where the passes or the copies differ, with the sign kept (shape labels).

## Rule (written and hashed before the strips were cut)
SHA-256 of the rule: dfb6f775816310359f0b04b3a98e7d5f472985fa6e4899e5cfac3d615faa51c8 (written in French, not filed here).
SHA-256 of the copies as received: A b2948344ce525bacced2e82fd2f6889841099c9c63e31de140b6e2854dda3d49,
B 266acbb28e76488ba665065831ebf584aa4c1c8efd4d58f69594f25167c3e575 (strip names in place of page.line).
1. Two fresh readers (Claude Opus, the same model, so not fully independent) copy all the cipher lines by shape alone, once,
   from 60 strips in shuffled order. Clear text and glosses are masked. They get the label sheet below and nothing else.
2. A reader is valid for a letter with at least 95% agreement on the signs not in question. In question: every g and q,
   every hook followed by a vowel and L followed by e, every sign on which the passes differ, every sign of a hole word.
3. A = B: the common sign is kept, even against the passes. A and B differ and one gives a pass's sign: no change. They
   differ and neither does: doubtful.
4. A hole is closed only when A = B on all its signs and the unchanged sheet gives the word in place. A read word becomes a
   hole when it holds a doubtful sign or the common sign no longer gives the word.

## Result
| letter | control signs | A | B | before | after |
|---|---|---|---|---|---|
| D.156 | 1119 | 99.8% | 95.4% | 548/600 | 558/600 (93.0%): 12 gained, 2 lost |
| D.164 | 1101 | 99.6% | 97.6% | 455/496 | 474/495 (95.8%): 19 gained, none lost |

Gained, D.156: estado (3.04), acometelle (3.06), daño (4.06), bolbiendo (4.11), seis (4.12), Villafranca (4.14), huuiere
(4.16), aduierto (5.01), islas (5.10), conseguir (5.17), importancia (5.19), quereis (6.02). Lost: imbierno (4.17, 5.15).
Gained, D.164: ni (24.16, 25.08, 25.15), ninguna (25.09), para (25.11), tiniendo (25.12), Valtolina (25.14), enbiar (25.15),
de (25.19), puesto (26.06), disignios (26.07), pero (26.09), golpe (26.11), importante (26.16), en (26.19), tiempo (27.06),
ningun (27.09), superiores (27.15), pedirme (29.01). Out of the count: [y] (24.12), its only sign cancelled.

## Limits
- D.156: reader B writes m for nearly every w-shaped sign (4 of 35 as in pass 1). The rule counts m and w as one shape in
  the control because pass 2 does not separate them. Counted against pass 1, B has 93.5% on D.156 and is not valid, and
  D.156 stays at 548. D.164 has no such sign.
- imbierno: both copies write the underlined sign with a small y (`y_`), while the sheet and the passes have a capital Y.
  The label sheet offered only a small y. Taken to the letter it has no value, so the two words are holes. Taken as the
  sheet's underlined Y, D.156 would be 560/600.
- para (25.11) takes the `la` written after the clear "os pidio" as cipher; the rule said so in advance. Without it: 473/495.

## Label sheet
HK large hook, alone; HKe, HKa ... the hook with the letter inside or touching (HK e = two signs); L tall thin stroke;
L~ the same with an extra stroke; g descender with a loop; q descender with a plain tail; q/ tail crossed by a bar; p; rx
small r or n ending in a cross; c open to the right; C open to the left; w strokes joined below; m strokes joined above; tt
double-barred hash; H; ff; f barred stem; S plain stem; S- small s or 5 crossed by a bar; E( round c with a bar; O/ crossed
circle; B; A; D^ triangle; I, T, &. After a sign: _ underlined; ^I ^T ^& ^8 ^~ ^§ ^o a mark above; < /\ \/ : % a small sign
after. [x|y] one sign written over another; ? doubt.
In `merge.py`: HK = Z, q = q_i, q/ = gbar, rx = nbar, E( = Fcurve, O/ = D, S- = Uhook, f = fdot, w = m, m = mb, C = o, D^ =
Delta; ^~ = the Duplices loop, and ^8 too in D.164.
