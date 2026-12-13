# Same-key evidence for Kopp dispatch 313

The existing 25-column order for dispatch 467 produces connected Russian on a reconstructed 990-position frame of dispatch 313, catalogue 6818. The direct test on the untouched 1,002-position transcription failed. This evidence belongs with the dispatch 467 key in the existing [PR #2143](https://github.com/dbourdeau/cyphersolver/pull/2143) dossier. “41” is the shared leading service figure and a useful search label. Its meaning remains open.

At the selected alignment the projected dispatch tells Chicherin that the Polish Bureau opposed the agreement, argues that its terms provided no ratification, discusses exchange of individual prisoners, and warns that failure to carry it out would throw the matter into chaos. The projection signs `BRODOVSKI`. Both the outer catalogue attribution to Kopp and the projected signatory matter. The closest contemporary parallel is the 6 September 1920 Berlin Red Cross agreement. The [Russian and English reading](reading/FROZEN_READING.md), [position-by-position editorial ledger](reading/FROZEN_SPANS.tsv) and [historical comparisons](reading/CONTEXT.md) retain the damaged clause about Lenin and Chicherin, the questioned radiogram number, and the possible continuation.

The Polish receiving staff typed the two sheets. The surviving typescript is in Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, folios 805–806, PDF pp. 105–106 upper. The image has `slambo`, `41990` at the opening and `41999` at the close. The two transcriptions of this copy retain 201 written groups, including both `SVEEL MESGP` and `SVEEL MESPG`. The cold pass found five group differences. [Page 105](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=105) · [Page 106](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=106) · [Catalogue](https://cyphersolver.com/solve/6818.html)

| Test with the fixed rank | Language score | Highest of 999 letter shuffles | Highest of 999 order shuffles |
| --- | ---: | ---: | ---: |
| Untouched first 1,002-position transcript | −0.608378233 | −0.572529235 | −0.570898814 |
| Selected 990-position reconstruction | 1.217944689 | −0.595949272 | −0.476985603 |

The direct screen also had a 0.35 threshold. The later 990 framing removes one repeated pair, adds a mask to each four-position group, then removes the padded all-dot group at normalized positions 181–185. The change is `1002 − 10 + 3 − 5`. The type shows the repeated pairs and four dots; the edits and pad placements are hypotheses. The [trace](reading/TRACE.tsv) maps the 990 output positions to the selected source. Among 176 saved layout trials, the best 999-position result is −0.282537327. Keeping the other repeated pair at the top cut changes two output positions and scores 1.210450604. The independent transcription under the selected treatment changes five output positions and scores 1.235441434. The controls on the preferred 990 layout condition on the choices explored with this dispatch in view.

## Offline replay

Use Python with NumPy and the matchable model inputs from the existing donor dossier in the DB repository. From this folder, set `DB_ROOT` to an absolute path to the pinned DB tree. The `model/` directory contains the donor’s builder and the exact hashes of its inputs. The model weights are generated outside this folder.

```sh
export GIT_NO_LAZY_FETCH=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c BUNDLE_SHA256SUMS
manifest="$PWD/model/source-hashes.txt"
(cd "$DB_ROOT" && shasum -a 256 -c "$manifest")
python3 -IB model/model.py "$DB_ROOT" ../313-marginal.bin
python3 -IB replay.py ../313-marginal.bin
(cd reading && python3 -IB freeze.py | cmp - FROZEN_SPANS.tsv)
```

The replay checks both donor file hashes against the saved PR head, rebuilds the selected stream from the indexed groups, inverts the permutation and checks the trace. It recomputes the two sets of shuffles for each stage, compares all 176 grid winners to the recorded outputs, and tests both transcriptions, the two repeat pairs, all 25 internal pad placements and the all-mask-group rivals. Two clean runs used little-endian macOS, Python and NumPy 2.0.2. The original 1,002 positions include 35 masks. The revised transcription keeps the length and has 37 masks. The [first tape](ink/first/6818.txt), [revised tape](ink/6818.txt) and [independent collation](ink/independent/COLLATION.tsv) remain separate.

## Prior work and attribution

Daniel Bourdeau’s catalogue registered and identified both wires. Its December 2026 vetting and the later documentary search found no exact earlier edition of dispatch 313. The contemporary Polish Red Cross journal published the underlying agreement. The 1965 documentary edition preserves Adolf Warski’s separate same-day letter. Craig Vander Galien’s related SALAMBO editions contributed period material to the scoring model. The Stomoniakov work by tttzqw with Gemini 4 Carbon provided the corpus, transliteration and precedent for ragged-column controls. [Earlier SALAMBO editions](https://cyphersolver.com/kopp1920.html) · [Stomoniakov method](https://cyphersolver.com/stomoniakov1921.html) · [Published agreement](https://jbc.bj.uj.edu.pl/Content/613051/NDIGCZAS018496_1920_019.pdf?handler=pdf#page=13)

GPT-6.3 Astra (high) recovered the donor rank on 467, designed and measured the initial transfer, and explored the 313 layouts. GPT-6.2 Sol (high) workers produced the first and independent image transcriptions, froze the projection-first Russian and English edition, and independently replicated the transfer and layout checks. A separate GPT-6.2 Sol (high) packaging pass verified the donor hashes and rebuilt and reran the numerical replay.
