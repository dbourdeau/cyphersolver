# Maj. Gen. S. B. Buckner to Gen. W. W. Mackall, Knoxville, 25 June and 11 July 1863 (`MANCHESTERBLUFF`)

Two Confederate Vigenere telegrams (25 June and 11 July 1863) sent from Knoxville, Tennessee, by Maj. Gen. Simon Bolivar Buckner (commanding the Department of East Tennessee) to Brig. Gen. William W. Mackall (Chief of Staff to Gen. Braxton Bragg at Shelbyville and Chattanooga), preserved in NARA RG 109, War Department Collection of Confederate Records, Chapter II, Volume 235 (*Telegrams Sent, Department of East Tennessee and Department of West Virginia, April 1863 - September 1864*, `NAID 24621771`), frames `0067` (MS p. 63) and `0089` (MS p. 85). Later August 1863 telegrams in the same volume use `OURKENTUCKYHOME` and are packaged separately in `targets/buckner1863kentucky/` (one folder per key).

Both telegrams were printed in clear in *Official Records of the Union and Confederate Armies*, Series I, Volume 23, Part 2 (pp. 885-886 and 906), without mentioning the cipher or key. Our contribution is transcribing both enciphered originals (138 cipher letters across 25 cipher groups), matching them to **`MANCHESTERBLUFF`**, and documenting two remarkable scribal phenomena invisible in the *Official Records* print: (1) on 25 June (`0067`), the clerk accidentally wrote four raw key letters **`UFFM`** (`= AAAA`) where a time word stood before `TOMORROW`, which the *OR* editors silently dropped (*"I can move by to-morrow"*); and (2) on 11 July (`0089`), the clerk originally omitted `A` in `HANPGYX` (`CONCERT`) and inserted `A` with a caret above `N`.

## How the cipher works

Standard Confederate Army 26-letter Vigenere tableau (`C = (P + K) mod 26`, `P = (C - K) mod 26`, `A = 0 ... Z = 25`), running continuously across the enciphered letters of each telegram starting at offset `0` (`M`) of `M A N C H E S T E R B L U F F`. Clear prose does not advance the key.

Worked example — the opening of the 11 July 1863 telegram (MS p. 85):

| Group | Ciphertext | Key slice | Calculation (`(C - K) mod 26`) | Plaintext |
|---|---|---|---|---|
| 1 | `Y O T G` | `M A N C` | `Y-M=M`, `O-A=O`, `T-N=G` (clerk slip for `V`), `G-C=E` | `MOGE` (`mo[v]e`) |
| 2 | `P R L H` | `H E S T` | `P-H=I`, `R-E=N`, `L-S=T`, `H-T=O` | `INTO` |
| 3 | `O V O E O H P K` | `E R B L U F F M` | `O-E=K`, `V-R=E`, `O-B=N`, `E-L=T`, `O-U=U`, `H-F=C`, `P-F=K`, `K-M=Y` | `KENTUCKY` |

## What was happening

1. **25 June 1863 (Tullahoma Campaign opening):** One day after Maj. Gen. William S. Rosecrans opened the Tullahoma offensive against Gen. Braxton Bragg's Army of Tennessee, Buckner acknowledges deciphering Mackall's urgent call for reinforcements (*"I have at last made out your dispatch"*) and promises to **send two batteries and nearly three thousand infantry**, adding that he will **accompany** them and can **move by `[....]` tomorrow** on Mackall's **summons**.
2. **11 July 1863 (Proposed Kentucky demonstration):** Following Bragg's retreat to Chattanooga and during John Hunt Morgan's Indiana-Ohio raid, Buckner informs Mackall that he has received instructions to **move into Kentucky** for a **demonstration**, notes that **concert** with **Gen. Bragg** is essential, and asks whether Bragg can **spare me two or three brigades**.

## Transcription and blind check

Both telegrams were transcribed twice from enlarged autocontrasted grayscale crops of the high-resolution NARA scans (`8681x3335 px` and `8560x3335 px`); the second reader worked strictly blind from ink alone (`work/readers.tsv`).

