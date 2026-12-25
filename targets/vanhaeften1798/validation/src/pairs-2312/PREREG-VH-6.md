# PREREG-VH-6: van Haeften, the missing pairs of inv. 241 (written 2026-12-23 19:18:12 CET, before any transcription)

Seen before writing: contact sheets of views 14-45, 82-97, 270-285, 302-317, 478-502 at about 480 px a view (ciphers and clear copies located, clear copies not read as text), the folder's notes and frozen transcriptions of 8 Dec, and the frozen partial decodings of v0497. No score on any new pair is known.

## Hypothesis
The eleven pages said to have no clear copy are the ends of dispatches whose clear copy is beside them.
| piece | cipher | clear copy |
|---|---|---|
| N22, 27 Dec 1797 | v0018 R, v0019 L (new), v0021 | v0019 R, v0020 L (new) |
| N23, 3 Jan 1798 | v0034-35 (N23, known), v0041, v0042, v0039 | known (v0035, v0038) |
| N27, 3 Feb 1798 | v0090 R, v0091 L (new), [v0089 R: only 1000 px, left out], v0090 L (new), v0093 | known (v0091-92) |
| N31, 6 Jun 1798 | v0307-308 (known), v0310, v0311 | known (v0308-309) |
| NOV14, 14 Nov 1798 | v0482 R, v0483 L (new), v0484 | v0483 R (new) |
| NOV24, 23/24 Nov (year to be read) | v0497, v0498 L (new) | v0498 R (new) |
| **H, 16 May 1798, HELD OUT** | v0277, v0278 (repository) | v0276 R (new) |

## Files
Cipher and clear are copied by separate agents: a cipher copyist sees no clear copy, table or key; a clear copyist sees no cipher transcription, table or decoding. The clear copy of H is made by its own agent and is hashed, not opened by the operator until table v4 is frozen.

## Tests (script hae.py, hashed with this file; seed 1798; 200 controls)
1. **Pairing**, each piece, frozen table v3 (sure values only): share of groups with a sure value placed by `align` on the clear copy. Paired if the share is >= 0.80 and above all 200 tables with permuted sure values. For N23 and N31 only the new pages count, aligned after the known part.
2. **Extension**: v4 = `extend(v3)` on N26, N29-N34 (known) and the pieces of the table above that pass test 1, never H. Automatic rule, no value changed by hand.
3. **Held-out test of v4 on H** (one run): coverage by sure values >= 0.55; runs of 5+ letters found in the clear copy (one edit per five letters) >= 0.80; gap to the 99th percentile of permuted tables >= 0.40; at least 8 runs. All met: VALIDATED on H. Any missed: NOT VALIDATED, said first. The strict rate (no edit) and v3 on H are given beside it.
4. **New values alone on H** (sure in v4, not in v3): share of occurrences placed at their exact value by `align`, against 200 permutations of the new values. PASS if >= 0.60 and above the 99th percentile; under 10 occurrences: inconclusive.
5. Afterwards v5 = extension with H added, by the same rule. What H adds is untested and is marked so.

If the score, the bars, the held-out piece or the files of H change after its clear copy has been seen, the result is « not validated » and the first sentence says so.
