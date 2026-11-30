# Penn LJS 51: do one correspondent's ciphers share an alphabet? (frozen test, negative)

Brice Dudout (with Claude agents), 28-29 Nov 2026. Input: Daniel Bourdeau's by-eye keys and shape descriptions,
`targets/ljs51corpus/keys_eye/*.json` at ff183e6da8 (by-eye keys from the compiler's plaintext, not independently confirmed).

## Prior art
Daniel answered "Shared alphabets? No" for five pilot chains from different correspondents (`keys_eye/REPORT.md`), and
NOTES.md ("known-keys") found no shared alphabet between distinct pieces. This test asks the narrower question left open:
within ONE correspondent's pieces (al-Mutarjim's ten chains as listed in NOTES.md, "People"), is the shape-to-letter
agreement higher than between unrelated pieces?

## Method (frozen before measuring)
- Manifest `freeze/MANIFEST_v1.sha256` (tools/holdout/freeze.py, PR #1014), sha256
  `1bc20dc3cec7cd6d8fd41ae298b16c883f08886d8687ec0b98cfc3196b748e17`, posted on issue #1023 (2026-11-28T23:28:05Z) before the run.
  The manifest also hashes `data/keys_eye/*.json` and `data/chains_all.json`: these are byte copies of
  `targets/ljs51corpus/keys_eye/` and `targets/ljs51corpus/chains_all.json` at ff183e6da8 (not duplicated here; copy them into
  `freeze/data/` to run `freeze.py verify`).
- Each shape description gets one coarse token from its text alone (`freeze/tokens.py`; `[mnemonic ...]` tags removed
  first, since their initials can echo the plain letter). Pair score = mean Jaccard of the dominant letters over shared
  tokens (>= 3 shared). Group delta = within-group mean minus group-x-rest mean. Null: 2,000 random subsets of the same size
  (seed 1010). Groups: `freeze/CORRESPONDANTS.tsv` (from the piece headings).
- Criterion, primary group (al-Mutarjim, 9 chains with a key; 12v.8 has none): p <= 0.01 AND within-group mean >= 0.50.

## Result (one run, `result/RESULT.json`)
Pool 182 chains, 14,169 scored pairs.

| group | chains | delta | within | p |
|---|---|---|---|---|
| **al-Mutarjim (primary)** | 9 | +0.024 | 0.074 | **0.060** |
| al-Jawlani | 7 | -0.006 | 0.045 | 0.59 |
| al-Ala'i as encipherer | 9 | -0.008 | 0.041 | 0.70 |
| compiler to al-Ala'i | 9 | -0.002 | 0.052 | 0.54 |
| Nur al-Din al-Baghdadi | 3 | -0.038 | 0.013 | 0.75 |
| all groups (label shuffle) | 37 | +0.010 | 0.053 | 0.088 |

Secondary variants: with letter-like tokens, al-Mutarjim delta +0.021, p 0.078; pairs at least 10 pages apart, +0.028, p 0.050.

**Verdict: no evidence.** No shared alphabet is detectable within al-Mutarjim's correspondence (or any other group): the
within-group agreement (7%) is close to that between unrelated pieces (5%) and far from the 0.50 a common key would give.
Daniel's "No" holds at the correspondent level. At most a slight, non-significant excess for al-Mutarjim (a habit of
reusing some shapes, not a key).

## Limits
Daniel's shape classes and descriptions were made knowing the plaintext. Descriptions are written chain by chain, so even
one alphabet used twice could be worded differently: the test is coarse, with no positive control. "No evidence" is not
proof of absence. The al-Mutarjim group mixes pieces he sent and pieces sent to him (Daniel's list).
