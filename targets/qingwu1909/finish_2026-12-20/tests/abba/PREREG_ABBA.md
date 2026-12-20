# Pre-registration: the AB-BA page-pair law of the 午 book, tested against item 8 (20 Dec 2026)

Written by an AI agent (Claude Opus 5.5) for Andrew Beling before the test was run. The script `abba_test.py` is frozen with this file (`MANIFEST.sha256`).

**Claim under test** (Jason Yao, issue #2190): each Wu page AB is paired with its digit-reversed page BA, and the pair holds a run of the standard telegraph code (CTC) order, so that the CTC code of a character predicts the page pair of its Wu code.

**Training data**: frozen K1 (`frozen/K1_wu_key.tsv`, grades A and B), built from telegram 267 and its clear copy only, never from 7142 or item 8.

**Test data**: primary, every K3 entry (`data/K3_wu_key.tsv`, 7142 aligned with item 8) whose code is not a K1 A/B code and whose character has a CTC code (Unihan kTaiwanTelegraph, then kMainlandTelegraph). Secondary, Jason Yao's `item8_parallel` values not in K1 or K3 (he may have chosen some with code order in mind, so this set is reported but does not decide).

**Rule**: for a test character with CTC code c, take the K1 entry (another character) with the nearest CTC code (ties to the lower); its Wu page is the prediction. Pair score = share of test codes whose actual page AB has the predicted page in {AB, BA}. Page score (exact page) is reported too.

**Controls**: (1) shuffled key: 1,000 permutations of K1's code-to-character assignment, seed 20261220. (2) mirror-specific: 1,000 random perfect matchings of the 100 pages used in place of AB-BA, with the real K1.

**Pass marks**, fixed now: the page-pair prediction passes if the primary pair score is at least the shuffled-key maximum and at least three times its mean. The mirror itself (AB with BA rather than any pairing) passes only if the primary pair score is above the maximum of the 1,000 random matchings. Under 20 primary test codes: undecided.

**What a pass means**: that the page pair of an unknown code can be predicted from the CTC order. It does not make any single code-order value read: a page pair holds up to 200 characters, and the character is then chosen by sense. Values resting on code order stay holes under the repository's rule whatever the outcome.
