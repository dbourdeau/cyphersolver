# Keys: naples1745 (BL Add MS 20620), v1.0, 24 Dec 2026

The keys are now published with the target. They were withheld until every letter had a blind second reader (done 24 Dec 2026: 56 of 56 records). Before that they were held back under a SHA-256 hash commitment inside a stamped package, so anyone can check that these are the same files that existed at the stamp time.

## Files

| File | What it is | Rows |
|---|---|---|
| `key_A_v1.0.tsv` | System A key v1.0, frozen 22 Dec 2026 12:38:34 UTC, built from R8142 to R8145 only | 57 (43 two-digit, 14 four-digit) |
| `key_A_v1.1.tsv` | System A key v1.1 = v1.0 plus 39 values, frozen 13:25:04 UTC | 96 (54 two-digit, 42 four-digit) |
| `key_BC_v1.0.tsv` | System B/C key v1.0, frozen 22 Dec 2026 15:42:47 UTC (file name carries the Brisbane date, 23 Dec) | 110 (61 two-digit, 49 four-digit) |

Columns: row, group, value, group_kind, confidence, evidence. Every row has an evidence line. A v1.0: 43 of 57 rows quote the evidence written in the frozen key file; A v1.1: 82 of 96 do. Every row also has a measured line (uses in the training text and up to two decoded words). B/C v1.0 rows have the measured line and, for single letters, the solver note. Counts by script, 24 Dec 2026.

The machine-readable frozen keys that the decoders load are in `work/`:

1. `work/S2_01/K1_key/S2_01 key INTERNAL v1.0 22Dec2026.json` (key A v1.0)
2. `work/S2_02/K2_key_v1.1_proposal/S2_02 key INTERNAL v1.1 PROPOSAL 22Dec2026.json` (key A v1.1)
3. `work/S2_BC/K2_key_frozen/S2_BC key INTERNAL v1.0 23Dec2026.json` (key B/C v1.0)
4. `work/S2_BC/K3_key_v1.1_proposal/S2_BC key INTERNAL v1.1 PROPOSAL 23Dec2026.json` (B/C v1.1 proposal, not applied to any figure)

"INTERNAL" in the file names is kept: renaming would break the scripts and the hashes.

## The keys match the commitment

The commitment is in `../KEY_COMMITMENT_v1.0_original.md` s.2 (the file was called KEY_WITHHELD.md in the stamped package; its text is unchanged). That package was stamped on 23 Dec 2026 09:52:13 UTC, manifest SHA-256 ea3a6732aaab03a1ec98546bcd732870f2b9eb98d7f63dd5dae511ff42536ede, 4 of 4 RFC 3161 tokens verified again on 24 Dec 2026.

`sha256sum` run on these files on 24 Dec 2026:

| File here | SHA-256 now | Committed | Match |
|---|---|---|---|
| keys/key_A_v1.0.tsv | a785cc51e5c14571816d7724ac241e0338186591eaa0ab7e31eccbe2ca10c704 | a785cc51e5c14571816d7724ac241e0338186591eaa0ab7e31eccbe2ca10c704 | yes |
| keys/key_A_v1.1.tsv | 651569c7ea514f010a843ec776b9ed68ac7cb347e033b84f88e1bc6ad497af10 | 651569c7ea514f010a843ec776b9ed68ac7cb347e033b84f88e1bc6ad497af10 | yes |
| keys/key_BC_v1.0.tsv | 51ab4637f371e427dcaec0a87b7e5dbee8512d52415f752408aa1df9eb0fbaef | 51ab4637f371e427dcaec0a87b7e5dbee8512d52415f752408aa1df9eb0fbaef | yes |
| work/S2_01/K1_key/...v1.0 22Dec2026.json | a7ba600eaad1ac05c276b688553e57a69d3748418cc727479d32ebd4a1cc3b21 | a7ba600e...1cc3b21 | yes |
| work/S2_02/K2_key_v1.1_proposal/...json | 24779a62a8c19153f6cfc650dbfc018bcc48026f66f6f82a3fc2bf0d28251003 | 24779a62...28251003 | yes |
| work/S2_BC/K2_key_frozen/...json | 552b06a6750cbae644f78c5f16df4a795fa90e67471ac058988154cf868284e0 | 552b06a6...868284e0 | yes |
| work/S2_BC/K3_key_v1.1_proposal/...json | 1e2ebcf5f6ac848dc7b8c82c14a50567ce25d1f2b0b7107a822a84ed01d65f68 | 1e2ebcf5...d65f68 | yes |

To check: `sha256sum keys/*.tsv work/S2_01/K1_key/*.json work/S2_02/K2_key_v1.1_proposal/*.json work/S2_BC/K2_key_frozen/*.json work/S2_BC/K3_key_v1.1_proposal/*.json` from this folder.

The TSV files keep their first line, "# PRIVATE. ...", from the time they were withheld. Editing it would change the hash.

## Reproduce one decode

From `work/S2_01/D1_decode/`:

```
python3 -I -B decode_v1.0.py "../K1_key/S2_01 key INTERNAL v1.0 22Dec2026.json" "../T2_heldout_transcription/S2_01 held-out transcription v1.0 22Dec2026.txt"
```

On 24 Dec 2026 the output was byte-identical to `decode_firstpass_INTERNAL_v1.0.txt` (SHA-256 57e0de52dcca7e280a723a98021c61309af7cb9a9a399baaefd2bf0954ea08a5 for both).

AI-checked; no person has checked this by hand.
