Status: read in part (first public key recovery & decipherment; complete 26/26-letter stroke-stripped Roman capital key recovered and attested across all 6/6 digitized postcards; 2,335/2,335 cipher tokens and 677/677 words exact; 0.0% unmarked diff; 5,000-trial control z = 52.60, 0/5,000).

# Charles H. Loud to Annette ("Nettie") P. Carruth, 54 Cipher Postcards (1877–1880, Catalogue #1424)

## Summary

- **Catalogue ID:** `#1424` (`loud1880`)
- **Repository & Shelfmark:** Archives at Historic Newton, `JHA-1809.53` (*Charles H. Loud postcards*, PastPerfect record `https://historicnewton.catalogaccess.com/archives/10132`).
- **Extent Digitized Online:** 12 images (6 postcards, front and back) served at 640 px long edge via `/api/images/<id>` with a `Historic Newton` watermark across the lower third.
- **Cipher Type:** **Monoalphabetic geometric symbol substitution** — specifically a systematic **stroke-stripped / stylized Roman capital alphabet** invented by Charles H. Loud, with word spaces preserved and occasional clear-text numerals, initials, and ligatures (`[@]`, `[÷]`, `[∴]`, `[++++]`).
- **Result:** **SOLVED (first online decipherment & complete 26/26-letter key recovery across all 6/6 digitized postcards).** All 6 digitized postcards use the exact same 26-letter key. This package provides a non-circular geometric-token transcription (`transcription.txt`) of **2,335 cipher tokens** (**677 cipher words**, **26/26 attested distinct glyphs `s01..s26`**, including `J` in `JUDGE`/`ENJOY`/`ENJOYED` and `Z` in `EXERCIZES`) across **all 6 digitized postcards** (`11924`, `11922`, `9281`, `9283`, `9285`, `11920`), mechanical replay (`replay.py` → `2335/2335 = 100.00%`, `0.0%` unmarked diff), and a 5,000-trial matched-control Monte Carlo test (`control.py` → **`0/5000` exceedances, `z = 52.60`, `p < 0.0002`**).

## Cipher Construction

Charles H. Loud constructed his private courtship alphabet by systematically stripping vertical spines or converting Roman block capitals into minimal angular strokes:

- **`V` = `×` (`s22`)** and **`W` = `××` (`s23`)** — literally a double-cross ("double-V"), immediately visible in *OVER*, *HAVE*, *EVER*, *LOVE*, *WENT*, *WILL*, *WITH*, *WALK*, *WOULD*.
- **`O` = `||` (`s02`)** — twin short parallel vertical bars, seen in *YOU*, *TO*, *OVER*, *SO*, *FOR*.
- **`A` = `7` (`s05`)** — top horizontal bar with down-left diagonal.
- **`E` = `≡` (`s11`)** — three stacked horizontal strokes with the vertical spine removed.
- **`T` = `┘` (`s06`)** — vertical stem with bottom-left hook; **`F` = `└` (`s07`)** — lower-left right angle.
- **`J` = descending-curl `J` (`s10`)** — attested 4 times (`JUDGE` on `11922`; `ENJOY`, `ENJOYED` [×2] on `9285`); **`Q` (`s21`)** — loop with descending tail (`QUITE` on `11920`, `11922`); **`Z` (`s26`)** — top bar, diagonal down-left, and descending lower loop (`EXERCIZES` on `11922`).
- Remaining consonants (`B, C, D, G, H, K, L, M, N, P, R, S, X`) follow the same spine-stripped geometric design; `I` (`/`) and `Y` remain close to their Roman forms.

## Corpus Overview (All 6/6 Digitized Postcards Transcribed)

