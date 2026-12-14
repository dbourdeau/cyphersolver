# rigsarkivet_6163 (Catalogue #6163) — Notes

## Attribution & Dating Note

- **Sender and date are inferred, not explicitly signed on the leaf:** The surviving spread (`ArkivDigital AID v258798.b3850`, right page numbered `20`) lacks its opening header and signature. Attributing the letter to Swedish Commission Secretary **Joachim Fredrik Preis** (The Hague) writing to **H. G. von Müllern** (*Eders Excellentz*) in **1717** is an **inference** based on (a) its filing in Rigsarkivet Copenhagen, TKUA *Opsnappede svenske breve fra Store Nordiske Krigs tid* (Daisy `3137642`), vol. 5 bundle F (register entry naming Preis's 1717 Hague–Müllern correspondence), (b) its exact cipher match to von Müllern's 1715–1716 Royal Chancery 4-digit nomenclator in Riksarkivet `40006088`/`40006086`, and (c) internal references to Dutch neutrality, shipping to Sweden, and King George I / Hanover.

## Transcription doubts

- **Human check status:** Both independent blind transcriptions of `#6163` (`bare_A` vs `bare_B`, `99.52%` raw token agreement across 421 groups) and the training transcriptions of `40006088`/`40006086` were performed by AI vision sessions (`Gemini / Antigravity`). **No person has yet compared individual 4-digit cipher groups directly against the ArkivDigital or Riksarkivet scans.**
- **Bottom edge cropping:** The bottom lines of both left and right pages on `v258798.b3850` are tightly cropped/cut off in the available spread, and the preceding/following leaves of the letter (which carry the date and signature) were not available.
- **Scope of H1 and H2 holdout tests:**
  - **H1 (`RESULT_v1.json`, on `#6163` itself):** `lex = 0.1964` vs bar `0.35` (`z = +9.47`, `0/200` controls) — **`NOT VALIDATED`** against its own pre-registered bar.
  - **H2 (`RESULT_v2.json`, set up after H1 missed):** tested the exact same frozen `key_v1.tsv` on two untouched contemporary-glossed pages (`115L`, `132L`) of the sibling volume `40006088` (`char = 0.7883`, `z = +8.91`, `0/200` -> `VALIDATED`).
  - Therefore, H2 validates the key on its own sibling volume, while the reading of `#6163` itself rests on the continuous Swedish decryption rather than on a passed held-out test on `#6163`. Both DigiCert RFC 3161 timestamps (`14:37:59` and `14:52:45 GMT`) prove that the frozen files existed unchanged before `measure.py`, not human visual checking.

## Remaining gaps

- **67 unmapped cipher tokens in `#6163` (16.0% of 419 tokens) — blocker: `workable`.** Mechanical decode with glossed `W` codes is `271/419` (`64.7%`), rising to `309/419` (`73.7%`) with structurally derived `+1` homophones (`W+S`).
- **31 context-inferred / suspected null codes (`3000`, `4500`, `6000`, `7000`, `0009`, `8448`, `8999`, `9559`, `9988`, etc., tagged `I`) — blocker: `workable`.** Counted as holes until witnessed in glossed leaves or an archival key sheet.
- **Missing opening and closing leaves of `#6163` (date and signature) — blocker: `needs-physical-access`.** Requires access to the adjacent frames of Rigsarkivet Daisy `3137642` vol. 5 bundle F (ArkivDigital subscription or Rigsarkivet reading room).
- **Independent human sign check — blocker: `workable`.** No human has yet compared digits on `v258798.b3850` or `40006088` directly against the images.

## Escalation

1. **Archive/image access for adjacent leaves & key bundle:** Inspect the preceding/following leaves of `v258798.b3850` (vol. 5 bundle F) to confirm the exact date and signature of `#6163`, and check vol. 5 bundle E (*chiffernycklar*) or additional glossed leaves of `40006088`/`40006086` and *Diplomatica Hollandica* (`SE/RA/2109/I/27/341–348`) to witness the 67 open codes and 31 `I` codes directly.
2. **Human verification:** Spot-check a passage of `transcription_6163.txt` directly against `v258798.b3850` to record `outcome.human_check`.