- **Blind second-reader first-choice image-only count (excluding the 4-letter unenciphered key-echo `UFFM`):** **120 of 134 cipher letters (89.6%)** exact (`235-0067-jun25`: 59/65 = 90.8%; `235-0089-jul11`: 61/69 = 88.4%).
- **Settled count (resolving 5 blind-listed ink alternatives strictly within Reader 2's `{...}` sets):** **125 of 134 cipher letters (93.3%)** exact (`235-0067-jun25`: 61/65 = 93.8%, or 61/69 = 88.4% counting `UFFM`; `235-0089-jul11`: 64/69 = 92.8%), with 9 single-letter clerk slips and the 4-letter key-echo `UFFM` kept verbatim in `transcription/*.txt` and bracketed in `reading/*.md`.

## Transcription doubts

- `Z/T/L` in `SHO_SFL` (`235-0067-jun25`, frame 0067, G09 pos 4) - read: `T` (decodes under key `H` to `M` in `SUMMONS`); checked: image, decode, transcription; blind second reader listed `{Z,T,L}`, pass 1 read `T`, and only `T` yields `SUMMONS`.
- `G/C/Q` in `_FWP` (`235-0067-jun25`, frame 0067, G10 pos 1) - read: `Q` (decodes under key `E` to `M` in `MOVE`); checked: image, decode, transcription; blind second reader listed `{G,C,Q}` and only `Q` yields `MOVE`.
- `U/V` in `DRO_QRMVRUTIS` (`235-0089-jul11`, frame 0089, G04 pos 4) - read: `V` (decodes under key `H` to `O` in `DEMOMZTRATION` / `demo[ns]tration`); checked: image, decode, transcription; blind second reader listed `{U,V}`, pass 1 read `V`, and only `V` yields `O` in `DEMONSTRATION`.
- `L/I` in `T_` (`235-0089-jul11`, frame 0089, G09 pos 2) - read: `I` (decodes under key `E` to `E` in `ME`); checked: image, decode, transcription; blind second reader listed `{L,I}`, pass 1 read `I`, and only `I` yields `ME`.
- `T/J/I` in `EBW_Q` (`235-0089-jul11`, frame 0089, G12 pos 4) - read: `J` (decodes under key `F` to `E` in `THREE`); checked: image, decode, transcription; blind second reader listed `{T,J,I}`, pass 1 read `J`, and only `J` yields `THREE`.
- `H/E/F` in `XBA_G` (`235-0089-jul11`, frame 0089, G08 pos 4) - read: `H` (decodes under key `N` to `U` in `SPAUE`, read `spa[r]e`); checked: image, decode, transcription; high-zoom ink favors `E`/`F` over `H` (pass 1 read `XBAFG`; `E` would decode to `SPARE` directly), but keeping `XBAHG` per Reader 2 is strictly conservative and avoids overcounting.

## Prior art and verification

Both telegrams are printed in clear in *Official Records of the Union and Confederate Armies*, Series I, Volume 23, Part 2 (Internet Archive `warofrebellion232unit`), pp. 885-886 (25 June) and p. 906 (11 July), without noting the cipher or key; accordingly this target is classed `"already solved"` (`first_break: false`) with credit to the contemporary decipherment and *OR* print. Controls in `control.py` confirm `MANCHESTERBLUFF` at offset 0 overwhelmingly beats all 14 wrong offsets, five other Confederate keywords, and 2,000 random 15-letter keys (`MANCHESTERBLUFF` per-char log-likelihood `-2.9063` vs 14 wrong offsets mean `-9.1119`, max `-8.5674`, beats `14/14`; five other Confederate keywords best `-8.0409`; 2,000 random 15-letter keys mean `-9.1204 +/- 0.3765`, max `-7.8347`, `z = 16.50`, `0/2000`).

## Remaining gaps

- **Four-letter key-echo `UFFM` in `235-0067-jun25` (`by [....] tomorrow`):** Both readers confirm `U F F M.` in ink (`blocker: needs-physical-access`). Because `UFFM` equals the exact key stream at positions 57-60 (`12, 13, 14, 0` of `MANCHESTERBLUFF`), it decodes mechanically to `AAAA`; the *OR* print omits any word between `by` and `to-morrow`. Mackall's received sheet (if preserved) would show what time word (such as `noon` or an hour) Buckner intended.
- **Nine single-letter clerk slips (`0067` G01/G02/G04; `0089` G01/G04/G08/G11):** Confirmed in ink by both readers (`blocker: needs-physical-access`).
- **Human verification:** No person has yet compared the transcriptions and readings against the NARA scans (`blocker: needs-human-review`).
