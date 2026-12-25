# LEDGER: ferrara1486valentini, every step in order (25 Dec 2026, UTC)

Each stamp folder in `verification/` holds MANIFEST.sha256, the RFC 3161 query and four replies (Sectigo, FreeTSA, DigiCert, GlobalSign) and an OpenTimestamps proof, made by the project's `stamps/stamp.sh` v1.4. Check one with `openssl ts -verify -data MANIFEST.sha256 -in MANIFEST.<tsa>.tsr -CAfile <ca>` (FreeTSA needs its own CA). All six were re-verified 4/4 on 25 Dec 2026 when this package was built.

| # | time (UTC) | step | stamp folder | manifest sha256 | result |
|---|---|---|---|---|---|
| 1 | before 02:46 | BRK-R1121: prior art on R1121; slip 46 (Vestigia 4011) found to be its decipherment | (BRK-R1121 stamp, not copied) | | not first; stopped |
| 2 | 02:46:31 | key and R1121 alignment frozen | cmp_freeze_key | d81de1958e1681af118a5cd37037f5658c79fb3f203e67edd55ad1e0ccebee6e | 4/4 RFC 3161 |
| 3 | 02:47:44 | R1119 transcription frozen (before any decode) | cmp_freeze_tx | 561b1dada3c5372f6c8e474c1e70bc04115bd48008a0e732329f2054f89d04af | 4/4 |
| 4 | 02:47-02:56 | one decode of R1119 with the frozen key; slip 9a opened afterwards; controls run | cmp_result | 5007f5c4639fda488471f940dd0f93233f86bf61e57b9518eea095a133b67199 | 111/138 = 80.4%; controls 0/5,000 x4 |
| 5 | 03:14:05 | blind transcription of R1119 by an isolated agent (DECODE images only) | blind | f4c4e653bb280bcdf64c6398a77708bf2ae752fc3140dec5a8d7b969753c6040 | 138 positions + 2 markers |
| 6 | 03:15:42 | label map blind -> ours frozen before alignment | align_map | d0b5faa3000b8c12be7eab37059c94cb1b907474fd0776a6877f3d5c796b4a51 | 9 weak lines |
| 7 | 03:16:46 | alignment and frozen key on the blind text | align | 70fdb86011ee6aeae794f30e7f64922594a4249e32aab52f8376b8efb63f8225 | 114/132 = 86.4% agreement; 97/138 = 70.3% |
| 8 | after 03:17 | FILE-FER-01: prior art completed (MDE III/IV, Cryptiana, Lasry, Cyphersolver, Zenodo, DECODE); package built | package stamp (outside this folder) | see package STAMP_LOG | |

Notes:
1. The blind stamp (5) lists the reader's 8 image crops; they are not in this package (DECODE: images not in the public domain), so those 8 manifest lines cannot be checked from here.
2. The cmp_result stamp (4) also covers the earlier CMP prior-art note and two scripts; `scripts/decode.py` and `scripts/controls.py` here are those scripts with paths changed and a header added, and they reproduce `controls/` byte for byte.
3. Second pass (EQ, PHI, f4x added; 118/138 = 85.5%) was computed inside step 4 and labelled; it is not a test.
