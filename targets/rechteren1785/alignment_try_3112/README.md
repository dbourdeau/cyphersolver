# rechteren1785: group-by-group alignment of R1039, attempt of 31 Dec 2026 (negative)

**Result: negative. No key is published.** This folder records one measured attempt and why it fails the protocol's own
threshold. Readings and statements below come from Claude models, with no human review.

## Problem

`NOTES.md` says of R1039 (Rechteren, 1785): "Not checked here: a group-by-group alignment of the cipher against the
decipherment." The contemporary decipherment is known, but the cipher groups are not aligned to it.

## Method

- A beam-search aligner (`main.py`, `bsearch2.py`, `align_c.py`, `beam2.c`) cuts the clear text into as many consecutive
  pieces as there are groups. Its prior comes from value lists of Dutch codes of the same family, and a repeated group is
  pulled towards the pieces its other occurrences take. R1039 is aligned jointly with R2052 and R2032: 8 runs
  (2 document orders x 2 priors x 2 directions, cap 1000); the piece of a group is the plurality of the 8 runs and its
  support is its number of votes (so pieces of neighbouring groups may overlap).
- Tuned on R1036 (true alignment known from the 1765 key); tried on R2051 and R2052.
- Input: 429 groups after splitting 5 merged lines, 1,413 letters of clear text. Marks (dots, bars) are part of the group type.
- The protocol (`PROTOCOL.md`, SHA-256 `7809a4b25a2f8527ebc2da028e59a22080addfaa606e8a208f19b200f59e5b6a`) was hashed
  before any computation. One measurement only.
- Declared: before the protocol, the author had compared by eye the last sentence of the clear text with the last groups.
  R1039 had been aligned with R2052 and R2032 in 8 runs.

## Tests and figures (`res/SCORE.txt`)

| Test | What it asks | Figure | Threshold | Outcome |
|---|---|---|---|---|
| A | masked occurrence of a repeated type recovered | 10/116; 200 controls: mean 1.88, max 5 | exceed all controls | met |
| B | same, only where both sides are unanimous (8/8) | 0 cases | at least 60% on at least 10 cases | **not met** |
| C | shared groups, letters aligned apart: same value? | 5/60; controls: mean 1.47, max 5 | none set | does not exceed the controls |

Rule 5 of the protocol needs A and B together, so the key is not usable and nothing is committed.

## Outcome

Of 302 group types: 0 attested, 0 probable, 2 single attestation, which are the first and the last group
(`52^.7^.` = "bij", `68^.9^.` = "faciliteeren"). That is not publishable as a key. The 116 repeated types stay open.
The full run output was not copied here (`res/key.json` and the hold-out files are in the working folder); only the score
and the frozen sources are kept.

## Hypothesis (not a finding): one code for R1039, R2052 and R2032

R1039 shares more marked groups with R2052 than chance predicts (24 against 7.5 expected) and with R2032 (15 against 6.6),
but not with R2051 (Wassenaer). This is an observation on the ciphertexts alone (`samecode.py`), and test C does not
confirm it. The earlier `parse_test.py` in the repository dropped the marks. A link with R1040 is not measured.

## What would unblock it

- Margin numbers of the last groups of the cipher lines, on DECODE images 5448-5449 (needs authenticated access).
- A trial on R1036 with a landmark every 14 positions: 56% of groups placed exactly without a lexicon specific to the key,
  78% with one.
- That needs a NEW hashed protocol, which must declare this first measurement as negative.

## Rerun

The compiled library is not included. Build `libbeam2.dylib` from `beam2.c` (for example
`cc -O2 -shared -fPIC -o libbeam2.dylib beam2.c -lm`; exact flags of the original build not recorded, untested here), then
`python3 -I -B main.py . out.json key 1000` (modes: `key`, `hold0`..`hold4`, `unlinked`, `shuffle`) and
`python3 -I -B score.py <dir of hold*.json and unlinked.json>`.

## Input files (not copied: they are already published, unchanged)

The scripts read these files; copy them next to the scripts under the short names on the left.

| Short name | Path in this repository |
|---|---|
| R1039_groups.tsv | targets/rechteren1785/R1039_groups.tsv |
| R1039_decipherment.txt | targets/rechteren1785/R1039_decipherment.txt |
| R2052_marked_groups.txt | targets/deswart1782/R2052_marked_groups.txt |
| R2052_known_pair.txt | targets/deswart1782/R2052_known_pair.txt |
| R2032_known_pair.txt | targets/deswart1782/R2032_known_pair.txt |
| R2051_marked_groups.txt | targets/deswart1782/R2051_marked_groups.txt |
| R1038_key_parsed.tsv | targets/deswart1782/R1038_key_parsed.tsv |
| R1040_transcription.txt | targets/deswart1782/R1040_transcription.txt |
| lx_petersburg.tsv | targets/toulon1803/key_item34313_stpetersburg.tsv |
| lx_spaen.tsv | targets/spaen1808/key.tsv |
| lx_reede.tsv | targets/reede1789/table.tsv |
| lx_words.txt | targets/berghman1803/scripts/lexicon.txt |

## Hashes

SHA-256 of `PROTOCOL.md` (hashed before the computation): `7809a4b25a2f8527ebc2da028e59a22080addfaa606e8a208f19b200f59e5b6a`.
SHA-256 of `res/SCORE.txt`: `198f698808f131bf7f317c7f63ea4d6fbb72259663f3bf533d8e6f7d2151f22c`.
There is no separate manifest file.
