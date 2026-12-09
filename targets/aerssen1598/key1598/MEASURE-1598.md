# Aerssen 1598 key: reconstruction and pre-registered measurement (9 Dec. 2026)

## Why
The published 1601 key failed a pre-registered test on the 10 Aug. 1598 worksheet (scan 0031): S = 0.607 (`../measure/MEASURE.md`).
The 1598 key was therefore rebuilt from the contemporary decipherments filed with Aerssen's other 1598 letters in inv. 2016.

## Order of work (all files hashed; timestamps are RFC 3161 DigiCert tokens verified with the chain in measure/tsa-chain.pem)
1. Map of the file (`measure/CARTE-2016.tsv`): structure only, made by an agent told not to copy any gloss or value. It found glossed
   cipher in the letters of 7, 13, 19 June (decipherment lists keyed by reference letters, scans 0007-0008 and 0015-0016),
   14 July, 10 Aug. (with the worksheet), 11 Sept. and 9 Oct. (interlinear glosses).
2. Reservation (`measure/RESERVATION-1598.md`, token 2026-12-08 23:31:41 GMT): letters of 13 and 19 June 1598 with their lists
   (scans 0012-0020) set aside before any key work. Neither I nor the training agents opened those scans.
3. Training (`train/`): three Opus agents transcribed and segmented the glossed letters of 7 June, 14 July, 10 Aug. (incl. scan 0031),
   11 Sept. and 9 Oct. into token = piece pairs (instructions `measure/CONSIGNE-ENTRAINEMENT.md`): 1,159 pairs.
   `build_key.py` takes the majority value per label (alternatives attested ≥ 2), 149 labels; 50 further labels fall back to the 1601
   key (marked `repli1601`). Leave-one-letter-out checks on the training letters (diagnostic, before freezing): 0.847 (7 June),
   0.615 (14 July, poorly legible glosses), 0.854 (Aug.-Oct.); the scoring script was adjusted on these before freezing
   (ℓ = k as in the 1601 key; abbreviated titles; bar-less fallback).
4. Pre-registration (`measure/PREREG-1598.md`, sha256 3a0a42c9…52efb, token 2026-12-08 23:53:25 GMT): frozen key, alias table, scripts,
   instructions and training files hashed; one run; PASS if pairs ≥ 60, S ≥ 0.85 and S ≥ best of 200 controls + 0.30.
5. Reserved transcription: a fresh Opus agent, blind to the key, saw only scans 0012-0020 and segmented the contemporary list sentences
   onto the tokens (`measure/PASSAGES-RESERVEE.tsv`, sha256 7e795724…e569).
6. Single run of `mesure_1598.py`: **655 pairs, S = 0.873; controls (200 permutations of value sets, seed 1598) max 0.090, mean 0.011.
   PASS.** (`measure/RESULTAT-1598.txt`)

## Declared deviations and limits
- The 1598 key is partial: labels absent from training keep 1601 values; words using them are read as probable.
- Most failures in the measurement are notation differences between transcribers (the reserved agent wrote the ∂-like signs as
  d / delta / delta^ / 88, where training used 8 / delta), and homophones: k^ = pe and ri, 38^ = fe and fo, 60 = u and us
  (`measure/POSTHOC-RESERVEE-echecs.txt`, post hoc, indicative).
- The segmentation of list sentences onto tokens is itself an inference by the transcriber; its errors count against the key.
- Agents' working instructions and file names are in French.
