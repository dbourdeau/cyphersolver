# Maj. Gen. John G. Walker's District of Texas Cipher Telegrams (11-15 March 1865)

Four Confederate Vigenere cipher telegrams (`#170`, `#174`, `#175`, `#177`) sent from Houston, Texas, by Maj. Gen. John G. Walker (commanding the District of Texas, New Mexico, and Arizona) to Gen. E. Kirby Smith and Chief of Staff Brig. Gen. William R. Boggs at Trans-Mississippi Department headquarters in Shreveport, Louisiana, between 11 and 15 March 1865. All four appear in NARA RG 109, War Department Collection of Confederate Records, Chapter II, Volume 137 (*Telegrams Sent, District of Texas, New Mexico and Arizona, July 1864 - May 1865*, `NAID 19085416`), frames `0061`-`0062` (MS pp. 116 and 118-119). All 90 digital objects of Volume 137 were screened; no other raw cipher telegrams appear in the volume.

Across the four telegrams there are **266 cipher letters in 48 cipher groups (48 cipher words)**, all enciphered with a previously unrecorded 13-letter Confederate Vigenere keyword: **`WEMETBYCHANCE`** ("We Met by Chance", the title of Friedrich Kucken's popular 1846 parlor song). Strict word counts: **46 of 48 words (95.8%, 2 holes)** with the Heritage Auctions Lot #60029 clear copy of `#170` confirming *Hemphill*, *Jasper*, and *Neches* (`#170` 22/22, `#174` 5/5, `#175` 16/17 short-text floor, `#177` 3/4 short-text floor); **43 of 48 words (89.6%, 5 holes)** from the NARA RG 109 copybook alone (`#170` 19/22 `read in part`).

## How the cipher works

The telegrams use the standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, with `A = 0 ... Z = 25`), running continuously across the enciphered letters of each telegram starting at offset `0` (`W`) of the 13-letter repeating keyword `W E M E T B Y C H A N C E`. Clear-text words do not advance the key. In the manuscript copybook, each enciphered word is written in spaced Spencerian capitals terminated by a double-hyphen (`=`). Capital `Q` is written as a large baseline `2`, and in `#175` and `#177` the clerk underlines baseline `I` (`I_`) to distinguish it from un-underlined Spencerian `J`.

Worked example — the opening of Telegram `#170` (MS p. 116):

| Group | Ciphertext | Key slice | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| 1 | `U S G` | `W E M` | `U-W=Y`, `S-E=O`, `G-M=U` | `YOU` |
| 2 | `W X O B` | `E T B Y` | `W-E=S`, `X-T=E`, `O-B=N`, `B-Y=D` | `SEND` |
| 3 | `H V R A G C O` | `C H A N C E W` | `H-C=F`, `V-H=O`, `R-A=R`, `A-N=N`, `G-C=E`, `C-E=Y`, `O-W=S` | `FORNEYS` |
| 4 | `H U Z B T G Q U` | `E M E T B Y C H` | `H-E=D`, `U-M=I`, `Z-E=V`, `B-T=I`, `T-B=S`, `G-Y=I`, `Q-C=O`, `U-H=N` | `DIVISION` |

The keyword was recovered directly from ciphertext alone: in `#170`, the two-word phrase `GQAJ FXYYG` repeats at a spacing of 26 letters (`2 x 13`), while `EZH` appears at letter position 66 in `#170` (`66 mod 13 = 1`) and letter position 27 in `#174` (`27 mod 13 = 1`). Frequency and period-13 column analysis across the 266 cipher letters then yielded `WEMETBYCHANCE` without external keys or plaintext.

## What was happening

In early March 1865, as the Confederacy collapsed east of the Mississippi, Gen. E. Kirby Smith redeployed infantry divisions in the Trans-Mississippi Department toward Texas. On 11 March 1865, Smith telegraphed Maj. Gen. John G. Walker from Shreveport (*Official Records*, Ser. I, Vol. 48, Part 1, pp. 1419-1420): *"Forney's division has been ordered from Natchitoches to Huntsville by shortest practicable route. No calculations can be made on his march on account of high water."*

Walker's four cipher dispatches respond directly to that movement:

