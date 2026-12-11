# Pre-registered single measurement on scan 0031 (NA 3.01.14 inv. 2016): result FAIL

Question: does the published `targets/aerssen1601/key.tsv` key read Aerssen's 1598 cipher? The key is used as published and frozen. It is
supplemented with the 11 hypothesis values from the 24 Sept. and 30 Oct. readings (`HYPOTHESES-H11.tsv`). The test portion is a
contemporary 1598 decipherment kept out of everything. Scan 0031 was never displayed before the timestamp.

## Frozen before the measurement
- Pre-registration note: sha256 `1969b56a313c080869cfc602dcad1a6b48dce61399f7f1d5ea2fc0823df659ef`. The note is in French; it is not
  included here and is available on request. The RFC 3161 token is from DigiCert (`PREREG-0031-digicert.tsr`, request
  `PREREG-0031.tsq`), stamped 2026-12-08 23:10:34 GMT. It was verified with the token's chain, TSA responder → DigiCert Trusted G4
  TimeStamping RSA4096 SHA256 2025 CA1 → DigiCert Trusted Root G4: `Verification: OK` (`VERIF-HORODATAGE.txt`, `tsa-chain.pem`).
- Frozen files named in the note (sha256): key `53176811a142294effa86b858fc514c79455fc7fc32f70ce10d58fa7bef347a1`, hypotheses `0af9a7ec135d57a578e26a72b3236b83d38d86163518d12b84497feb34723bf0`, notation aliases `3274ba62d431f399d2b8b8623f9c6a5ba9315103ede5b4e67827809aa897fd53`,
  script `mesure_0031.py` `421e2e6f782dd37832cbb39a8c0a39bf7e192cf63d78c9f4eba510270b59c60f`, and the blind transcription instructions `b2c37197761cde3dfa1f9105463318bfae87c53733bec3a21f1550ae6fa57d2c`.
- Test portion: every cipher-token ↔ contemporary-gloss pair on scan 0031, transcribed by one blind Claude agent that did not see the
  key (`PAIRES-0031.tsv`, sha256 `b5ce4903b203084b7742d4562d288ac08464605ddbe45c8ca750937fb966229c`, frozen before the single run).
- Score S: the share of pairs whose gloss equals one of the key's alternatives, after normalisation (see the script header).
  Controls: 200 permutations of the value sets among labels, seed 1598.
- Pass rule: at least 60 pairs, S ≥ 0.85, and S ≥ max(control) + 0.30.

## Result (single run, 2026-12-08 23:16 UTC)
- 135 pairs scored; 60 excluded because their gloss covers an earlier token.
- **S = 0.607**. The control maximum is 0.067 and its mean 0.010. **FAIL**: below 0.85, although the margin over the controls is 0.54.
- Key alone, without the hypotheses: 0.607. None of the 11 hypotheses is attested on 0031. Two are contradicted: eps^ is glossed *quat*
  where the hypothesis gives *ma*, and eta is glossed *mil* where it gives *ie*.

## Declared deviations
1. **Partial prior knowledge of scan 0031.** `CONVENTIONS.md` of aerssen1601 lists about 70 values "1598, slip on 2016 scan 31", and I
   had read it. Only one of those values was used in the readings (1^ = ga), and it was kept out of the hypothesis file. Two
   hypotheses contradict the slip values. The expected bias therefore runs against a pass.
2. **Scan 0031 is the 10 August 1598 worksheet.** The pencil date on the slip is 10-8-1598; it is not the 11 September letter. The
   portion was defined as "scan 0031, whatever letter".
3. **Grouped glosses and gloss spellings cost points.** Letter glosses that span several tokens were credited to the first token,
   which counts as a miss. The frozen normalisation also drops the long s (ſ) instead of mapping it to s. Both rules were frozen and
   are kept. Recounted post hoc (one-word glosses only, ſ→s, `POSTHOC-0031-labels.tsv`), the agreement is 83/127 = 0.654. This is
   indicative only and is not a result.

## Interpretation (fixed in advance)
The result is a fail with a large margin over the controls. It is the same system, but the 1598 key differs from the 1601 key on a
number of values, for example 8, 2, 7^, 9^, 10, eps^, alpha^ and c (see `POSTHOC-0031-labels.tsv`). No hypothesis is validated.
Words in the 1598 readings that depend on labels contradicted on 0031 with no agreement have been downgraded from certain to
probable.
