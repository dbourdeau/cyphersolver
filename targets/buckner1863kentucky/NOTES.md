# Maj. Gen. S. B. Buckner to Brig. Gen. J. W. Frazer, Loudon, 30 August 1863 (`OURKENTUCKYHOME`)

Two Confederate Vigenere telegrams (8 A.M. and 11 P.M., 30 August 1863) sent from Loudon, Tennessee, by Maj. Gen. Simon Bolivar Buckner (commanding the Department of East Tennessee) to Brig. Gen. John W. Frazer at Cumberland Gap, preserved in NARA RG 109, War Department Collection of Confederate Records, Chapter II, Volume 235 (*Telegrams Sent, Department of East Tennessee and Department of West Virginia, April 1863 - September 1864*, `NAID 24621771`), frame `0155` (MS p. 150). Earlier June-July 1863 telegrams in the same volume use `MANCHESTERBLUFF` and are consolidated under `targets/johnston1863/` (one folder per key, `MANCHESTERBLUFF`).

Both telegrams were already printed in clear in *Official Records of the Union and Confederate Armies*, Series I, Volume 30, Part 4 (pp. 568-572), without noting the cipher or key. Our contribution is transcribing the enciphered originals from NARA RG 109 and recovering the previously unrecorded 15-letter Confederate keyword **`OURKENTUCKYHOME`** — distinct from the published 17-letter phrase `MYOLDKENTUCKYHOME`, which fails on both telegrams.

## How the cipher works

Standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, `A = 0 ... Z = 25`), running continuously across the enciphered letters of each telegram starting at offset `0` (`O`) of the 15-letter repeating keyword `O U R K E N T U C K Y H O M E`. Clear prose does not advance the key.

Worked example — the 8 A.M. telegram (MS p. 150 bottom):

| Group | Ciphertext | Key slice | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| 1 | `V I C N` | `O U R K` | `V-O=H`, `I-U=O`, `C-R=L`, `N-K=D` | `HOLD` |
| 2 | `X U X` | `E N T` | `X-E=T`, `U-N=H`, `X-T=E` | `THE` |
| 3 | `A C Z` | `U C K` | `A-U=G`, `C-C=A`, `Z-K=P` | `GAP` |

In the 11 P.M. telegram (`CLUOV JTM IOLBWZI` + `SPRMYNMCQX`, 25 letters), the first 15 letters (`ORDER WAS GENUINE`) consume one full cycle of `OURKENTUCKYHOME` (`0..14`), and the final 10-letter group `SPRMYNMCQX` wraps back to offset `0` (`OURKENTUCK`) to yield `EVACUATION` with zero errors.

## What was happening

On 30 August 1863, as Maj. Gen. Ambrose Burnside's Union Army of the Ohio advanced into East Tennessee toward Knoxville and Maj. Gen. William S. Rosecrans threatened Chattanooga, Gen. Braxton Bragg ordered Buckner to fall back toward Chattanooga. That morning at 8 A.M., Buckner still instructed Frazer at Cumberland Gap to **"HOLD THE GAP according to my first instructions a week ago."** Later the same day, Buckner issued an evacuation order, which Frazer questioned; at 11 P.M. Buckner confirmed in cipher that **"ORDER WAS GENUINE"** and instructed Frazer to carry out his order of **"EVACUATION"** if no countermanding order arrived from Bragg by the following afternoon. Subsequent countermands kept Frazer in position until Union forces surrounded and captured the garrison on 9 September 1863 (*OR* Ser. I Vol. 30 Pt. 4, pp. 568-572).

## Transcription and blind check

Both telegrams were transcribed twice from enlarged native-resolution grayscale crops of `chapter-2-volume-235-0155.jpg` (`8585x3360 px`); the second reader worked strictly blind from ink alone (`work/readers.tsv`).

- **Blind second-reader first-choice image-only count:** **34 of 35 cipher letters (97.1%)** exact (`235-0155-8am`: 10/10 = 100.0%; `235-0155-11pm`: 24/25 = 96.0%).
- **Settled count (resolving 1 blind-listed ink alternative in `235-0155-11pm` G04 pos 6 `{W,N,M,U,TV} -> N`):** **35 of 35 cipher letters (100.0%)** and **7 of 7 cipher groups (100.0%)** exact with zero clerk slips.

## Prior art and verification

- **Prior print:** Both telegrams are printed in clear in *Official Records of the Union and Confederate Armies*, Series I, Volume 30, Part 4 (Internet Archive `warofrebellion304unit`), pp. 568-572, without mentioning the cipher or keyword; accordingly this target is classed `"already solved"` (`first_break: false`) with full credit to the contemporary decipherment and *OR* print.
- **Keyword novelty and supporting survey:** Satoshi Tomokiyo's *Cryptiana* survey, "Confederate Ciphers during the Civil War: Various Vigenere Keywords" (<https://cryptiana.web.fc2.com/code/civilwar4.htm>), lists the 17-letter phrase `MYOLDKENTUCKYHOME` for Preston, Samuel Jones, and Buckner in August 1863 (*OR* Ser. I Vol. 23 Pt. 2, p. 947), not the 15-letter `OURKENTUCKYHOME`. Notably, Tomokiyo also quotes two dispatches in which Buckner explicitly calls for "the new key" immediately before and after our 30 August 1863 telegrams: Buckner to W. W. Mackall (Chief of Staff at Chattanooga), Knoxville, 22 August 1863 — *"Use the new key if in cipher. Above sent in cipher."* (*OR* Ser. I Vol. 30 Pt. 4, p. 536) — and Buckner to Secretary of War James A. Seddon, Charleston, Tenn., 2 September 1863 — *"Use new key for cipher."* (*OR* Ser. I Vol. 30 Pt. 4, p. 587). These contemporary references to Buckner's "new key" corroborate the transition to `OURKENTUCKYHOME`. Testing `MYOLDKENTUCKYHOME` across all 17 offsets fails completely on both telegrams; `OURKENTUCKYHOME` at offset 0 recovers all 35/35 cipher letters exactly (`OURKENTUCKYHOME` per-char log-likelihood `-2.2087` vs 14 wrong offsets mean `-9.0781`, max `-8.3435`, beats `14/14`; `MYOLDKENTUCKYHOME` best offset `+2` `-4.4583`; `OLDKENTUCKYHOME` best `-3.0401`; four other Confederate keywords best `-7.1441`; 2,000 random 15-letter keys mean `-9.0601 +/- 0.7791`, max `-6.2423`, `z = 8.79`, `0/2000`).

## Remaining gaps

- **Human verification:** No person has yet compared the transcriptions and readings against the NARA page image (`blocker: needs-human-review`).
