# Held-out test of the training key (9 Dec 2026): missed

This test predates the repository's `tools/holdout` convention and is not in its file format; its order of events rests
on the RFC 3161 stamp below and, for the plan, on local file times.

- Plan, written before the key (local file time 09:05:56 GMT): `frozen/PREREG_heldout.md`. Training set: 14 Aug 1775
  paragraphs 1-7. Tests: T1 the 24 Oct 1774 pair (primary), T2 14 Aug paragraph 8 (secondary; seen once in a trial
  alignment before the plan). Measure `frozen/code/heldout_measure.py`; pass mark S >= 0.70 and above the best of
  1,000 shuffled-value keys (seed 1775).
- Freeze: `frozen/MANIFEST.txt` lists eight files by the paths they had in the working folder; they are kept under
  the same paths in `frozen/` (`cd frozen; grep -v '^#' MANIFEST.txt | shasum -a 256 -c`). The SHA-256 of the manifest,
  666e1f28...195ef1fa, is the imprint of `frozen/MANIFEST.tsq` and of DigiCert's reply `frozen/MANIFEST_digicert.tsr`,
  time 9 Dec 2026 09:48:23 GMT (FreeTSA returned HTTP 500 twice). Verify:
  `openssl ts -verify -in frozen/MANIFEST_digicert.tsr -data frozen/MANIFEST.txt -CAfile <system roots> -untrusted frozen/MANIFEST_digicert_chain.pem`
  (verified OK on 9 Dec 2026 against the macOS root store).
- Inputs: `T1_tokens.txt` (the settled 1774 cipher), `T1_reference.txt` (the 1774 decipherment as frozen),
  `T2_tokens.txt`, `T2_reference.txt`.
- Results, run once: `RESULT_T1.txt`, `RESULT_T2.txt`, `RESULT_SUMMARY.md`.

| Test | Tokens | Coverage | S | Best control | Bar | Result |
|---|---|---|---|---|---|---|
| T1 24 Oct 1774 pair | 226 | 0.735 | 0.657 | 0.299 | 0.70 | missed |
| T2 14 Aug paragraph 8 | 77 | 0.792 | 0.677 | 0.396 | 0.70 | missed |

Rerunning the frozen script on the frozen files reproduces both lines exactly (`scripts/run_all.sh`). The key used to
read the 26 June letter is a later key built on all the pairs and corrected after an independent check; it has not been
through a held-out test of its own.
