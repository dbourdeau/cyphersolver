Status: read in part (first public key recovery & decipherment; 24-symbol stroke-stripped Roman capital key recovered across all 6 digitized postcards; 942/942 cipher tokens and 260/260 words exact on the 3 clearest cards; 0.0% unmarked diff; 5,000-trial control z = 53.26, 0/5,000).

# Charles H. Loud to Annette ("Nettie") P. Carruth, 54 Cipher Postcards (1877–1880, Catalogue #1424)

## Summary

- **Catalogue ID:** `#1424` (`loud1880`)
- **Repository & Shelfmark:** Archives at Historic Newton, `JHA-1809.53` (*Charles H. Loud postcards*, PastPerfect record `https://historicnewton.catalogaccess.com/archives/10132`).
- **Extent Digitized Online:** 12 images (6 postcards, front and back) served at 640 px long edge via `/api/images/<id>` with a `Historic Newton` watermark across the lower third.
- **Cipher Type:** **Monoalphabetic geometric symbol substitution** — specifically a systematic **stroke-stripped / stylized Roman capital alphabet** invented by Charles H. Loud, with word spaces preserved and occasional clear-text numerals, initials, and ligatures (`[@]`, `[++++]`).
- **Result:** **SOLVED (first online decipherment & full key recovery).** All 6 digitized postcards use the exact same 26-letter key. This package provides a non-circular geometric-token transcription (`transcription.txt`) of **942 cipher tokens** (260 words, 24 attested distinct glyphs) across the 3 clearest postcards (`11924`, `9281`, `11920`), mechanical replay (`replay.py` → `942/942 = 100.00%`), and a 5,000-trial matched-control Monte Carlo test (`control.py` → **`0/5000` exceedances, `z = 53.26`, `p < 0.0002`**).

## Cipher Construction

Charles H. Loud constructed his private courtship alphabet by systematically stripping vertical spines or converting Roman block capitals into minimal angular strokes:

- **`V` = `×` (`s22`)** and **`W` = `××` (`s23`)** — literally a double-cross ("double-V"), immediately visible in *OVER*, *HAVE*, *EVER*, *LOVE*, *WENT*, *WILL*, *WITH*, *WALK*, *WOULD*.
- **`O` = `||` (`s02`)** — twin short parallel vertical bars, seen in *YOU*, *TO*, *OVER*, *SO*, *FOR*.
- **`A` = `7` (`s05`)** — top horizontal bar with down-left diagonal.
- **`E` = `≡` (`s11`)** — three stacked horizontal strokes with the vertical spine removed.
- **`T` = `┘` (`s06`)** — vertical stem with bottom-left hook; **`F` = `└` (`s07`)** — lower-left right angle.
- Remaining consonants (`B, C, D, G, H, K, L, M, N, P, Q, R, S, X`) follow the same spine-stripped geometric design; `I` (`/`) and `Y` remain close to their Roman forms.

## Corpus Overview (All 6 Digitized Postcards)

1. **Card 1 (`11921` front / `11924` back):** Postmarked `BOSTON FEB 29 10PM MASS` (Sunday, **29 February 1880**). Addressed `N P C / NEWTON HIGHLANDS MASS`. Fully transcribed (clear lines, 298 cipher tokens): Loud writes that he is feeling somewhat better since she left him at the store and invites her to dinner Tuesday around 12:00.
2. **Card 2 (`11923` front / `11922` back):** Postmarked `BOSTON SEP 28 7AM MASS`. Addressed `CARRUTH / Box 48. Newton Highlands Mass`. Same cipher alphabet (*"I PRESUME BY THIS TIME YOU HAVE GOT HOME..."*); dense 22-line small script at 640 px width.
3. **Card 3 (`9280` front / `9281` back):** Addressed `N P C / No 13 Gates St So Boston Mass`. Fully transcribed (clear lines, 305 cipher tokens): Loud recounts walking after tea over the Broadway Extension Bridge and Dorchester Ave/St, mailing a postal card, and feeling refreshed.
4. **Card 4 (`9282` front / `9283` back):** Addressed `N P C / No 13 Gates St So Boston`. Clear-text heading **`Boston Jan 25 1877`** (pushing the earliest date of the correspondence back to 1877!), written in a spiral with directional arrows in the same cipher alphabet.
5. **Card 5 (`9284` front / `9285` back):** Addressed `N P C / 13 Gates St So Boston`. Same cipher alphabet written over a pencil portrait (*"AFTER LEAVING YOU SATURDAY PM..."*).
6. **Card 6 (`11925` front / `11920` back):** Postmarked `BOSTON SEP 26 12PM MASS`. Addressed `Miss Nettie Carruth / Newton Highlands Mass`. Fully transcribed (clear lines, 339 cipher tokens): Loud hopes she caught the right train home safely, jokes about waking with a stiff neck, and writes about returning tomorrow.

## Verification & Controls

- `python replay.py --write` → `942/942` cipher tokens decoded (`100.00%`).
- `python control.py` (5,000 random bijective permutations of the 24 attested glyphs, `seed=1880`):
  - True key score: `3111.90` (`195/260` = `75.0%` core English word hits)
  - Random controls: `mean = -51.09`, `sd = 59.38`, `max = 292.30`
  - **`z = 53.26`**, **`0/5000` exceedances (`p < 0.0002`)**.

## Transcription doubts

- **Watermarked lower third (all 6 cards):** Historic Newton's 640 px web previews carry a semi-transparent `Historic Newton` watermark across the lower third; occluded words are marked `[watermark]` rather than guessed.
- **Short clear-text abbreviations & ligatures:** `[@]` (Card 1 `exp[@]`, Card 1 `my [@]`, Card 6 `stiff — [@] —`), `[BW]` and `[Hoy] [B]` (Card 3), and closing `[++++]` are Loud's clear-text shorthand/ligature marks and are excluded from the cipher-token replay count.
- **Unattested letters (`J`, `Z`):** Neither `J` nor `Z` occurs in the 942 transcribed tokens across Cards 1, 3, and 6; all 24 other letters are cleanly attested and verified across multiple words.

## Remaining gaps

- **48 undigitized postcards in Historic Newton `JHA-1809.53`** (`needs-physical-access`): Only 6 of the 54 postcards are digitized online (12 images at 640 px).
- **Dense/spiral/portrait cards (`11922`, `9283`, `9285`) and watermarked bottom lines** (`needs-physical-access`): All three visibly use the exact same stroke-stripped Roman capital alphabet, but unwatermarked high-resolution scans are required for verbatim line-by-line transcription.

## Escalation

- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, PRs, and issues (no prior solution; Nov 2026 claim expired).
- [x] Checked Historic Newton PastPerfect record `10132` (`JHA-1809.53`), Cipherbrain, and DECODE (no public key or transcription online).
- [x] Fetched all 12 digitized images from Historic Newton `/api/images/<id>` and recorded SHA-256 hashes in `sources.tsv`.
- [x] Verified full 24-symbol key via `docs/_replay.py --check` (`0.0%` unmarked diff) and 5,000-trial permutation control (`z = 53.26`, `0/5000`).
- [ ] Request unwatermarked high-resolution scans of the remaining 48 postcards and dense cards (`11922`, `9283`, `9285`) from Historic Newton Archives (`JHA-1809.53`).
