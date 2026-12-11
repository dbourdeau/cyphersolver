# #1402: fixed-key transfer against the published song

**Claim level: candidate (reproducible experiment, not a new historical discovery).** The S1–S3-only fit recovered the exact filed permutation, including the pass-11 third-advance slip, without fitting any S4–S6 letter agreements. Against the unaltered published verses at fixed consecutive positions, the held-out agreement is 94/481 (19.54%). S4 is above all sampled permutation controls; S5 and S6 are not individually unusual. Thus the route is supported by incomplete but nonrandom literal transfer, not near-exact agreement across all held-out squares. This also reproduces the original filed verifier, separately.

## Frozen fit

The preregistration was committed before training (`c8b55729c`); the full key and train-only fitting/scoring implementation were committed before scoring (`66ad167b1`). Both are retrospective relative to the original discovery; the route family and segmentation were already published.

- Transcript: Anton Zaytsev, v3.4, SHA-256 `d73fe4926d23a002fa30ddc58aea095cbadb931877a964fe3630b1062ab1b2d2`. Published verses SHA-256 `a2d6357e0f83d98e2e85dde4ad95877c4d8e48892d4f7b6dd0fcb322e78d2373`. The normalized reference has 1208 letters including its title; the six blocks use the first 1014. No wording edits or reference offsets.
- Training candidates: 7,008 regular specifications, 6,976 distinct permutations. The unique best regular key scored 308/497, versus runner-up 205. Its S1, S2, S3 scores were 155, 104, 49.
- The slip stage considered 332 deviations, with 299 distinct keys including the regular key. The unique best scored 320/497 (runner-up 316); its S1, S2, S3 scores were 161, 104, 55. Both stages fit the missing-cell placements in training by exact deletion-only DP.
- Selected route: top-left, horizontal snake; ascending stride cycle of period 12 starting at 2; zero start shift. The selected correction is pass 11, advance 3, stride plus 1. Raw permutation SHA-256 `34456ea2224dc784e018496e6d7d4f55c93a5ea96b6d4bdb74c8dd715ba9c504`. Frozen artifact SHA-256 `c15955852f909ac2a00ade88b0069a475e7590d1cfa78c222a17f8079a396886`.
- Fitted missing cells, zero-based row-major: S1 [100, 111, 155], S2 none, S3 [0, 1, 9, 10, 15, 99, 101]. These maximize agreement under the restrictive literal model, not necessarily physical gaps. S1 agrees with the historical mask; S3 does not. Subsequent comparison to the filed key generator gave exact equality for both regular and corrected arrays.

## Held-out scores

| Square | Letters compared | Matches | Agreement | Without slip |
|---|---:|---:|---:|---:|
| S4 | 169 | 66 | 39.05% | 66 |
| S5 | 169 | 17 | 10.06% | 18 |
| S6 | 143 | 11 | 7.69% | 10 |
| S4+S5 | 338 | 83 | 24.56% | 84 |
| S4–S6 | 481 | 94 | 19.54% | 94 |

S6 lacks 26 cells. No training data identify their location. The primary pre-fixed convention was to place them at the end of the grid, not to infer a manuscript arrangement. With the historically filed two-row mask instead, S6 is 5/143 (3.50%), and the combined literal held-out score is 88/481 (18.30%). That is a **conditional** sensitivity result, not blind selection of S6 gaps. The complete-square S4+S5 result has no gap-placement ambiguity.

Mismatch positions below are one-based within the 169-position plaintext block, inclusive ranges. Missing cells are excluded from denominators. The numeric positions and all control statistics are also in [heldout_scores.json](heldout_scores.json).

- **S4**: mismatches: 3, 15, 62–81, 83–106, 108–132, 134–145, 148–157, 159–162, 164–169; absent: none.
- **S5**: mismatches: 1–4, 6, 9–24, 26–32, 34–38, 43–91, 93–95, 97–114, 116–122, 125–126, 128–159, 162–169; absent: none.
- **S6**: mismatches: 1–7, 9–22, 29–37, 39–48, 51–55, 57–62, 64–68, 71–74, 76–81, 83–84, 89–99, 103–106, 108–110, 112, 114–119, 121–122, 124–131, 133–139, 141–146, 148–152, 154–157, 159–161, 163, 165, 167–168; absent: 23–28, 49–50, 69–70, 85–88, 100–102, 113, 123, 132, 140, 147, 153, 158, 162, 169.
- **S6 (conditional filed gap)**: mismatches: 1–6, 10–25, 27–33, 37–45, 47–55, 58–74, 78–91, 95–104, 108–110, 112–114, 120–123, 127–132, 135–140, 142–169; absent: 7–9, 34–36, 56–57, 75–77, 92–94, 105–107, 115–117, 124–126, 133–134, 141.

