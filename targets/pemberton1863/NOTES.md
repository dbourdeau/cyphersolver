# Lt. Gen. John C. Pemberton's Vicksburg Campaign Cipher Telegrams (February-April 1863)

Five Confederate Army Vigenere cipher telegrams sent from Jackson, Mississippi, by Lt. Gen. John C. Pemberton (commanding the Department of Mississippi and East Louisiana) during the Vicksburg Campaign between 28 February and 17 April 1863. One appears in NARA RG 109, War Department Collection of Confederate Records, Chapter II, Volume 57 (*Letters and Telegrams Sent, Dept. of Mississippi and East Louisiana, 1862-1863*, `NAID 18220719`, frame `0241`, MS p. 467), and four appear in Chapter II, Volume 60 (*Letters and Telegrams Sent, Dept. of Mississippi and East Louisiana, 1863*, `NAID 19082026`, frames `0073`, `0106`, and `0132`, MS pp. 138-139, 205, and 256).

Across the five telegrams there are **272 cipher letters in 44 manuscript groups (61 cipher words)**, all enciphered with the Confederate Army Vigenere keyword **`MANCHESTERBLUFF`** (15 letters). Two of the five telegrams — Pemberton to Maj. Gen. W. W. Loring on 3 April 1863 (`60-0073b-loring`, 100% cipher) and Pemberton to Maj. Gen. C. L. Stevenson on 11 April 1863 (`60-0106-stevenson`) — were not found in *Official Records of the Union and Confederate Armies* Series I Volume 24 Part 3 or web searches, making them newly read Vicksburg campaign dispatches.

## How the cipher works

All five telegrams use the standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, with `A = 0 ... Z = 25`) and the repeating 15-letter keyword `M A N C H E S T E R B L U F F`, beginning at offset `0` (`M`) for each telegram and advancing only on enciphered letters (interspersed clear prose and the numeral `24-` in `57-0241-gardner` do not advance the key).

Worked example — the opening of the unpublished 3 April 1863 telegram to Maj. Gen. Loring (`60-0073b-loring`, MS p. 139):

| Group | Ciphertext | Key slice | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| 1 | `U` | `M` | `U-M=I` | `I` |
| 2 | `A Z` | `A N` | `A-A=A`, `Z-N=M` | `AM` |
| 3 | `G E T W V X Z O R` | `C H E S T E R B L` | `G-C=E`, `E-H=X`, `T-E=P`, `W-S=E`, `V-T=C`, `X-E=T`, `Z-R=I`, `O-B=N`, `R-L=G` | `EXPECTING` |
| 4 | `G T W Q` | `U F F M` | `G-U=M`, `T-F=O`, `W-F=R`, `Q-M=E` | `MORE` |

A notable systematic encipherment quirk appears on both 3 April 1863 telegrams (`60-0073a-stevenson` and `60-0073b-loring`), entered in the ledger on the same day: in all six non-trivial occurrences of plaintext `A` (where the key letter is not `A`), the clerk wrote ciphertext `A` instead of the key letter (`STATE`, `MAURYS`, `DESIGNATING`, `BRIGADES`, `HEAVY`, `HAVE`), while still advancing the key position. This accounts for 6 of the 18 mechanical letter discrepancies across the entire corpus.

## What was happening

In late February through mid-April 1863, Ulysses S. Grant's Army of the Tennessee and David Dixon Porter's Mississippi Squadron tested every riverine approach around Vicksburg — the Yazoo Pass Expedition against Fort Pemberton, Steele's Bayou, and finally running the Vicksburg batteries on the night of 16-17 April:

1. **`57-0241-gardner` (28 February 1863, to Maj. Gen. Franklin Gardner, Port Hudson):** Four days after the Union dummy monitor *Black Terror* drifted past Vicksburg on the night of 24 February, Pemberton warns Gardner that reports indicate it was **not a gunboat** and orders all **stores for Vicksburg** forwarded via the Big Black River if confirmed.
2. **`60-0073a-stevenson` (3 April 1863, to Maj. Gen. Carter L. Stevenson, Vicksburg):** As the Yazoo Pass threat subsided, Pemberton orders Stevenson (entirely in cipher) to report the **entire force of Maury's division joined to Loring, designating brigades**.
3. **`60-0073b-loring` (3 April 1863, to Maj. Gen. William W. Loring, Fort Pemberton via Grenada — unpublished in *OR*):** Answering Loring's requests for ordnance at Fort Pemberton, Pemberton replies entirely in cipher: **"I am expecting more heavy guns, but have none now to lend you."**
4. **`60-0106-stevenson` (11 April 1863, to Maj. Gen. Carter L. Stevenson, Vicksburg — unpublished in *OR*):** Pemberton directs Stevenson to **"Take heavy guns from Haynes Bluff. I do not think it safe to take them from Fort Pemberton. I have ordered down raft from Yazoo City."** Directly corroborated by Pemberton's clear telegram immediately above it on MS p. 205 to the commanding officer at Yazoo City: *"Have the raft at Yazoo City towed down at once to Snyder's Mill."*
5. **`60-0132-johnston` (17 April 1863, 2:30 A.M., to Gen. Joseph E. Johnston, Tullahoma):** Immediately after Porter's gunboats and transports ran the Vicksburg batteries on the night of 16 April, Pemberton relays Stevenson's report (*"Eight (8) Boats passed the Bend..."*) and enciphers his decisive refusal to reinforce Bragg in Tennessee: **"I am not warranted in sending any more troops from this Dept."**