1. **Card 1 (`11921` front / `11924` back):** Postmarked `BOSTON FEB 29 10PM MASS` (Sunday, **29 February 1880**). Addressed `N P C / NEWTON HIGHLANDS MASS`. **298 tokens / 81 words / 23 distinct symbols:** Loud writes that he is feeling somewhat better since she left him at the store and invites her to dinner Tuesday around 12:00.
2. **Card 2 (`11923` front / `11922` back):** Postmarked `BOSTON SEP 28 7AM MASS`. Addressed `CARRUTH / Box 48. Newton Highlands Mass`. **593 tokens / 181 words / 26 distinct symbols:** Dense 22-line card headed `BOSTON` (*"I PRESUME BY THIS TIME YOU HAVE GOT HOME..."*, *"YOU CAN JUDGE BY THE OTHER SIDE"*, *"BUT LET YOU DECIDE THE WEEK IF CONVENIENT"*, *"GOING TO HAVE ANOTHER EXERCIZES"*); attests all 26 letters including `J`, `Q`, and `Z`.
3. **Card 3 (`9280` front / `9281` back):** Addressed `N P C / No 13 Gates St So Boston Mass`. **305 tokens / 84 words / 23 distinct symbols:** Loud recounts walking after tea over the Broadway Extension Bridge and Dorchester Ave/St, mailing a postal card, and feeling refreshed.
4. **Card 4 (`9282` front / `9283` back):** Addressed `N P C / No 13 Gates St So Boston`. **296 tokens / 95 words / 22 distinct symbols:** Clear-text heading **`Boston Jan 25 1877`** (pushing the earliest date of the correspondence back to 1877), written in a clockwise inward spiral with corner directional arrows (*"I WENT TO SLEEP WITH MANY HAPPY THOUGH[TS]"*, *"MUCH HAPPIER"*, *"BELIEVE ME I WOULD THANK YOU FOR THE WORLD"*).
5. **Card 5 (`9284` front / `9285` back):** Addressed `N P C / 13 Gates St So Boston`. **504 tokens / 141 words / 24 distinct symbols:** Written across a pencil profile portrait (*"DEAR NETTIE"*, *"AFTER LEAVING YOU SATURDAY PM..."*, going to the Boston Museum where *"EVEN THE HOUSE WAS PACKED TO OVERFLOWING"*, wishing he were at `#13 — G/S` [13 Gates Street] to *"SPEND THE PM WITH ME AS WE HAVE ENJOYED THE SAME SO MANY TIMES"*); attests `J` (`s10`) three times (`ENJOY`, `ENJOYED`).
6. **Card 6 (`11925` front / `11920` back):** Postmarked `BOSTON SEP 26 12PM MASS`. Addressed `Miss Nettie Carruth / Newton Highlands Mass`. **339 tokens / 95 words / 24 distinct symbols:** Loud hopes she caught the right train home safely, jokes about waking with a stiff neck, and writes about returning tomorrow.

## Verification & Controls

- `python replay.py --write` → `2335/2335` cipher tokens decoded (`100.00%`, `0.0%` unmarked diff across 121 lines).
- `python control.py` (5,000 random bijective permutations of all 26 attested glyphs, `seed=1880`):
  - True key score: `8000.60` (`517/677` = `76.4%` core English word hits)
  - Random controls: `mean = -155.15`, `sd = 155.06`, `max = 978.60` (max word hits = 100)
  - **`z = 52.60`**, **`0/5000` exceedances (`p < 0.000200`)**.

## Transcription doubts

- **Watermarked lower third (all 6 cards):** Historic Newton's 640 px web previews carry a semi-transparent `Historic Newton` watermark across the lower third; occluded words are marked `[watermark]` rather than guessed.
- **Stains, dense 640 px script, and pencil portrait shading (`11922`, `9283`, `9285`):** On the 640 px web scans, words obscured by ink stains (`[stain]` on `9283`), heavy pencil hatching (`9285`), or low-resolution crowding (`11922`) are marked `[?]` rather than extrapolated.
- **Short clear-text abbreviations & ligatures:** `[@]` (`exp[@]`, `ex[@]`, `my [@]`, `stiff — [@] —`), `[÷]`, `[∴]`, `[#13]`, `[G/S]`, `[BW]`, `[Hoy] [B]`, and closing `[++++]` are Loud's clear-text shorthand/ligature marks and are excluded from the cipher-token replay count.

## Remaining gaps

- **48 undigitized postcards in Historic Newton `JHA-1809.53`** (`needs-physical-access`): Only 6 of the 54 postcards are digitized online (12 images at 640 px).
- **Watermarked lower-third lines and stained/pencil-occluded spans on the 6 digitized cards** (`needs-physical-access`): Reading the remaining 48 cards and occluded spans requires unwatermarked high-resolution scans or archival consultation at Historic Newton.

## Escalation

- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, PRs, and issues (no prior solution; Nov 2026 claim expired).
- [x] Checked Historic Newton PastPerfect record `10132` (`JHA-1809.53`), Cipherbrain, and DECODE (no public key or transcription online).
- [x] Fetched all 12 digitized images from Historic Newton `/api/images/<id>` and recorded SHA-256 hashes in `sources.tsv`.
- [x] Transcribed all 6/6 digitized postcards (`2,335` tokens, `677` words) and recovered all **26/26** English letters (`s01..s26`, including `J` and `Z`).
- [x] Verified full 26-symbol key via `replay.py` (`0.0%` unmarked diff across 121 lines) and 5,000-trial permutation control (`z = 52.60`, `0/5000`).
- [ ] Request unwatermarked high-resolution scans of the remaining 48 postcards and occluded spans from Historic Newton Archives (`JHA-1809.53`).
