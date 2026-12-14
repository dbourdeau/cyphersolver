# Blind statistical validation: Cobham 1588 addendum

Two reproducible blind statistical tests run strictly on committed repository files (`lang/lm.py`, `lang/lexicons/en.json.gz`, `prabal_addendum/key.tsv`, `dudout/frozen/R849*_chiffre.tsv`, and `prabal_addendum/rows_R849*.tsv`) with zero external binaries or network downloads.

## Frozen key provenance and hashes

- **Original frozen key (`prabal-rje/branicki-1757`)**:
  - Commit: `b647718bcd3a8b373ccdddecad6a2e6afee02811`
  - Commit timestamp: `2026-11-23T22:19:06-05:00`
  - File: `cobham-1588/key.tsv`
  - SHA-256: `01de18106b3c8b1e1897bbebd0f54b3c68b65637c29f68c87f15d57cf0c75d6a`
- **Addendum key (`targets/cobham1588/prabal_addendum/key.tsv`)** (keeping `Y = r,y` and putting `m` under its own label `M`, `T = e`, `L = l,p`, `K = open`):
  - SHA-256: `6253457a37f30d7523d177e10d42f5e360f9e03ecec6a3646adf4c891dcfcb10`
- **Transcription diff table (`targets/cobham1588/prabal_addendum/transcription_diffs.tsv`)**:
  - SHA-256: `70840df4df012366095df8207b57918644f544b15c526899552e6e6d9eb5bc5c`
- **Committed repository lexicon (`lang/lexicons/en.json.gz`)**:
  - SHA-256: `0a58de21ea6ed2c3a5a4ee4e3db10a8d7f7d3fedcdeef59df2db1f7aad26e093`

Note on scoring model: the earlier check in `branicki-1757` used a local 49 MB 5-gram file (`en_lm5.bin`) not committed to this repository. Here both scripts build an exact, deterministic unspaced order-5 interpolated absolute-discounting character language model (`lang/lm.py` `DenseLM`, 24-letter early-modern alphabet `j->i, v->u`, `spaces=False`, `D=0.75`) directly from `lang/lexicons/en.json.gz` (400,000 frequency-weighted words, fixed seed `1588`). Because the model is unspaced, word-divider placement (`|`) cannot affect scores.

## Test A: untouched `dudout/frozen/R849*_chiffre.tsv`

Command:

```bash
python3 targets/cobham1588/prabal_addendum/scripts/test_a_dudout_frozen.py
```

Reads Brice Dudout's untouched pre-registered TSVs (taking his first sign choice for every `{a|b}`, zero edits). Compares:
1. **Baseline**: `T = t`, `L = l`, `Y = r/y`, `r = a`, `n` unmapped.
2. **`key.tsv` strictly (`Y = r/y` kept)**: adds `T = e` (f. 89r), `L = l/p`, `n = s/t`, `r = e/a`, keeping `Y = r/y`.
3. **Diagnostic (`May/June Y -> m`)**: same as (2) but temporarily mapping `Y -> m` pending `@bdudout`'s answer to Q1 on issue #921.

| Record | 5-grams | Baseline | `key.tsv` (`Y=r/y` kept) | Gain | Diagnostic (`Y->m`) | Gain |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R8490` | 201 | `-2.8147` | `-2.8192` | `-0.0044` | `-2.8407` | `-0.0259` |
| `R8492` | 291 | `-3.4424` | `-3.2467` | `+0.1957` | `-3.1975` | `+0.2449` |
| `R8495` | 204 | `-4.1793` | `-3.7201` | `+0.4592` | `-3.7665` | `+0.4128` |
| `R8496` | 155 | `-3.3982` | `-2.9580` | `+0.4401` | `-2.9376` | `+0.4606` |
| **Pooled** | **863** | **`-3.4673`** | **`-3.2109`** | **`+0.2564`** | **`-3.2126`** | **`+0.2548`** |

- **Monte Carlo controls (`key.tsv` strictly, `Y = r/y` kept, real `-3.2109`)**:
  - 1,000 exact polyphony-matched alphabet permutations (seed `2026`): mean `-6.5116 +/- 0.5973`, max `-5.1500`, **`Z = +5.53`** (`1000/1000` beaten).
  - 200 ciphertext shuffles (seed `2026`): mean `-4.8590 +/- 0.0853`, max `-4.6172`, **`Z = +19.32`** (`200/200` beaten).
- **Monte Carlo controls (diagnostic `Y -> m`, real `-3.2126`)**:
  - 1,000 alphabet permutations: mean `-6.5623 +/- 0.5808`, max `-5.1661`, **`Z = +5.77`** (`1000/1000` beaten).
  - 200 ciphertext shuffles: mean `-4.9099 +/- 0.0872`, max `-4.6919`, **`Z = +19.47`** (`200/200` beaten).

Why `R8490` drops slightly (`-0.0259`) under uniform `Y -> m`: on `R8490 C05`, `A h 7 Y` (`ther`) really uses `gamma = r`, while only `D 7 Y N O E` (`demnde`, missing `a`) uses upright hooked-stem `rho = m`. This statistically reinforces the paleographic observation that `Y` should NOT be globally redefined as `m` in the alphabet.

## Test B: scan-checked rows (`prabal_addendum/rows_R849*.tsv`)

Command:

```bash
python3 targets/cobham1588/prabal_addendum/scripts/test_b_scan_checked.py
```

Applies `prabal_addendum/key.tsv` strictly as written (`Y = r/y` kept, `M = m`, `T = e`, `L = l/p`, `K = open`) to the scan-checked rows generated from `dudout/frozen/` + `transcription_diffs.tsv`.

| Record | 5-grams | Order-5 LM / char | Gain vs Test A baseline |
| --- | ---: | ---: | ---: |
| `R8490` | 201 | `-2.8337` | `-0.0190` |
| `R8492` | 293 | `-3.0032` | `+0.4392` |
| `R8495` | 200 | `-2.7443` | `+1.4350` |
| `R8496` | 155 | `-2.9056` | `+0.4926` |
| **Pooled** | **861** | **`-2.9025`** | **`+0.5648`** |

- **Monte Carlo controls (strict `key.tsv`, `Y = r/y` kept, `M = m`, real `-2.9025`)**:
  - 1,000 exact polyphony-matched alphabet permutations (seed `1588`): mean `-6.5933 +/- 0.5711`, max `-5.1001`, **`Z = +6.46`** (`1000/1000` beaten).
  - 200 ciphertext shuffles (seed `1588`): mean `-4.8576 +/- 0.0935`, max `-4.5646`, **`Z = +20.92`** (`200/200` beaten).

## Caveats

1. Test A is a zero-leakage test on Brice Dudout's pre-registered transcriptions; Test B reflects the 36 documented diffs in `transcription_diffs.tsv` (which were checked visually on the 7,200 px scans after knowing the key, so Test B is a consistency check rather than a blind test of the diffs themselves).
2. A strong n-gram signal confirms alphabet coherence, not a complete reading: strict sure cipher-word coverage stands at 57/166 to 64/166 on untouched `dudout/frozen/` rows and 69/166 to 88/166 on scan-checked rows, well below 95%. The target class remains **decoded, not read**.