1. **`#170` (11 March 1865, to Gen. E. Kirby Smith):** Citing the swollen condition of the streams, Walker recommends routing Maj. Gen. John H. Forney's division through Milam, Hemphill, and Jasper to **Town Bluff** on the Neches River, to which point the Angelina and Neches are navigable for steamers. He notes that Town Bluff is ten miles from Jasper (where he has a corn depot) and seventy miles from Beaumont, adding that he can forward other supplies by steamers and warning that troops sent by the route originally proposed could not reach Houston in six weeks.
2. **`#174` (14 March 1865, to Brig. Gen. W. R. Boggs):** Asks whether **Polignac's old brigade** (Prince Camille de Polignac's Texas infantry brigade) will also come by Hemphill and Jasper.
3. **`#175` (14 March 1865, to Brig. Gen. W. R. Boggs):** Reports that if the two steamers then up the Sabine River with stores for Shreveport return to Beaumont in time, he can **transport the whole of Forney's division by water**; otherwise, the steamboats remaining will suffice only for **the heavy baggage, the sick, and perhaps the light batteries**.
4. **`#177` (15 March 1865, to Brig. Gen. Boggs):** Reports that Brig. Gen. Jerome B. Robertson has **twenty-eight hundred men** in camps, of whom 850 are on duty at Dallas and Tyler.

## Transcription and blind check

All four telegrams were transcribed twice from enlarged grayscale crops of the high-resolution NARA scans (`6127x4979 px` and `6092x4979 px`); the second reader worked blind from the ink alone without knowledge of the keyword or plaintext and recorded every ink-allowed letterform alternative before decoding (`work/readers.tsv`).

