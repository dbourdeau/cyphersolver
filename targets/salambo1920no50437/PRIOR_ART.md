# Prior Art Audit: SALAMBO Radiogram (indicator 50437), 20 November 1920 (Catalogue #12137)

- **Catalogue check**: Catalogue `#12137` ("SALAMBO radiogram, indicator 50437 (20 November 1920)") is listed as unsolved in `catalogue.json`.
- **Repository check**: `git grep` across `origin/main:targets/*/profile.json` and live GitHub PR search (`gh pr list -R dbourdeau/cyphersolver --state all --search "12137"` and `--search "50437"`) returned zero existing target folders or PRs for `#12137` / indicator `50437`.
- **Sibling key**: `targets/kopp1920no627/key.json` (SALAMBO Key 50, indicator `50999`, width 26, recovered by `ajbeling`) shares the exact 2-digit SALAMBO keybook prefix `50` under the `KKLLL` rule documented in PR #3206 (`targets/kopp1920no737`). Applying `targets/kopp1920no627/key.json` unchanged to all 437 cells of `#12137` immediately yields coherent Russian plaintext with zero free parameters.
- **Historical literature**: No published decipherment of this 20 November 1920 Kopp/Skipek wire was found in `DVP SSSR` vol. III or WBH archival annotations; the Toruń intercept sheet (`I.301.8.660/7` p. 27, docket 2794) carries no contemporary interlinear plaintext.
