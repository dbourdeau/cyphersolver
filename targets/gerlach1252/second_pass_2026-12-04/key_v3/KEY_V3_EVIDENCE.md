# gerlach1252 key_v3: evidence (4 Dec 2026, second pass; frozen before any test page was decoded with it)

Malcolm McBratney's Code Breaking project, working with Claude (Anthropic). Historical text only.

## What key_v3 is

- `key_v3.tsv`: Julius Kohn's key of 1889 as in `key_v2.tsv` (sha256 b47062382f6c...8555). **No letter value changed**
  (letter and label columns identical to key_v2, checked by `diff`). Three shape notes added (4X, QQ, FE).
- `key_v3_rules.tsv`: five reading rules, R1-R5, that say how certain labels of the blind transcriptions are to be taken
  before lookup. Two are global and positional (R1 QQ, R2 ARW); three belong to one blind reader each (R3, R4 batch F; R4
  batch H; R5 batch N), because each batch had its own reader and the slips are that reader's naming of Kohn's signs.
  No rule uses the sense of a word: each condition is the label itself, the batch, or the next sign in the word.
- `decode_v3.py`: the decoder; it refuses to run if the md5 of the key, the rules or itself differs from
  `FREEZE_key_v3.txt`. With `--v2` it is a plain key_v2 lookup and gives the `decode_once.txt` letters (dry run on batch G:
  220 of 220 lines equal).

## How the rules were chosen (build pages only)

- Held out before building (`../work/TEST_CANDIDATES.tsv`, `DRAW_RULE.txt`, `TEST_PAGES.tsv`, `FREEZE_testlist.txt`,
  stamped 3 Dec 2026 14:24 UTC): ten test pages drawn with `random.Random(20261204).sample(rows, 10)` from the 101 pages of
  batches D-K, M-O with at least 100 sign tokens: pp.172, 93, 21, 76, 30, 47, 176, 43, 32, 98. Batch L (pp.110-119), the
  step-3 batch, is held out too.
- Evidence: `../scripts/slips.py` collects every slip the batch readings corrected or noted (decoded form -> intended form,
  1,236 pairs on build pages, 14 not located) and ties each changed letter to its blind label: `../work/build_slips.tsv`
  (1,314 rows). Counts per batch and label: label totals on build pages beside the slips.
- A rule was adopted only where (a) Kohn's sheet has the shape in the target letter's group and a look-alike explains the
  naming, (b) one crop on a build page shows the shape, and (c) either a position condition separates the uses cleanly
  (R1, R2, R5) or the reader used the label for the other letter in at least three quarters of its uses (R3 0.87, R4 H
  0.97, F 0.89).

| Rule | Label, condition | Read as | Build evidence | Crop |
|---|---|---|---|---|
| R1 | QQ not before a u sign | w | D 51 of 55 QQ are w; every QQ before u (G 19, I 31, J 14, M 1) is q | p.20 L13 'wan': barred rhombus, reader's note 'QQ/RH' |
| R2 | ARW before n/m sign | de | 94 'de' slips from ARW (I 78) | p.80 L01: g of 'steiget' vs SIG+7 of 'wider', 'den' |
| R3 | batch F: 4R | u | 244 of 282 (213 u, 31 v) | p.40 L01 'furgenomen': closed printed 4, flat foot |
| R4 | batches F, H: MM | s | H 31 of 32; F 33 of 37 | p.70 L02 'muesen': pi with flat overhanging top |
| R5 | batch N: FE not before h/k | r | 110 r slips; 159 such FE | p.161 L01 'drein': EUR with a light loop above |

Kohn's sheet crops (`crops/kohn_p260_*.jpg`, from key_v2/crops): w group rhombus and 3; q group triangle on stem and barred
reversed 3; u group PHI and printed 4; r group kite 4 and EUR; s group pi, pi with stem, h with bar, angular pi with stroke
(S3); g group o-bar-7 and '2e'; d group SIG and DQ; c group CC and 'fe'.

## Slips considered and not made rules (left for the images)

- r for z (E, 30 of 246 4R) and d for z (D, 31 of 256 DQ): no position condition separates them and the share is low.
- r for u in M (31 of 88) and N (46 of 218); g for k (ARW, 71, spread over nine batches); l for k (OL, 39); l for x (4L,
  21: Kohn's 4X); p for Latin q (SEVENX, F 19, H 18); u for l (O 14 of 143 4U); m/n, b/i, a/i: shares too low for a
  label rule, or the condition would rest on sense. These need the signs checked on the images, not a key rule.
- No Kohn letter value is wrong on this evidence; the recurring slips are reader naming (as key_v2/EVIDENCE.md found for
  pp.124-137).

## Images

Wellcome IIIF, plain GET, `https://iiif.wellcomecollection.org/image/b19695561_<scan>.jp2/full/2000,/0/default.jpg`,
scans 0023, 0043, 0063, 0073, 0164 (4 Dec 2026, HTTP 200). Crops in `crops/ev_*.jpg`. Read by one AI reader (Claude), not a
person.
