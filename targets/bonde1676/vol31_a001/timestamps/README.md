# Timestamp tokens for vol31_a001 (stamps/stamp.sh: RFC 3161 Sectigo + FreeTSA, plus OpenTimestamps)

Each subfolder holds MANIFEST.sha256 (sha256 of the files stamped, by their names at stamp time), the RFC 3161 query and Sectigo reply, the OpenTimestamps file (submitted; Bitcoin confirmation pending at stamp time) and STAMP_LOG.txt. FreeTSA answered HTTP 500 every time, so there is no FreeTSA token. Image files (.png) are not in the manifests; their sha256 are in IMAGE_HASHES.txt, which is.

| stamp (UTC, Sectigo) | label | manifest sha256 | manifest name -> file in this folder |
|---|---|---|---|
| 2026-12-10 12:38:06 | FREEZE a001 transcription V31-01 + KEY_v10 copy | 3a9a9e76...f159 | a001_V31-01.txt, FREEZE_a001.txt -> transcription/; KEY_v10_frozen_copy.tsv -> ../despatches/keys/KEY_v10.tsv (byte-identical, sha256 46298112...9ca7) |
| 2026-12-10 12:39:48 | a001 ledger S/E/N + controls | 55a4e6e7...2b1d | dec_a001.txt -> decryption/; seg_a001.txt -> segmentation/; ledger_a001.tsv -> ledger/; controls_a001.txt -> controls/; STAMP_LOG.txt -> decode_ledger_controls_20261210T123948Z/covered/ (the log of an earlier attempt at 12:38:50 that got no token) |
| 2026-12-10 12:45:46 | prior_art (PRIOR_ART v1.2 + image hash) | 25c1d031...96a4 | both files in prior_art_20261210T124546Z/covered/ (the full prior-art record as stamped; ../PRIOR_ART.md is the a001 extract) |
| 2026-12-10 12:55:00 | a001 blind reader input (crops + brief) | d3750985...3d26 | READING_BRIEF.txt, IMAGE_HASHES.txt -> second_transcription/ |
| 2026-12-10 13:01:17 | a001 blind second reading | 6060869b...97cf | READING.txt -> second_transcription/ |
| 2026-12-10 13:01:42 | a001 first vs blind compare | befc8083...bd40 | COMPARE.txt -> second_transcription/ |

The decode was first stamped at 12:39:03 UTC (log: manifest 09f0422f...); that stamp's token was overwritten by the 12:39:48 stamp of the same folder (before stamp.sh kept earlier stamps), so 12:39:48 is the earliest token we can show for the decode. It covers the same dec_a001.txt.
The whole PR package was stamped again before filing; that token is in package_*/.
