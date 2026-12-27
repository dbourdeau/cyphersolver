# Power test of the work/ solvers (26 December 2026)

Question: if the Hosius passage (157 figures) were in one of the systems the `work/` solvers model, would those
searches have found the reading? Method: six real Latin passages from Hosius's own letters of May-June 1560
(Nuntiaturberichte II,1, archive.org OCR, `private-research/hosius1560/djvu.txt`; letters of 2 May (no. 4a), 13 May,
1 June and 5 June; not the cipher letter no. 4b) are enciphered into exactly 157 figures in five lines with random keys
(`gen.py`, seeded, keys in `inputs/*.json`). Then the solvers are run unchanged, at the search settings recorded in WORKLOG.md
(`job.sh`). The only edit to the copies is the input path (env `POWER_INPUT`). Each solver is given the **true null figure**,
so this is the best case for it. Outputs are in `out/` and the full table is in `out/table.md` (`measure.py`).

| hyp | system enciphered | solver (settings) | letters |
|---|---|---|---|
| a | free two-figure homophones (35 numbers for 21 letters, 1-3 each), one null figure | homsolve (8 x 20,000, 5 controls) | 70 |
| a2 | Meister column key, one two-figure number per letter (vowel-headed groups abcd/efgh/ilmn/opqrst/uxz down units-digit columns), null figure in no number | colsolve (8 x 25,000, 5 controls); homsolve | 70 |
| b | same column key plus single-figure vowels e i o u (the column digit, used 60% of the time), as the Delfino key | flexsolve (4 x 15,000, 3 controls) | 78-84 |
| c | Elio-type polyphony: each figure 1-9 stands for 2-3 letters (all 21), 0 is a null | polysolve la-letters (6 x 20,000, 4 controls) | 140 |

"Recovered" means plaintext letters right in place (positional). For flexsolve, whose split can shift the text, it is the
aligned share (difflib); chance for the aligned measure is 7-14% (homsolve, colsolve, flexsolve) and 20-30% (polysolve,
homfix), measured against the other passages' plaintexts. "Gap" is the real score minus the best control (per-letter
log-probability, as each solver prints it).

| hypothesis | solver | P1 | P2 | P3 | P4 | P5 | P6 | real beats all controls | gap range |
|---|---|---|---|---|---|---|---|---|---|
| a homophones | homsolve | 16% | 13% | 9% | 16% | 10% | 0% | 0/6 | -0.75 to -0.01 |
| a2 column key | colsolve | 9% | 0% | 11% | 14% | 10% | 7% | 1/6 | -0.12 to +0.005 |
| a2 column key | homsolve | 0% | 0% | 1% | 0% | 0% | 7% | 2/6 | -0.025 to +0.019 |
| b Delfino type | flexsolve (aligned) | 10% | 10% | 6% | 13% | 8% | 6% | 2/6 | -0.05 to +0.06 |
| c Elio polyphony | polysolve | 11% | 58% | **89%** | **80%** | 7% | **84%** | **6/6** | +0.02 to +0.21 |
| *supplementary:* a homophones | homfix | 6% | 6% | 0% | 6% | 31% | 17% | 1/6 | -0.10 to +0.01 |
| *supplementary:* a2 column key | homfix | 10% | 71% | **96%** | 49% | **99%** | 0% | **6/6** | +0.01 to +0.38 |

## Why homsolve, colsolve and flexsolve fail: the objective, not only the search

Every homsolve, colsolve and flexsolve decrypt collapses into strings like `iiiiiiii`, `xixxxxix` or `iiii|iiii`. The
order-4 Latin models score these far above real Latin. Unspaced, per letter, with la-letters: true plaintext -1.8 to -2.4,
`i`x70 -1.13, `x`x70 -1.21; with la it is -2.20 against -1.57 (probably Roman numerals in the corpora). The objective's
optimum is the degenerate string, so the search finds it, on the real text and on the shuffled controls alike. In every run
the true key scores far *below* what the search found (true -1.8 to -2.4 against found -1.03 to -1.2; flexsolve true
-1.55 to -1.68 against found -0.84 to -0.89). More search cannot help: the plaintext is not the maximum of what is being
maximised. The WORKLOG already noted this for flexsolve; it holds for homsolve and colsolve too.

To separate the objective from the search, `homsolve_fix.py` (*supplementary, not a work/ solver*) keeps homsolve's
tokenisation, restarts, steps and controls. It adds one thing: a penalty of 0.5 x chi-square of the letter counts
against Latin letter frequencies. Results:
- One number per letter (a2, 16-18 token types): solved or nearly solved in 3 of 6 (P3 96%, P5 99%, P2 71%), half in
  P4, and it beats every control in 6/6. So a 157-figure text in a key of this shape *is* solvable, with a sound objective.
- Free homophones (a, 27-29 types in 70 tokens): not solved (0-31%), real inside the controls in 5/6. The objective finds
  Latin-looking word salad that scores above the true plaintext, so the text is too short to fix the key. The real Hosius
  tokenisation gives 38-50 types in 74-86 tokens, more homophony still.

The flexsolve beam has a second weakness: with the **true** key it gives back only 86-98% of the plaintext (column "true
key decodes" in `out/table.md`).

## Polysolve works

The Elio-type search, which has the constraint that every letter belongs to a figure, does not collapse. Results:
- 4 of 6 passages are recovered to 58-89% (readable Latin: *herimecumco(g)nauithodiese(t)enturumetquaedamacturumdixitquicquidillud...*).
- The real run beats all four controls in 6/6, with gaps of +0.075 to +0.21 where it was solved. Where it failed (P1, P5)
  the gaps are +0.169 and +0.019.
- With the true key the beam gives back 84-91%, so the ceiling is below 100% because of polyphony.
- On the real Hosius figures, polysolve gave la-letters -2.117 against controls -2.124 to -2.173 (a gap of +0.007), la
  -2.099 against -2.056 to -2.143 (inside), it-cinquecento -2.075 against -2.074 to -2.143 (+0.001). That is below the
  smallest gap of any synthetic test (+0.019) and far below the solved ones (+0.075 or more).

## What the negatives on the real cipher mean

- **Polyphonic, Elio type (each figure 1-9 = 2-3 letters, 0 null), Latin:** the search has real power on 157 figures:
  4 of 6 tests solved, and all 6 separate from the controls. The real-cipher negative is **informative**: a plain Latin
  text in a key of this kind would probably have shown. Two limits: one third of the tests failed, and the test does not
  model codes (X0Y0 groups) or T word signs mixed in. It argues against such a key; it does not exclude one.
- **Two-figure homophones (homsolve), the column key (colsolve) and the Delfino type (flexsolve):** the solvers
  **could not have found the answer** even under the exact model with the right null. Their objective is maximised by
  degenerate `iiii/xxxx` strings, and 0 of 18 synthetic texts was recovered. The real-cipher negatives under these three
  hypotheses **mean nothing** and should not be cited as ruling those systems out.
- **With a corrected objective (supplementary):** a one-number-per-letter column key on 157 figures is often solvable (3-4
  of 6). Free homophony at the level the real tokenisation shows is not solvable at 157 figures by this search.

Files: `gen.py` (inputs), `job.sh` (runs), `measure.py` (table), `homsolve_fix.py` (supplementary), copies of the four
solvers (input path only changed), `inputs/`, `out/`.
