# Timestamps

Each folder under timestamps/ is a byte copy of a stage folder (page images left out; they were never in the manifests), with its stamps/ (MANIFEST.sha256, MANIFEST.tsq, MANIFEST.sectigo.tsr, MANIFEST.freetsa.tsr, MANIFEST.sha256.ots, STAMP_LOG.txt). Every path in each MANIFEST.sha256 resolves inside its stage folder and its hash matches (checked with sha256sum -c before filing). FreeTSA answered HTTP 500 every time, so the .freetsa.tsr files are error bodies, not tokens; Sectigo answered HTTP 200 every time; OpenTimestamps proofs were submitted and are pending Bitcoin confirmation. Verify a Sectigo token with: openssl ts -verify -data stamps/MANIFEST.sha256 -in stamps/MANIFEST.sectigo.tsr -CAfile /etc/ssl/certs/ca-certificates.crt (OK for timestamps/s4_keyfreeze on 12 Dec 2026).

Maintainer note, 12 Dec 2026: the 14 MANIFEST.freetsa.tsr files (HTTP 500 error pages, not tokens) were removed, and the census with the stage copies s1_freeze and s2_census was moved to research/mazzini_epistolario_census_2026-12/. The top-level stamps/MANIFEST.sha256 still lists those files under their old paths, so it no longer verifies as a whole; each stage folder's own MANIFEST.sha256 still verifies where the stage is still here, and for s1_freeze and s2_census in the new folder.

| stage | label | made (UTC) | manifest sha256 |
|---|---|---|---|
| s0_kill | R3-019 prior art verdict CLEAR v1.0 | 2026-12-11T19:07:15Z | de19c5e9cb8591cf1c988cb4f65e7e40f74826332a82a33db8b86f491d7eb295 |
| s1_freeze | R3-019 census design freeze v1.0 | 2026-12-11T19:07:17Z | ecbf7497953f07ff9a4ef42c9dbb52f9e7060ae2e05580ed49c64e7cad2d1906 |
| s2_census | R3-019 census automated pass v1.0 + controls | 2026-12-11T19:08:53Z | a22a30c82f73001d0b7b002f3050479d269635182938e80842e45f2a974eb94b |
| s4_keyfreeze | R3-019 key + transcription freeze v1.0 | 2026-12-11T19:12:55Z | c9da0c084f68d7218ba7f8e8bd2d0c0fe0bde91dd060380fc136e3c1ef4c3897 |
| s3_transcribe | R3-019 page images hashes v1.0 | 2026-12-11T19:13:02Z | 3baf08e3aa1558dd9ae23b2a8a19ed910fb29b2c58c7086ec8a6d9e442ab4a38 |
| s5_decode | R3-019 decode results v1.0 (held-out + bare, figure of record) | 2026-12-11T19:13:51Z | 8d76b58561bbe2a8096924973caace55d14478c0bdb0e131b6279d23c63c565a |
| s6_emend | R3-019 key emendation v1.1 freeze (secondary) | 2026-12-11T19:14:10Z | 00eb81ce0d47cb2a85c6d64afbf192b645304dea71491213013901bbb6225267 |
| s7_compare | R3-019 comparison with clear-text names + L-band review v1.0 | 2026-12-11T19:15:21Z | 966b7a4983a17f737176d1ed26d264f7ea07c9dc80e58ad969732084dabb03c5 |
| s8_result | R3-019 RESULT v1.0 | 2026-12-11T19:15:49Z | d716aab218aedd21fe1456f5f4244c6d20717b7ad22a101a90281ea3068bb56d |
| blindread | R3-019 blind reading p216 p192 | 2026-12-11T19:18:30Z | 509e4e2d4954a08cfbf1744036ff37533a35424157b73108995901f71541d5a9 |
| s9_blindcmp | R3-019 blind vs frozen transcription | 2026-12-11T19:18:39Z | 6af1e82256725153aa1b2750a90effd9d042f9c0b3ff45ab6cf1ea9caa14cb12 |
| s10_priorart_live | R3-019 live prior-art (DECODE, Cyphersolver) | 2026-12-11T22:03:48Z | 579926ca6a3388e51e6e5d69ab2ad3cca6d1bd2546effb45b656953df9ad709e |
| s11_ledger_align | R3-019 ledger S/E/N p.216, blind alignment p.216/p.192, decoder re-run v1.0 | 2026-12-11T22:09:18Z | a5d4fe6e0efe19928051ebf0d19da98ddf9d8b8eea79a66d31c6801de7f0128c |

stamps/ at the top of this folder: the stamp of the folder as filed (made just before the push).
