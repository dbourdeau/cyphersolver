# orlyk1713 — Notes

## Scope & Nature of Result

- **Method:** `key recovered based on adjacent plaintext` (not a new reading of an unread document). Both the 1713–1714 training letters and the 1723 Thessaloniki letter (`0141–0143`) carry contemporary Latin interlinear decipherments written directly above the cipher numbers in `Riksarkivet R0000481`. Because the interlinear Latin gloss is visible on `0141–0143` (and quoted in the reader logs), the transcribers saw the plaintext on the page.
- **What the RFC 3161 holdout proves:** `verification/MANIFEST_v1.sha256.tsr` (`2026-12-13T18:30:29Z`) proves that the frozen 1713–1714 key (`key_v1.tsv`, 308 entries) and 1723 holdout files existed unchanged prior to running `measure.py`. It does **not** prove human image checking or blind invisibility of the glosses on `0141–0143`.

## Transcription doubts

- **Human check status:** All training transcriptions (16 pages of 1713–1714), both transcriptions of `0141–0143` (`blind_reader_A_1723.txt`, `blind_reader_B_1723.txt`), and the zoom adjudication were performed by AI vision sessions (`Gemini / Antigravity`). **No person has yet compared individual cipher numbers directly against the Riksarkivet scans.**
- **Raw dual-reader agreement on `0141–0143`:** `452 / 455` (`99.34%`) exact token match. All 3 discrepancies occur in `0141L RUN_03`:
  1. **Token 7:** `256` (Reader A) vs `266` (Reader B) — adjudicated `256` (`re` in *deducere*).
  2. **Token 29:** `267` (Reader A) vs `261` (Reader B) — adjudicated `267` (`te` in *mediterranei*).
  3. **Token 30:** `52` (Reader A) vs `54` (Reader B) — adjudicated `54` (`t` -> `meditetranei`, whereas Reader A's `52 = r` yields `mediterranei`; flagged for human check against scan `0141`).

## Remaining gaps

- **18 open tokens in `0141–0143` (12 distinct codes not attested in the 1713–1714 training pages) — blocker: `workable`:**
  - Syllables (strict alphabetical slots): `107` (×1, *af* in *afflictam*), `160` (×5, *fa* in *familiae*, *fata*, *faci[le]*), `166` (×1, *fi* in *incifissum* / *incissum*), `170` (×1, *fu* / *tu* in *redactus*), `181` (×1, *ha* / *in*), `198` (×1, *io* in *maiore*), `224` (×1, *ny* in *Stanyan*), `281` (×1, *va* in *privatus*).
  - Nomenclator names/titles (400-series): `412` (×1, *Constantinopolem*), `444` (×1, *Portam* / Ottoman Porte), `452` (×2, *Rex Sueciae* / Swedish Majesty), `457` (×1, *Rex* / *Caesar* / proper name at start of `0143L RUN_01`).
- **Untranscribed 1713 pages (`0041–0042`) — blocker: `workable`.** Transcribing those two remaining glossed 1713 spreads could attest some of the 8 rare syllables above.
- **Independent human sign check — blocker: `workable`.** No person has compared cipher digits against the `R0000481` IIIF scans (`outcome.human_check` not yet populated).

## Escalation

1. **Human paleographic spot-check:** Compare `0141L RUN_03` (especially tokens 7, 29, 30) and a sample of training/holdout runs against `R0000481` scans to record `outcome.human_check`.
2. **Extend key from `0041–0042` or other Orlyk archives:** Check `0041–0042` in `R0000481` and Orlyk's unglossed letters in Swedish or French archives (e.g., *Diariusz* / *Diplomatica Turcica*) where this 1713–1723 key can be tested on genuinely unglossed cipher passages.
