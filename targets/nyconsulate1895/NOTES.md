# nyconsulate1895: key No. 381, Russian consulate in New York, 1895-1902 (catalogue 756)

NARA, RG 64, *Records of Imperial Russian Consulates in the United States, 1862-1922*, microfilm M1486, roll 83, target 2, New York consulate, box 124, file unit [571170362](https://catalog.archives.gov/id/571170362). Key No. 381 entered general service on 1 July 1895 (announced in Circular No. 4945, `nyconsulate1891`) and was called back by Circular No. 1201 on 31 December 1904 (`f.0774-0776`). All images are public domain, and none is committed here: text, frame numbers, and SHA-256 hashes only (`frames.tsv`, 27 frames).

## System and Relationship to Key No. 375

Key No. 381 uses the same `Lit. A` 24-column two-row bigram transposition and period-2 alternating three-digit code structure (Rank I / Rank II) as Key No. 375 (`nyconsulate1891`), with a completely distinct code table and one orthographic difference: Key No. 381 writes `щ` as two letters (`сч`, attested in `настоясчем` on `f.0791`, `извесчены` and `всеобсчее` on `f.0825`; the clear copy on `f.0848` writes `всеобщее` with `щ`, corrected in the round 13 claims review), whereas Key No. 375 has a single `щ` symbol. Across the 294 recovered codes (`147` Rank I, `147` Rank II, `0` code conflicts), three multi-code bigrams occur: Rank I `тч` (`601`, `607`), Rank II `ар` (`271`, `780`), and Rank II `е.` (`591`, `651`).

## Model Inputs, Human Oversight, and Holdout Protocol

All transcriptions, alignments, table reconstructions, and verification scripts were executed by Google Gemini models/agents under `impossiblebearclaw`'s orchestration between 2 Dec and 4 Dec 2026, with **no full human digit-by-digit re-check across all frames**.

1. **Seed and 190-code holdout table (`key381_pure_190.tsv`, local UTC `2026-12-02T17:35:51Z`):** Built strictly from three packets: the printed worked example (`f.0791-0792`, `109/109`), Circular No. 392 (`f.0849`, `B01-B02`, `48` codes; `k=41` quarantined), and Circular No. 6532 (`f.0823-0824`, `80` codes; `k=60` quarantined). Frame `0825` was withheld from `key381_pure_190.tsv`.
2. **Held-out check on Circular No. 5657 (`f.0818-0819` vs. `f.0825`) and `key381_v2_253.tsv`:**
   - `f.0823-0824` vs. example seed (`98` codes): **`14/14` (`100.0%`)**, `9,999`-perm shuffled-key null `p = 0.0001` (`19/19` vs. example+`0849`, `p = 0.0001`).
   - Held-out `f.0818-0819` vs. `key381_pure_190.tsv` across `B01, B02, B04, B05, B06`: **`32/32` (`100.0%`)**, `9,999`-perm null `p = 0.0001`.
   - Adding `f.0825` (`B01, B02, B04-B06`) yields `key381_v2_253.tsv` (`253` codes, `0` conflicts).
3. **Blind-first test of Circular No. 206 (`f.0847-0848`, 9 April 1902) and `key381_v3_294.tsv`:**
   - `f.0847` (`41` five-digit groups + `08` = `207` digits = `69` triples) was transcribed and tested blind against frozen `key381_v2_253.tsv` at `2026-12-04T17:28:21Z` (`f0847_blind_test.md`), **before** `M1486-0083-0848.tif` was downloaded (`2026-12-04T17:28:58Z`): `offset=0, parity=0` gave `25/69` (`36.23%`) coverage and Russian bigram `obs_ll = -2.7623` (`9,999`-perm shuffled-key `p_ll = 0.0009`).
   - Scored against the contemporary clear copy `f.0848` (`Au clair`), frozen `key381_v2_253.tsv` matches **`24/25` (`96.0%`)**, `9,999`-perm null `p = 0.0001`. The single difference is at `k = 59` (`II/043 = то` in cipher `второго` vs. `та` in fair copy `втораго`), a standard `-ого/-аго` genitive spelling variant.
   - Adding `f.0847-0848` (with `k = 59` quarantined) yields `key381_v3_294.tsv` (`294` codes: `147` Rank I + `147` Rank II, `0` conflicts).

## Sure-Word Rule (19 Nov 2026) and Probable Completions

Under the 19 Nov 2026 sure-word rule, any clerk slip, orthography variant, unvalued code, or model-supplied letter counts as a hole:

- **`f.0818-0819` Block 3:** `B03_R1` is written in ink on `f.0825` (`6/6` pure anchors); `B03_R2` is blank on `f.0825` and has `6/24` key-anchored letters (`0/4` complete sure words). The `R1`-clamped model completion `акого.-теперь-он-вступит` is strictly **probable**, not sure.
- **`f.0847` mechanical decode under `key381_v2_253.tsv`:** `25/69` triples (`50/138` characters) are filled mechanically with `0/14` complete sure words before consulting `f.0848`.

## Verification

```sh
python3 verify_key381.py
```

## Remaining gaps

- Circular No. 5657 (`f.0818-0819`) `B03_R2` is blank on `f.0825` (`6/24` letters anchored; completion is probable only).
- Circular No. 392 (`f.0849`) 6-triple tail `B03` (`k = 48..53`) is quarantined.
- `853` of `1,000` three-digit codes per rank remain unattested in these five packets; `f.0774-0776` (Circular No. 1201, 31 Dec 1904) uses a successor key.