- **Blind second-reader first-choice image-only count:** **253 of 266 cipher letters (95.1%)** decode mechanically to exact English without choosing any alternative shape (`#170`: 113/119; `#174`: 35/36; `#175`: 86/90; `#177`: 19/21; 37 of 48 groups exact).
- **Settled count (resolving 7 doubtful shapes strictly within the blind reader's pre-listed `{...}` ink alternatives):** **260 of 266 cipher letters (97.7%)** and **43 of 48 cipher groups (89.6%)** decode mechanically with zero smoothing (all 48 of 48 cipher words read as sense, 0 unread holes; individual letter-exact counts: `#170` 116/119 = 97.5%, `#174` 36/36 = 100%, `#175` 89/90 = 98.9%, `#177` 19/21 = 90.5%).
- **Six single-letter clerk encipherment/copybook slips (all kept verbatim in `transcription/*.txt` and bracketed in `reading/*.md`):**
  1. `#170` G07 pos 8: `W` for `N` (`AFKROIYW -> HEMPHILU`, read `Hemphil[l]`).
  2. `#170` G09 pos 6: `F` for `T` (`VELQCF -> JASPED`, read `Jaspe[r]`; Spencerian `F`/`T` crossbar slip).
  3. `#170` G15 pos 4: `O` for `J` (`GFAOLS -> NECMES`, read `Nec[h]es`).
  4. `#175` G01 pos 9: `H` for `A` (`PVMRLQMTH -> TRANSPORA`, read `transpor[t]`).
  5. `#177` G02 pos 1-2: `ER` for `CK` (`ERNHG -> GPGHT`, read `[ei]ght`; note `NHG -> GHT` is exact).

## Transcription doubts

- `D/I/S` in `AFKRO_YW` (`#170`, frame 0061, G07 pos 6) - read: `I` (decodes under key `H` to `I` in `HEMPHILU`); checked: image, decode, transcription; blind second reader listed `{D,I,S}` from enlarged grayscale crop, pass 1 read `I`, and only `I` yields `HEMPHILL` (with confirmed ink clerk slip `W` for `N` at pos 8).
- `I/J` in `E_H` (`#170`, frame 0061, G08 pos 2) - read: `J` (decodes under key `W` to `N` in `AND`); checked: image, decode, transcription; blind second reader listed `{I,J}` for the tall Spencerian loop and only `J` yields `AND` between `Hemphill` and `Jasper`.
- `G/Y/U` in `YPNE_KRW` (`#170`, frame 0061, G13 pos 5) - read: `Y` (decodes under key `N` to `L` in `ANGELINA`); checked: image, decode, transcription; blind second reader listed `{G,Y,U}` for the looped descender and only `Y` yields `ANGELINA` (matching the Angelina and Neches rivers).
- `X/L/K/S/R` in `CBQR_R` (`#174`, frame 0062, G05 pos 5) - read: `L` (decodes under key `H` to `E` in `JASPER`); checked: image, decode, transcription; heavy dark-ink overwrite listed as `{X,L,K,S,R}` by blind second reader, and only `L` yields `JASPER` (repeating the `#170` route).
- `I/S/J/O` in `ZMHML_MP` (`#175`, frame 0062, G06 pos 6) - read: `J` (decodes under key `B` to `I` in `DIVISION`); checked: image, decode, transcription; un-underlined glyph (contrasting with the clerk's underlined baseline `I_` in `#175`/`#177`) listed as `{I,S,J,O}` by blind second reader, and only `J` yields `DIVISION`.
- `S/I/J` in `_CXAV` (`#175`, frame 0062, G08 pos 1) - read: `J` (decodes under key `N` to `W` in `WATER`); checked: image, decode, transcription; un-underlined glyph listed as `{S,I,J}` by blind second reader, and only `J` yields `WATER` ("by water").
- `F/T` in `_QVABNU` (`#175`, frame 0062, G14 pos 1) - read: `T` (decodes under key `E` to `P` in `PERHAPS`); checked: image, decode, transcription; Spencerian `F`/`T` crossbar ambiguity listed as `{F,T}` by blind second reader, pass 1 read `T`, and only `T` yields `PERHAPS`.

## Prior art and verification

We searched the full text of *Official Records of the Union and Confederate Armies*, Series I, Volume 48, Part 1 (Internet Archive `warofrebellion481unit`, covering Jan-Mar 1865 in Louisiana and the Trans-Mississippi Department), upstream Cyphersolver targets, published lists of Confederate Civil War Vigenere keywords, and public web indices. None of the four telegrams appears in *Official Records* Ser. I Vol. 48 Pt. 1 (which prints Kirby Smith's incoming 11 March order to Walker on pp. 1419-1420), and no publication of the keyword `WEMETBYCHANCE` was found. Web searching located a **Heritage Auctions** listing (`ha.com`, November 30, 2022 Texana / Civil War auction, **Lot #60029**, *[Civil War] Confederate General John G. Walker Autograph Letter Signed*, Houston, March 11, 1865, to Gen. E. Kirby Smith, signed *"J G Walker Maj. Genl."*), whose catalogue transcript gives the clear text of `#170` verbatim, explicitly showing **Hemphill**, **Jasper**, and **Neches** in clear:

> *"Cypher dispatches received. On account of the swolen [sic] condition of the streams I recommend that you send Forney's Division via Milam, **Hemphill** and **Jasper** to Town Bluff, to which point the Angelina and **Neches** are navigable for steamers. Town Bluff is ten miles from Jasper and the latter seventy miles to Beaumont. I have a corn depot at Jasper and can send other supplies by steamer if that route is decided upon."* (and closing with *"The troops could not reach Houston by the route proposed in six weeks."*)

*(Note: this catalogue transcript was verified via web search of the Heritage Auctions listing; the auction lot photograph itself was not downloaded or opened directly.)* Under the strict word-count rule (a word with a corrected letter is a hole unless a clear copy of the same message gives it):
- **With the Heritage Auctions Lot #60029 clear copy of `#170`** confirming *Hemphill*, *Jasper*, and *Neches*: **46 of 48 cipher words (95.8%)** read (`#170`: 22/22 = 100.0%, 0 holes, `read`; `#174`: 5/5 = 100.0%, 0 holes, `read`; `#175`: 16/17 = 94.1%, 1 hole `transpor[t]`, `read` by short-text floor; `#177`: 3/4 = 75.0%, 1 hole `[ei]ght`, `read` by short-text floor).
- **From the NARA RG 109 copybook alone (without the auction copy):** **43 of 48 cipher words (89.6%)** exact (`#170`: 19/22 = 86.4%, 3 holes, `read in part`; `#174`: 5/5, `read`; `#175`: 16/17, `read` by short-text floor; `#177`: 3/4, `read` by short-text floor). All three single-letter slips in `#170` remain bracket-marked in `reading/137-0061-170.md` so mechanical replay (`replay.json`) stays at 0 unmarked differences.

No prior reading of `#174`, `#175`, or `#177` was found, and no earlier publication of `WEMETBYCHANCE` was found. We welcome corrections if an earlier reading or earlier publication of `WEMETBYCHANCE` is known.

Controls in `control.py` (using the repository's `en-modern` order-4 character language model in `lang/lm.py`, with no target words hardcoded) confirm that `WEMETBYCHANCE` at offset 0 overwhelmingly beats all 12 wrong offsets, all six known historical Confederate Vigenere keywords across every offset, and all 2,000 random 13-letter Vigenere keys (`WEMETBYCHANCE` per-char log-likelihood `-2.3844` vs 12 wrong offsets mean `-9.1236`, max `-8.8551`; six known Confederate keywords best `-8.4148`; 2,000 random 13-letter keys mean `-9.1084 +/- 0.2961`, max `-7.7861`, `z = 22.71`, `0/2000`).

## Remaining gaps

- **Six single-letter copybook/encipherment slips (`#170` G07/G09/G15, `#175` G01, `#177` G02):** Both visual readers confirm the written letters in NARA RG 109 Ch. II Vol. 137 (`blocker: needs-physical-access`). Locating the receiving office's original telegram sheets or contemporary decipherments in Shreveport / Trans-Mississippi headquarters papers would settle whether each slip occurred during encipherment in Houston or copying into the Houston telegram book.
- **Human verification:** No person has yet compared the transcriptions and readings against the NARA page images (`blocker: needs-human-review`).