## Controls

Each entry gives mean matches; largest match count; trials at least observed / trials; empirical upper-tail probability. All grid nulls preserve the same held-out letters, masks and target blocks, applying one shared randomized mapping to all three squares in each trial. For the Monte Carlo nulls the reported probability is the plus-one estimate. Zero among the exhaustive wrong-text shifts means none of these shifts, not an absolute probability of zero over all texts.

| Scope | Uniform permutations | Row/column shuffles | Wrong-text circular shifts |
|---|---|---|---|
| S4 | 15.24; max 31; 0/10000; 9.999e-05 | 15.25; max 32; 0/10000; 9.999e-05 | 12.65; max 27; 0/1014; 0 |
| S5 | 15.21; max 30; 3462/10000; 0.346265 | 15.21; max 31; 3525/10000; 0.352565 | 12.68; max 26; 142/1014; 0.140039 |
| S6 | 14.24; max 28; 8638/10000; 0.863814 | 14.32; max 28; 8694/10000; 0.869413 | 10.86; max 21; 527/1014; 0.519724 |
| S4+S5 | 30.45; max 55; 0/10000; 9.999e-05 | 30.46; max 54; 0/10000; 9.999e-05 | 25.33; max 44; 0/1014; 0 |
| S4-S6 | 44.70; max 69; 0/10000; 9.999e-05 | 44.79; max 69; 0/10000; 9.999e-05 | 36.19; max 58; 0/1014; 0 |

The zero-shift wrong-text control scored S4 19/169, S5 18/169, S6 5/143, totaling 42/481. It uses the first 1014 of 1625 normalized letters from [Zwei Königskinder (Erk, variant 1)](https://de.wikisource.org/wiki/Zwei_K%C3%B6nigskinder_%28Erk%2C_Variante_1%29), published in Ludwig Erk's *Deutscher Liederhort* (1856). This text is public domain. Its selected-letter SHA-256 is `6514504d8525eeacfac476f08bb1c35fa51874c73ad2fd933b6109d2dc7ba112`. The wrong-text shifts are a conditional control over this one song, not a sample of all songs. The aggregate contrast is driven by S4. None of these controls corrects for the historical search.

## Original filed verifier (separate retrospective replication)

A shallow partial/sparse clone of [dbourdeau/cyphersolver](https://github.com/dbourdeau/cyphersolver) at `76b9c3e37896722d8760e5c3a72a9e33a9263d7b` was used to avoid downloading unrelated large files. The command from its root was:

```sh
python3 targets/kaliningrad/contributor_craigvg/verify.py
```

It exited 0, checked the pinned verses SHA-256 above, and produced an alignment identical byte for byte to the filed alignment. The script SHA-256 is `1bb801a84e1fc40e9e509d85e7ffafe8c01d232eeae99ab083bd5fcdcb12f9db`. The unmodified verifier's counts are:

| Reference / key (filed) | S1 | S2 | S3 | S4 | S5 | S6 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| published regular | 155 | 104 | 43 | 66 | 18 | 5 | 391/978 |
| published corrected | 161 | 104 | 49 | 66 | 17 | 5 | 402/978 |
| reconstructed regular | 155 | 164 | 152 | 157 | 158 | 119 | 905/978 |
| reconstructed corrected | 161 | 168 | 158 | 163 | 164 | 124 | 938/978 |

The higher reconstructed totals rely on earlier wording edits and an unknown padded position, as well as historical gap placement. They do not measure fixed-position agreement with the published verses. The new literal fit used none of those edits.

## Relation to the rejected S2-only slip claim

Our own earlier review had rejected the claim of a *blind* S2-only slip test because the original search consulted S4/S5 and the corrected jump tied an alternative on S2. This run is different: the key itself was fitted from S1–S3; the two later complete squares and incomplete sixth square were never supplied to either optimization stage. S1–S3 break the training tie under this model. This is not prospective discovery-blind because the hypothesis, family, square segmentation and prior outcomes were known. Further, the literal held-out scores do not improve overall with the slip (94 vs 94); the earlier edited-reference slip statistic cannot be rehabilitated as blind by this test.

The data support the shared route under the fixed literal model (most clearly S4), but reject a claim of near-exact transfer to all six blocks of the exact published text. The strongest next step would be a separately dated, independently sourced historical version of the song with no fitted wording edits and independently established damage positions. If such a source failed to show high agreement with the fixed key, the near-exact literal-transfer claim would remain unsupported; it would not by itself refute the already reproducible retrospective reconstruction.

## Reproduce

See README.md.
