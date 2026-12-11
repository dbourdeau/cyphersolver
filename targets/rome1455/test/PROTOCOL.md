# Transfer test of Prabal Gupta's R5523 key to R5535 and R5537 (written and frozen before any decoding)

9 December 2026. AI agent (lead) with one blind helper agent. Local only.

## Question
Does the key that Prabal Gupta recovered from the ciphertext of DECODE R5523 (ASMi Carteggio Sforzesco cart. 1598
no. 49; his `key/R5523_p1_key.tsv` in `targets/sforza1598/outside_prabal-rje_2026-11-19/`, upstream main 81b6a9c0),
applied unchanged, read R5535 (no. 61) and R5537 (no. 63), which Daniel Bourdeau's 14 Nov split puts in the same sign
family E?

## Key, unchanged
Prabal's labels are page-local, so his key is carried to shapes this way, with no use of R5535 or R5537:
1. Our blind helper transcribed R5523 in a neutral shape inventory (`blind/SIGNS.md`, `blind/R5523_blind.txt`)
   without seeing any key, decode or reading.
2. `map_labels.py` aligns that transcription with Prabal's label rows (positional on equal-length lines, then
   Needleman-Wunsch scored by label-shape co-occurrence) and gives each shape the majority value of the Prabal labels it
   aligns with (`shape_key_R5523.tsv`; 45 shapes; purity at or above 0.88 for every shape with 8 or more tokens except
   q+ 0.69). Prabal's values are copied unchanged; ties are not resolved by us (none affects a shape with more than one
   token except g, value r, 4 tokens, 0.25).
3. Shapes absent from R5523 decode as unknown ("?"); so do "#", "?" and Prabal's nulls.

## Transcriptions, settled before the freeze
- Reader A (lead agent): `R5535_mine_v0.txt`, `R5537_mine_v0.txt`, written with the helper's sign list but without
  opening the helper's transcription files.
- Reader B (blind helper, never saw a key, decode, reading or Reader A's files): `blind/R5535_blind.txt`,
  `blind/R5537_blind.txt`.
- Agreement before settlement (aligned positions): R5535 567/607 (0.934), R5537 563/637 (0.884) (`cmp_*_v0.txt`).
- Every difference was looked at on enlarged crops of the DECODE image (`img/settle/`, licensed, local) and settled
  by shape only (`SETTLEMENT_R5535.tsv`, `SETTLEMENT_R5537.tsv` list the places where Reader B's reading was changed;
  elsewhere B's reading was confirmed on the crop). Result: `R5535_settled.txt` (605 positions),
  `R5537_settled.txt` (630 positions).
- Decoding done before this freeze: none on these images. On 7 Dec (output/italian_campaign_2026-12-07/) a machine
  classifier assigned 35 provisional R5523 labels to the first line of the R5535 preview; that output was judged
  unusable then and was not looked at for this test.

## Rules fixed now
- Rule A (primary): every shape decoded by `shape_key_R5523.tsv`; shapes not in it are unknown. In R5537 the thin
  separator strokes `sl` (66; absent from R5523) are removed before decoding.
- Rule B (secondary, reported, not the pass): as A, but single marked variants decode as their base shape
  (mi, mb -> m; piu -> pi; btu -> bt; 3du -> 3d; eqd, eq2d -> dvt; q^ -> q).
- Score: mean conditional log probability per letter of a letter 4-gram model (add-0.01 smoothing) built from two
  Italian texts already on disk (`sources/raw/italian_lm_2026-11-13/`: Morosini 1588 dispatches, Manzoni), with
  u/v, i/j merged and no spaces; scored over runs of known letters.
- Null: 1,000 keys made by shuffling the values among the 45 shapes (same shape set, same value multiset), applied
  to the same transcription. Seed 20261209.
- Positive control: R5523 itself (blind transcription, same shape key, same null).
- **Statistical pass mark (per letter, rule A):** the score beats all 1,000 shuffled keys AND reaches the null mean
  plus half the R5523 control's gap (control score minus control null mean).
- **Reading mark (decides "read"):** the lead agent reads the rule-A decode as Italian (or Latin) of the 1450s-70s.
  "Read" needs continuous sense: at least three consecutive clauses that make sense together, or a name, place or
  date that the decode gives without forcing. Isolated fluent fragments are a miss. Statistical pass without the
  reading mark is reported as "key family confirmed, not read".
- A miss is reported as a miss. Anything changed after the freeze is labelled as after-freeze exploration.

## Frozen files
See `freeze/MANIFEST.sha256` (this file, the key, the mapping script, both settled transcriptions, the R5523 blind
transcription, the test script). Timestamp: RFC 3161 from DigiCert (`freeze/MANIFEST.tsr`), requested before the run.
