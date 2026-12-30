# Maj. Gen. S. B. Buckner's `THENAVYOURPRIDE` Cipher Telegrams (August 1863 and April 1864)

Two Confederate Vigenere cipher telegrams in NARA RG 109, War Department Collection of Confederate Records, Chapter II, Volume 235 (*Telegrams Sent, Department of East Tennessee and Western Virginia, April 1863 - September 1864*, `NAID 24621771`), frames `0154` (MS p. 149) and `0212` (MS p. 206, inverted on the ledger leaf). Together with the volume's earlier `MANCHESTERBLUFF` telegrams (`targets/johnston1863/addition_2026-12-30/buckner/`) and same-day `OURKENTUCKYHOME` telegrams (`targets/buckner1863kentucky/`), these two dispatches complete the third distinct cipher key preserved in Volume 235: **`THENAVYOURPRIDE`** ("The Navy Our Pride", 15 letters).

This pairing provides the **earliest known archival witness of `THENAVYOURPRIDE`** — active in Buckner's East Tennessee correspondence by **30 August 1863** and explicitly recalled eight months later on **28 April 1864** as *"the key in use last summer"* (sixteen months earlier than its previously documented January 1865 appearance in `targets/taylor1865/`).

## How the cipher works

Both telegrams use the standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, with `A = 0 ... Z = 25`) and the repeating 15-letter keyword `T H E N A V Y O U R P R I D E`, starting at offset `0` (`T`) for each telegram and advancing only on enciphered letters.

Worked example — `235-0154-aug30` (30 August 1863, Loudon to Mackall, MS p. 149):

| Pos | Ciphertext | Key (`THENAVYOUR`) | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| 1-4 | `U B V A` | `T H E N` | `U-T=B`, `B-H=U`, `V-E=R`, `A-N=N` | `BURN` |
| 5-10 | `B M G R A V` | `A V Y O U R` | `B-A=B`, `M-V=R`, `G-Y=I`, `R-O=D`, `A-U=G`, `V-R=E` | `BRIDGE` |

## What was happening

1. **`235-0154-aug30` (30 August 1863, Loudon, Tenn., to Gen. W. W. Mackall, Chief of Staff, Chattanooga):** On the very day Braxton Bragg ordered Buckner to evacuate Knoxville and fall back behind the Hiwassee River ahead of Ambrose Burnside's advance into East Tennessee (and the same day Buckner telegraphed Frazer at Cumberland Gap in `OURKENTUCKYHOME`, `targets/buckner1863kentucky/`), Buckner asks Mackall whether to **`burn bridge`** (printed pluralized as *"burn bridges"* in *OR* Ser. I Vol. 30 Pt. 4) and requests a ciphered word in Mackall's reply to authenticate the withdrawal order.
2. **`235-0212-apr28` (28 April 1864, Abingdon, Va., to Maj. Gen. John C. Breckinridge, Dublin, Va.):** On the eve of Crook and Averell's May 1864 Virginia and Tennessee Railroad raids (Cloyd's Mountain and Saltville), Buckner invokes Breckinridge's former Bragg-staff officer Maj. J. Stoddard Johnston — *"Maj. Stoddard Johnston knows the key in use last summer, use it on this"* — and enciphers his effective departmental strength (**`two thousand`** infantry, **`three`** brigades of cavalry, **`at most four thousand`** able to assemble at any one point). *Official Records* Ser. I Vol. 33 p. 1323 prints the decoded strength figures in clear while omitting both the cipher and the sentence naming Stoddard Johnston and "the key in use last summer."

## Transcription and blind check

Both telegrams were transcribed twice from enlarged grayscale crops of the high-resolution NARA scans (`8585x3360 px` and `8661x3390 px`, frame `0212` rotated 180 degrees upright). The second reader worked strictly blind without knowledge of the keyword or plaintext and listed every ink-allowed alternative before decoding (`work/readers.tsv`).