## Transcription and blind check

All five telegrams were transcribed twice from enlarged grayscale crops of the high-resolution NARA scans (`9490x7433 px` for Vol. 57; `8356x6573` to `8467x6541 px` for Vol. 60). The second reader worked strictly blind from the ink without knowledge of the keyword or plaintext and recorded every ink-allowed letterform alternative before decoding (`work/readers.tsv`).

- **Blind second-reader first-choice image-only count:** **243 of 272 cipher letters (89.3%)** decode mechanically to exact English without selecting any alternative shape (`57-0241`: 72/76 = 94.7%; `60-0073a`: 57/66 = 86.4%; `60-0073b`: 41/48 = 85.4%; `60-0106`: 30/33 = 90.9%; `60-0132`: 43/49 = 87.8%).
- **Settled mechanical count (resolving 11 doubtful shapes strictly within the blind reader's pre-listed ink alternatives):** **254 of 272 cipher letters (93.4%)** decode mechanically with zero smoothing (`57-0241`: 75/76 = 98.7%; `60-0073a`: 59/66 = 89.4%; `60-0073b`: 42/48 = 87.5%; `60-0106`: 30/33 = 90.9%; `60-0132`: 48/49 = 98.0%). Accounting for the April 3 clerk's 6 systematic unenciphered `A` letters raises coherence to **260 of 272 (95.6%)**. All **61 of 61 cipher words (100%)** are read as sense with 0 unread holes.
- **Confirmed clerk slips (18 single letters, including 6 systematic `A -> A` on April 3, all kept verbatim in `transcription/*.txt` and bracketed in `reading/*.md`):**
  - `57-0241-gardner`: G01 pos 11 `V` for `U` (`gunboa[t]`).
  - `60-0073a-stevenson`: 4 systematic `A -> A` slips (`st[a]te`, `M[a]urys`, `design[a]ting`, `brig[a]des`) plus G04 pos 4 `I` for `P` (`for[c]e`), G10 pos 6 `E` for `G` (`desig[n]ating`), G10 pos 11 `V` for `A` (`designatin[g]`).
  - `60-0073b-loring`: 2 systematic `A -> A` slips (`he[a]vy`, `h[a]ve`) plus G06 pos 1 `G` for `Y` (`[g]uns`), G07 pos 1 `A` for `C` (`[b]ut`), G08 pos 4 `L` for `E` (`hav[e]`), G13 pos 1 `L` for `K` (`[y]ou`).
  - `60-0106-stevenson`: G01 pos 2 `Z` for `E` (`h[e]avy`), G01 pos 4 `E` for `X` (`hea[v]y`), G06 pos 2 `O` for `B` (`Y[a]zoo`).
  - `60-0132-johnston`: G10 pos 3 `A` for `N` (`th[i]s`).

## Transcription doubts

- `A/H` in `ZOGCNYFUSRVHBN_TPNUZIVOMTLDVZWSOAPPKZMSW` (`57-0241-gardner`, frame 0241, G01 pos 15) - read: `H` (decodes under key `F` to `C` in `WHICH`); checked: image, decode, transcription; blind second reader listed `A` or `H` for the slightly flat-topped glyph, Pass 1 read `H`, and only `H` yields `WHICH`.
- `N/W/V/U` in `UASJXW_PUPNHWSOWYKTRFZHMFFHW` (`57-0241-gardner`, frame 0241, G03 pos 7) - read: `W` (decodes under key `R` to `F` in `FOR`); checked: image, decode, transcription; blind second reader listed `N`, `W`, `V`, or `U` for the cursive letter, Pass 1 read `W`, and only `W` yields `FOR`.
- `U/C/O/V` in `UASJXWWP_PNHWSOWYKTRFZHMFFHW` (`57-0241-gardner`, frame 0241, G03 pos 9) - read: `C` (decodes under key `L` to `R` in `FOR`); checked: image, decode, transcription; blind second reader listed `U`, `C`, `O`, or `V` for the open-topped curve, Pass 1 read `C`, and only `C` yields `FOR`.
- `W/U` in `IE_TLJ` (`60-0073a-stevenson`, frame 0073, G03 pos 3) - read: `U` (decodes under key `B` to `T` in `ENTIRE`); checked: image, decode, transcription; blind second reader listed `W` or `U` for the narrow cursive glyph and only `U` yields `ENTIRE`.
- `J/T/Y` in `QGZMYEAKJ_V` (`60-0073a-stevenson`, frame 0073, G10 pos 10) - read: `Y` (decodes under key `L` to `N` in `DESIGNATING`); checked: image, decode, transcription; blind second reader listed `J`, `T`, or `Y`, Pass 1 read `Y`, and only `Y` yields `DESIGNATING`.
- `V/R` in `GETWVXZO_` (`60-0073b-loring`, frame 0073, G03 pos 9) - read: `R` (decodes under key `L` to `G` in `EXPECTING`); checked: image, decode, transcription; blind second reader listed `V` or `R` for the high-finishing cursive letter, Pass 1 read `R`, and only `R` yields `EXPECTING`.
- `O/V/U/E` in `P_X` (`60-0132-johnston`, frame 0132, G03 pos 2) - read: `V` (decodes under key `H` to `O` in `NOT`); checked: image, decode, transcription; blind second reader listed `O`, `V`, `U`, or `E` for the slightly open oval and only `V` yields `NOT`.
- `D/O/Q/S` in `_TVIBYNJI` (`60-0132-johnston`, frame 0132, G04 pos 1) - read: `O` (decodes under key `S` to `W` in `WARRANTED`); checked: image, decode, transcription; blind second reader listed `D`, `O`, `Q`, or `S` for the closed cursive oval and only `O` yields `WARRANTED`.
- `T/J` in `OTVIBYN_I` (`60-0132-johnston`, frame 0132, G04 pos 8) - read: `J` (decodes under key `F` to `E` in `WARRANTED`); checked: image, decode, transcription; blind second reader listed `T` or `J`, Pass 1 read `J`, and only `J` yields `WARRANTED`.
- `P/F/T` in `_GUHAGK` (`60-0132-johnston`, frame 0132, G06 pos 1) - read: `F` (decodes under key `N` to `S` in `SENDING`); checked: image, decode, transcription; blind second reader listed `P`, `F`, or `T` for the slanted stem with top extension and only `F` yields `SENDING`.
- `T/J` in `RO_GTWQ` (`60-0132-johnston`, frame 0132, G07 pos 3) - read: `J` (decodes under key `L` to `Y` in `ANYMORE`); checked: image, decode, transcription; blind second reader listed `T` or `J`, Pass 1 read `J`, and only `J` yields `ANYMORE`.

## Prior art and verification

Full-text searches were run against *Official Records of the Union and Confederate Armies* Series I Volume 15 (`warofrebellion15unit`, p. 999) and Series I Volume 24 Part 3 (`warofrebellion243unit`, pp. 713 and 756) as well as public web indices:

- **`60-0073b-loring` (3 April 1863) and `60-0106-stevenson` (11 April 1863):** Zero hits in *Official Records* Series I Volume 24 Part 3 or web searches; no earlier clear copy or reading was found. We welcome corrections if an earlier reading is known.
- **`57-0241-gardner` (28 February 1863), `60-0073a-stevenson` (3 April 1863), and `60-0132-johnston` (17 April 1863):** Printed in clear in *Official Records* Ser. I Vol. 15 p. 999 and Vol. 24 Pt. 3 pp. 713 and 756 without noting the cipher or keyword; `60-0132-johnston` also carries a contemporary clear asterisk note at the foot of MS p. 256.

Controls in `control.py` (using `lang/lm.py`, `en-modern`, order 4, `spaces=True`, with no target words hardcoded) confirm that `MANCHESTERBLUFF` at offset 0 overwhelmingly beats all 14 wrong offsets, six other historical Confederate keywords across every offset, and all 2,000 random 15-letter keys (`MANCHESTERBLUFF` per-char log-likelihood `-3.7612` vs 14 wrong offsets mean `-9.2000`, max `-8.9324`; six other Confederate keywords best `-8.5716`; 2,000 random 15-letter keys mean `-9.1727 +/- 0.2778`, max `-8.0363`, `z = 19.48`, `0/2000`).

## Remaining gaps

- **Eighteen single-letter copybook/encipherment slips (including 6 systematic unenciphered `A` letters on 3 April):** Both visual readers confirm the written letters in NARA RG 109 Ch. II Vols. 57 and 60 (`blocker: needs-physical-access`). Locating the receiving offices' sheets at Port Hudson, Vicksburg, Fort Pemberton, or Tullahoma would settle whether the non-systematic slips occurred at encipherment or copybook entry.
- **Human verification:** No person has yet compared the transcriptions and readings against the NARA page images (`blocker: needs-human-review`).
