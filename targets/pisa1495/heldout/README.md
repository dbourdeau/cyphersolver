# Held-out test of key A2

- `PLAN_keyA2.md`: the plan, written and hashed (sha256 43862182f994ba17a2f7b85079b7943da22217328e0dc8ae2add86b0c7559609)
  at 23:04 UTC on 25 Dec 2026, before the rebuild script was written. This copy differs from the hashed file only in
  that the model name is replaced by "an AI agent"; the paths it names (glossA/, glossA2/, countcheck/) are folders of
  the working copy, which is not included.
- `holdout_result.json`: the result as written by the build script (sha256 of the working file
  a2bb50e671cdc01eebc0e25eba8229fb2ef311a392a29be80e15fbdca86d49ad): 150 test units of f. 250, score 0.9133,
  200 shuffled keys mean 0.0518, best 0.3067; pass.
- The final key (key_A2_final.json in the working copy, sha256 029caeddd37f167fc2d03944fb94ccf2bf6e713cdc085f241884b812a2bae03c)
  was frozen at 23:27 UTC; `../key.tsv` holds the same values except R, which has a single glossed alignment and so no
  value under the plan.
