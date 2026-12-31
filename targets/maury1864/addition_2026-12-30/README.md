# Maj. Gen. Dabney H. Maury's August 1864 Meridian Cipher Telegrams (`COMPLETEVICTORY`)

Five Confederate Army Vigenere cipher telegrams sent from Meridian, Mississippi, by Maj. Gen. Dabney H. Maury (commanding the Department of the Gulf) between 20 and 30 August 1864 — immediately after the Battle of Mobile Bay and during Nathan Bedford Forrest's raid on Memphis — preserved in NARA RG 109, War Department Collection of Confederate Records, Chapter II, Volume 6 (*Telegrams Sent, Department of Alabama, Mississippi, and East Louisiana, 1864*, `NAID 12497590`), frames `0137`, `0142`, and `0143` (MS pp. 225-226, 235-238).

Across the five sent telegrams there are **326 cipher letters in 67 manuscript groups (68 cipher words)**, all enciphered continuously from offset `0` of the 15-letter Confederate keyword **`COMPLETEVICTORY`** (the same keyword Maury used three months later in `targets/maury1864/` and `targets/maury1864b/`).

## How the cipher works

All five telegrams use the standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, with `A = 0 ... Z = 25`) and the repeating 15-letter keyword `C O M P L E T E V I C T O R Y`, starting at offset `0` (`C`) for each telegram and advancing only on enciphered letters.

Worked example — the opening of the 30 August 1864 telegram to Maj. Gen. Nathan Bedford Forrest (`6-0143b-forrest`, MS p. 238):

| Group | Ciphertext | Key slice | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| 1 | `R F A Q L F E C` | `C O M P L E T E` | `R-C=P`, `F-O=R`, `A-M=O`, `Q-P=B`, `L-L=A`, `F-E=B`, `E-T=L`, `C-E=Y` | `PROBABLY` |
| 2 | `O W` | `V I` | `O-V=T`, `W-I=O` | `TO` |
| 3 | `O H O Z J G` | `C T O R Y C` | `O-C=M`, `H-T=O`, `O-O=A` (slip for `P -> B`), `Z-R=I`, `J-Y=L`, `G-C=E` | `MO[B]ILE` |

**Archival discovery — crossed-out 28 August draft to Forrest (MS p. 237) vs. 30 August re-encipherment (MS p. 238):** On the facing left leaf (MS p. 237, frame `0143`), immediately below the closing line of Maury's 28 August telegram to President Jefferson Davis, stands a crossed-out 28 August draft of the exact same telegram to Forrest whose opening groups read `D I M D O N A J - X H - Q J J K E S - P M W` (`PROBABLY TO MOBILE YOU`). Subtracting the plaintext recovers `O R Y C O M P L E T E V I C T O R Y` — **`COMPLETEVICTORY` starting at offset 12 (`ORY`)**! On 28 August the clerk accidentally continued the running key from the end of the preceding Jefferson Davis telegram (which ended at offset 12) instead of resetting to offset 0. After A.A.G. P. Ellis Jr. wired Maury on 29 August (MS p. 236) that *"Telegrams to President and Genl Forrest not sent — I found them and will send,"* the Forrest dispatch was cancelled on p. 237 and freshly re-enciphered from offset 0 on p. 238 (`6-0143b-forrest`). Maury's telegraphic phrasing `"you my only hope of succour"` (omitting `"are"`, with British spelling `SUCCOUR`, 7 letters) appears in both the cancelled 28 August offset-12 draft (`PMW AK DYPR`) on p. 237 and the 30 August offset-0 wire (`MAJ XC HRGG`) on p. 238, and was silently expanded to `"You are my only hope of succor"` by the *Official Records* editors.

## What was happening

In late August 1864, following Admiral Farragut's victory in Mobile Bay and the surrender of Fort Morgan (23 August), Maury faced simultaneous threats to Mobile from the Gulf and Mississippi River (Morganza) while Maj. Gen. Richard Taylor's Trans-Mississippi troops failed to cross the Mississippi:

1. **`6-0137a-cooper` (20 August 1864, to Gen. S. Cooper, Richmond):** Relays Capt. Butler's Clinton, La., report that Taylor's **"contemplated movement is impracticable; operations are suspended until further instructions from Richmond,"** asks permission to use Brig. Gen. Philip D. Roddey's command, and warns that **"North Miss. and Mobile require troops immediately."**
2. **`6-0137b-gardner` (21 August 1864, to Maj. Gen. Frank Gardner, Mobile):** Reports in cipher that **"Forrest attacked Memphis at 5 o'clock this morning"** (Forrest's audacious 21 August raid into Union-occupied Memphis) and asks anxiously for news of his family in Mobile.
3. **`6-0142a-bragg` (28 August 1864, to Gen. Braxton Bragg, Richmond):** Reports Mobile quiet and Gov. Charles Clark mobilizing Mississippi militia, adding in cipher that Capt. Ellis sees **"no probability of Gen. Taylor and troops crossing immediately,"** though the Louisiana Brigade is **"understood to be willing to cross."**
4. **`6-0142b-davis` (28 August 1864, to President Jefferson Davis, Richmond):** Reports that Gov. Clark's 4,000-8,000 Mississippi state troops help greatly **"but will not go to Mobile, which depends mainly on Ala. militia and reserves, and very few of them."**
5. **`6-0143b-forrest` (30 August 1864, to Maj. Gen. Nathan Bedford Forrest, Grenada, Miss.):** Warns that Union troops from Morganza are moving **"probably to Mobile,"** appeals to Forrest (**"you [are] my only hope of succour"**), and offers to rail part of Forrest's force down from Okolona for a six- or seven-day emergency defense.

## Transcription and blind check

All five telegrams were transcribed twice from enlarged grayscale crops of the high-resolution NARA scans (`6728x5361 px`). The second reader worked strictly blind from the ink without knowledge of the keyword or plaintext and recorded every ink-allowed alternative before decoding (`work/readers.tsv`).

- **Blind second-reader first-choice image-only count:** **297 of 326 cipher letters (91.1%)** decode mechanically to exact English (`6-0137a`: 98/103 = 95.1% counting the 3 fused Spencerian `2o`-shaped `Q` glyphs strictly as blind-alt rather than first-choice; `6-0137b`: 10/13 = 76.9%; `6-0142a`: 42/44 = 95.5%; `6-0142b`: 53/57 = 93.0%; `6-0143b`: 94/109 = 86.2% including 3 letter-segmentation calls).
- **Settled mechanical count (resolving 11 blind-listed ink alternatives and 3 letter-segmentation calls (5 letters) on `6-0143b`):** **313 of 326 cipher letters (96.0%)** decode mechanically with zero smoothing (`6-0137a`: 102/103 = 99.0%; `6-0137b`: 10/13 = 76.9%; `6-0142a`: 43/44 = 97.7%; `6-0142b`: 55/57 = 96.5%; `6-0143b`: 103/109 = 94.5%). All **68 of 68 cipher words (100%)** are read as sense with 0 unread holes.
- **Confirmed clerk slips (13 single letters plus the omitted final `S` of `MEMPHIS` in `6-0137b`, all kept verbatim in `transcription/*.txt` and bracketed in `reading/*.md`):**
  - `6-0137a-cooper`: G08 pos 10 `P` for `F` (`instructi[o]ns`).
  - `6-0137b-gardner`: G01 pos 5 `H` for `P` (`Forr[e]st`), G02 pos 2 `T` for `Z` (`M[e]mphi`), G02 pos 6 `M` for `W` and omitted final `S` (`Memph[is]`).
  - `6-0142a-bragg`: G04 pos 1 `A` for `R` (`[c]rossing`).
  - `6-0142b-davis`: G01 pos 1 `I` for `D` (`[b]ut`), G10 pos 3 `N` for `W` (`re[s]erves`).
  - `6-0143b-forrest`: G03 pos 3 `O` for `P` (`Mo[b]ile`), G09 pos 5 `O` for `S` (`succ[o]ur`), G13 pos 2 `O` for `P` (`r[a]il`), G22 pos 1 `U` for `W` (`[b]e`), G24 pos 3 `U` for `W` (`ta[k]e`), G27 pos 1 `E` for `O` (`[a]nd`).

## Transcription doubts

- `QO/Q/20/H` in `ECZIP_IPVBGW`, `AA_TPX`, `XMW_IG` (`6-0137a-cooper`, frame 0137, G01 pos 6, G12 pos 3, G13 pos 4) - read: `Q` (decodes to `M` in `CONTEMPLATED`, `B` in `MOBILE`, `O` in `TROOPS`); checked: image, decode, transcription; Hand 1 writes a looped Spencerian `2o`-shaped capital `Q` that blind second reader listed as `QO`, `Q`, `20`, or `H`, and only single-letter `Q` preserves phase and decodes all three words.
- `O/C/E/A/G/S/D` in `AFTGAQC_` (`6-0137a-cooper`, frame 0137, G02 pos 8) - read: `E` (decodes under key `L` to `T` in `MOVEMENT`); checked: image, decode, transcription; partially tucked into the right spine fold, blind second reader listed `E` among allowed curved letters, and only `E` yields `MOVEMENT`.
- `V/U/C` in `S_` (`6-0142a-bragg`, frame 0142, G06 pos 2) - read: `C` (decodes under key `Y` to `E` in `BE`); checked: image, decode, transcription; blind second reader listed `V`, `U`, or `C`, Pass 1 read `C`, and only `C` yields `BE`.
- `Z/E` in `EE_` (`6-0142b-davis`, frame 0142, G07 pos 3) - read: `E` (decodes under key `E` to `A` in `ALA`); checked: image, decode, transcription; blind second reader listed `Z` or `E` and only `E` yields `ALA` (Alabama).
- `T/S/F` in `TG_K` (`6-0142b-davis`, frame 0142, G12 pos 3) - read: `F` (decodes under key `O` to `R` in `VERY`); checked: image, decode, transcription; blind second reader listed `T`, `S`, or `F` and only `F` yields `VERY`.
- `K/H/R` in `M_` (`6-0143b-forrest`, frame 0143, G08 pos 2) - read: `H` (decodes under key `C` to `F` in `OF`); checked: image, decode, transcription; blind second reader listed `K`, `H`, or `R`, Pass 1 read `H`, and only `H` yields `OF`.
- `W/U` in `A_` (`6-0143b-forrest`, frame 0143, G16 pos 2) - read: `U` (decodes under key `P` to `F` in `OF`); checked: image, decode, transcription; blind second reader listed `W` or `U` and only `U` yields `OF`.
- `H/N/K/R` in `JS_` (`6-0143b-forrest`, frame 0143, G25 pos 3) - read: `N` (decodes under key `T` to `U` in `YOU`); checked: image, decode, transcription; blind second reader listed `H`, `N`, `K`, or `R` and only `N` yields `YOU`.
- `Q/Z/2` in `DOO_` (`6-0143b-forrest`, frame 0143, G28 pos 4) - read: `Z` (decodes under key `P` to `K` in `BACK`); checked: image, decode, transcription; blind second reader listed `Q`, `Z`, or `2` and only `Z` yields `BACK`.
- `H/FA`, `EIN/SN`, `SH/H` in `6-0143b-forrest` (`RFAQLFEC`, `JSNV`, `OHJVB`, frame 0143, G01, G17, G23) - read: `FA`, `SN`, `H`; checked: image, decode, transcription; three closely spaced or flourished Spencerian letter pairs where blind second reader's letter segmentation differed by 1 character from Pass 1, settled on the enlarged crop against the continuous key phase.

## Prior art and verification

All five telegrams are printed in clear in *Official Records of the Union and Confederate Armies*, Series I, Volume 39, Part 2 (`warofrebellion392unit`), pp. 784 (`6-0137a`, `6-0137b`), 801-802 (`6-0142a`, `6-0142b`), and 807 (`6-0143b`), without noting the cipher, keyword, crossed-out offset-12 Forrest draft, or omitted word `"are"` in `6-0143b`. Credited to `contemporary`; this package contributes the archival cipher transcriptions from NARA RG 109 Ch. II Vol. 6, matches all five to `COMPLETEVICTORY`, and documents the offset-12 draft cancellation on MS p. 237.

Controls in `control.py` (using `lang/lm.py`, `en-modern`, order 4, `spaces=True`, with no target words hardcoded) confirm that `COMPLETEVICTORY` at offset 0 overwhelmingly beats all 14 wrong offsets, six other Confederate keywords across every offset, and all 2,000 random 15-letter keys (`COMPLETEVICTORY` per-char log-likelihood `-2.4888` vs 14 wrong offsets mean `-8.9818`, max `-8.6647`; six other Confederate keywords best `-7.1995`; 2,000 random 15-letter keys mean `-8.9930 +/- 0.2886`, max `-7.5669`, `z = 22.53`, `0/2000`).

## Remaining gaps

- **Thirteen single-letter copybook/encipherment slips and omitted final `S` of `MEMPHIS` (`6-0137b`):** Both visual readers confirm the written ink in NARA RG 109 Ch. II Vol. 6 (`blocker: needs-physical-access`). Receiving-office sheets at Richmond, Mobile, and Grenada would settle whether each slip occurred at encipherment or ledger entry.
- **Human verification:** No person has yet compared the transcriptions and readings against the NARA page images (`blocker: needs-human-review`).
