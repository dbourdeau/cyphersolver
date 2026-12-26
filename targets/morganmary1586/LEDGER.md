# LEDGER: morganmary1586, every step in order (25 Dec 2026, UTC)

Each stamp folder in `verification/` holds MANIFEST.sha256, the RFC 3161 query and four replies (Sectigo, FreeTSA, DigiCert, GlobalSign) and an OpenTimestamps proof, made by the project's `stamps/stamp.sh` v1.4. Check one with `openssl ts -verify -data MANIFEST.sha256 -in MANIFEST.<tsa>.tsr -CAfile <ca>` (FreeTSA needs its own CA). All twelve were re-verified 4/4 on 25 Dec 2026 when this package was built.

| # | time (UTC) | step | stamp folder | manifest sha256 | result |
|---|---|---|---|---|---|
| 1 | 03:40:15 | key frozen (KEY_MORGAN v1.0, md5 3e86fa75a208519a737dacfd27edec81) | cmp_freeze_key | d9da7e32e89b14771d13ddabbec219d2056a72b52baf61c86898f2ef185a0431 | 4/4 RFC 3161 |
| 2 | 03:43:44 | transcription H1-H5 and decoder frozen (md5 b2a542212f7312b32f3e0bab0ccdcfb3, 0394d2d381d0519912bc5b0fe78e9997) | cmp_freeze_tx | aa248d86546190d8898d2d3cb126b2de281daec86025a274cb5fbcdaa6a519b3 | 4/4 |
| 3 | 03:44:22 | reference (interlinear f. 217) frozen (md5 53db17cd6789a68ed2df7f40fe6da9d8) | cmp_ref | aaf9a5ce20b696029d9a670bf248818cc22600454fa8a5503645d36b1c63dd35 | 4/4 |
| 4 | 03:44:31 | one decode (figure of record) | cmp_decode1 | 84f7596dce763b0f30a290b8cab4b2e3b7aeaef59720f9ca69e175d3ed3a44b0 | 316/362 = 87.3% |
| 5 | 03:45:39 | controls | cmp_controls | 2d6a2b9de829d6cbed6cd3c156d973f5d5ae3905639f65892e937f6a09dbe723 | 0/5,000 x4 |
| 6 | 03:49:01 | prior art pass 1 | cmp_prior_art | 3870006563364249694db77977402f717826180658cc2a9fe2784399678a265c | no comparison found |
| 7 | 03:49:28 | comparison with interlinear and fair copy | cmp_align | b96ccf198e7a3fe2e483c4dc818a693dfc3719bd80a126862d6d5d983ee1dada | D1, D2 omissions |
| 8 | 03:50:07 | MQS-CMP-02 result (whole folder) | cmp_result | 0500a00bae604482b22a547d8236b74978ce5a6bd7f253a347e2f1aa8d88daf2 | 4/4 |
| 9 | 04:08:13 | blind transcription frozen, before opening our files | blind | 8c8865c1a405f094dda86d050bd418c691e9ed91f353effe6144a72ba7f52f7c | 4/4 |
| 10 | 04:09:12 | blind alignment and key on blind text | blind_result | 98163e6c93a5b7c5c4b65adbedebacc1c3160092dd583bf3da7aaed8baa92377 | 706/740 = 95.4%; 311/362 = 85.9% |
| 11 | 04:52:35 | independent outside literature check (separate Claude account, blind) | outside_check | 6c690621e87ef948b93865a14393467ec7a0f5f86c46d7d38603127760d1c5f8 | no comparison, no note of omissions |
| 12 | 05:04:54 | filing-day prior-art re-check | pa_filingday | 85890a286126e369abac2444c98ea3e32842d05fcf669edfce8fa8242456e6b1 | nothing new |
| 13 | after 05:05 | FILE-MQS-MORGAN package built and stamped | package stamp (outside this folder) | see package STAMP_LOG | |

Notes:
1. Stamps 1-8 cover the whole MQS-CMP-02 working folder; some listed files (image crops, scratch) are not in this package (no images), so those manifest lines cannot be checked from here. The files here that were frozen keep their md5s (key, transcription, decoder, reference).
2. Prior-art pass 2 (MQS-CMP-02b, Murdin, Boyd p. 266, Pollen, Hicks) was stamped in its own folder (about 03:56Z) and is copied in `prior_art/` without its stamp.
3. `scripts/decode_once.py` and `scripts/controls.py` are the frozen scripts unchanged; `scripts/compare_blind.py` is the blind reader's compare.py with paths changed. Each reproduces the stored output exactly (checked 25 Dec 2026).