- **Blind second-reader first-choice image-only count:** **37 of 44 cipher letters (84.1%)** decode mechanically to exact English (`235-0154-aug30`: 10/10 = 100.0%; `235-0212-apr28`: 27/34 = 79.4%).
- **Settled mechanical count (resolving 4 doubtful shapes strictly within the blind reader's pre-listed ink alternatives):** **41 of 44 cipher letters (93.2%)** decode mechanically with zero smoothing (`235-0154-aug30`: 10/10 = 100.0%; `235-0212-apr28`: 31/34 = 91.2%). All **9 of 9 cipher words (100%)** are read as sense with 0 unread holes.
- **Confirmed clerk slips (3 single letters in `235-0212-apr28`, all kept verbatim in `transcription/235-0212-apr28.txt` and bracketed in `reading/235-0212-apr28.md`):**
  1. G01 pos 1: `K` for `M` (`KDS -> RWO`, read `[t]wo`).
  2. G03 pos 6: `K` for `R` (`HXZONK -> ATMOSM`, read `at mos[t]`).
  3. G03 pos 12: `F` for `P` (`KFRYLHRQ -> TXOUSAND`, read `t[h]ousand`).

## Transcription doubts

- `U/W/P/B/R/V` in `K_WIX` (`235-0212-apr28`, frame 0212, G02 pos 2) - read: `P` (decodes under key `I` to `H` in `THREE`); checked: image, decode, transcription; heavily inked overwritten glyph listed as `U`, `W`, `P`, `B`, `R`, or `V` by blind second reader, Pass 1 read `P`, and only `P` yields `THREE`.
- `W/U` in `KP_IX` (`235-0212-apr28`, frame 0212, G02 pos 3) - read: `U` (decodes under key `D` to `R` in `THREE`); checked: image, decode, transcription; blind second reader listed `W` or `U` and only `U` yields `THREE`.
- `W/U/H/N/V` in `_XZCNKTILGKFRYLHRQ` (`235-0212-apr28`, frame 0212, G03 pos 1) - read: `H` (decodes under key `H` to `A` in `ATMOST`); checked: image, decode, transcription; narrow Spencerian capital listed as `W`, `U`, `H`, `N`, or `V` by blind second reader and only `H` yields `AT MOST`.
- `C/O/E/G` in `HXZ_NKTILGKFRYLHRQ` (`235-0212-apr28`, frame 0212, G03 pos 4) - read: `O` (decodes under key `A` to `O` in `ATMOST`); checked: image, decode, transcription; faint glyph sitting on the vertical column line listed as `C`, `O`, `E`, or `G` by blind second reader and only `O` yields `AT MOST`.

## Prior art and verification

Both clear texts are printed in *Official Records of the Union and Confederate Armies* — `235-0154-aug30` in Series I Volume 30 Part 4 (`warofrebellion304unit`, reading `"burn bridges"`) and `235-0212-apr28` in Series I Volume 33 (`warofrebellion33unit`, p. 1323, omitting the Stoddard Johnston key line) — without mentioning the cipher or keyword. Credited to `contemporary`; this package contributes the archival cipher transcriptions, recovers the keyword match `THENAVYOURPRIDE` for August 1863 and April 1864, and documents Buckner's explicit reference to Stoddard Johnston's summer 1863 key.

Controls in `control.py` (using `lang/lm.py`, `en-modern`, order 4, `spaces=True`, with no target words hardcoded) confirm that `THENAVYOURPRIDE` at offset 0 overwhelmingly beats all 14 wrong offsets, six other Confederate keywords across every offset, and all 2,000 random 15-letter keys (`THENAVYOURPRIDE` per-char log-likelihood `-4.1758` vs 14 wrong offsets mean `-9.5169`, max `-7.9380`; six other Confederate keywords best `-8.0305`; 2,000 random 15-letter keys mean `-9.6154 +/- 0.6651`, max `-7.2938`, `z = 8.18`, `0/2000`).

## Remaining gaps

- **Three single-letter copybook/encipherment slips in `235-0212-apr28` (`G01 pos 1`, `G03 pos 6`, `G03 pos 12`):** Both visual readers confirm the written letters in NARA RG 109 Ch. II Vol. 235 (`blocker: needs-physical-access`). Locating Breckinridge's received copy in Dublin, Va. / Department of Western Virginia papers would settle whether they occurred at encipherment or copybook entry.
- **Human verification:** No person has yet compared the transcriptions and readings against the NARA page images (`blocker: needs-human-review`).
