Status: read in part (659/759 cipher words read across the 6 digitized postcards [86.8%], with 100 unread holes: Card 1 98.8%, Card 2 80.0%, Card 3 96.6%, Card 4 78.3%, Card 5 83.4%, Card 6 99.0%; 48 of 54 postcards in JHA-1809.53 are not digitized online).

# Charles H. Loud to Annette ("Nettie") P. Carruth, 54 Cipher Postcards (1877–1880, Catalogue #1424)

## Summary

- **Catalogue ID:** `#1424` (`loud1880`)
- **Repository & Shelfmark:** Archives at Historic Newton, `JHA-1809.53` (*Charles H. Loud postcards*, PastPerfect online viewer record `https://historicnewton.catalogaccess.com/archives/10132`).
- **Extent Digitized Online:** 12 images (6 postcards, front and back) displayed in the Historic Newton online viewer at 640 px long edge with a `Historic Newton` watermark across the lower third.
- **Cipher Type:** **Monoalphabetic geometric symbol substitution** — a systematic **stroke-stripped / stylized Roman capital alphabet** invented by Charles H. Loud, with word spaces preserved and occasional clear-text numerals, initials, and ligatures (`[@]`, `[÷]`, `[∴]`, `[++++]`).
- **Result:** **Read in part.** All 6 digitized postcards use the same 26-letter substitution alphabet (`s01..s26` in `key.tsv`). Across the 6 digitized cards, **659 of 759 cipher words (`86.8%`, `2,279` cipher tokens)** are read and **100 unread marks** (`[?]`, `[watermark]`, `[stain]`) are counted as 1-word holes each; 48 of the 54 postcards in `JHA-1809.53` are not digitized online.

## Verification Caveat & Visual Anchor Points

> [!IMPORTANT]
Anyone inspecting the Historic Newton online viewer (`https://historicnewton.catalogaccess.com/archives/10132`) can verify the key directly on the postcard images at these concrete visual anchor points:

1. **`V = ×` (`s22`) and `W = ××` (`s23`) — double-cross "double-V":** Immediately visible across all 6 cards in high-frequency words such as *OVER*, *HAVE*, *EVER*, *LOVE* (single `×`) versus *WENT*, *WILL*, *WITH*, *WALK*, *WOULD* (paired `××`).
2. **Underlined `7× = AV` in *Dorchester Av* (Card 3, viewer image `9281`, line 5):** Loud writes *Dorchester* twice on the same line (`DORCHESTER AV OR DORCHESTER ST`), with the two-glyph abbreviation `7×` (`A` = `7`, `V` = `×`) underlined between them, matching the South Boston address (`No 13 Gates St`) on the front (`9280`).
3. **Repeated 3-letter closing `Bye Bye` before `++++` (Card 3 `9281` & Card 4 `9283`):** Directly preceding Loud's crossed-strokes sign-off `[++++]` at the end of both cards stands an identical doubled three-glyph word (`s18 s25 s11 / s18 s25 s11` = `BYE BYE`) immediately following `LOVE AS EVER`.
4. **Clear-text spiral heading `Boston Jan 25 1877` (Card 4, viewer image `9283`):** The clockwise inward spiral with corner directional arrows begins with the clear-text date `Boston Jan 25 1877`, followed along the outer and middle turns by clearly separated words including `I WENT TO SLEEP WITH MANY HAPPY THOUGH[TS]` and `BELIEVE ME I WOULD [stain] THANK YOU FOR THE WORLD`.
5. **Postmark-matched Leap Day header `Sunday PM Feb [29]` (Card 1, viewer image `11924`):** The front (`11921`) carries the Boston postmark `FEB 29 10PM` (29 February 1880 fell on a Sunday), and the opening cipher line on the back reads `SUNDAY PM FEB [29]` with `29` in clear numerals.
6. **Rare-letter attestations `JUDGE`, `ENJOY`/`ENJOYED`, and `EXERCIZES` (Cards 2 & 5, viewer images `11922` and `9285`):** The descending-curl `J` (`s10`) appears in `YOU CAN JUDGE BY THE OTHER SIDE` (Card 2, line 5) and three times in `ENJOYED` / `ENJOY` (Card 5, lines 8, 17, 27); the descending-loop `Z` (`s26`) appears in `GOING TO HAVE ANOTHER EXERCIZES` (Card 2, line 15).

## Cipher Construction

Charles H. Loud constructed his private courtship alphabet by systematically stripping vertical spines or converting Roman block capitals into minimal angular strokes:

- **`V` = `×` (`s22`)** and **`W` = `××` (`s23`)** — single cross and double cross ("double-V").
- **`O` = `||` (`s02`)** — twin short parallel vertical bars (*YOU*, *TO*, *OVER*, *SO*, *FOR*).
- **`A` = `7` (`s05`)** — top horizontal bar with down-left diagonal.
- **`E` = `≡` (`s11`)** — three stacked horizontal strokes with the vertical spine removed.
- **`T` = `┘` (`s06`)** — vertical stem with bottom-left hook; **`F` = `└` (`s07`)** — lower-left right angle.
- **`J` (`s10`)**, **`Q` (`s21`)**, and **`Z` (`s26`)** — attested in *JUDGE* / *ENJOY* / *ENJOYED*, *QUITE*, and *EXERCIZES*.
- Remaining consonants (`B, C, D, G, H, K, L, M, N, P, R, S, X`) follow the same spine-stripped geometric design; `I` (`/`) and `Y` remain close to their Roman forms.

## Corpus Overview & Per-Card Word Counts (All 6 Digitized Postcards)

Every unread mark (`[?]`, `[watermark]`, `[stain]`) is counted as **1 hole** in `cipher_words = read_words + holes`:

| Card | Viewer image (front / back) | Date / Route | Read words | Holes | Cipher words | Read share | Tokens | Distinct |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Card 1 (`card1_11924`) | `11921` / `11924` | 29 Feb 1880 · Boston → Newton Highlands | 81 | 1 | 82 | **98.8%** (`0.987805`) | 298 | 23 |
| Card 2 (`card2_11922`) | `11923` / `11922` | 28 Sep [1879] · Boston → Newton Highlands | 168 | 42 | 210 | **80.0%** (`0.800000`) | 552 | 26 |
| Card 3 (`card3_9281`) | `9280` / `9281` | c. 1879–1880 · Boston → South Boston | 84 | 3 | 87 | **96.6%** (`0.965517`) | 305 | 23 |
| Card 4 (`card4_9283`) | `9282` / `9283` | 25 Jan 1877 (spiral) · Boston → South Boston | 90 | 25 | 115 | **78.3%** (`0.782609`) | 281 | 22 |
| Card 5 (`card5_9285`) | `9284` / `9285` | Sunday PM Mar [1877] (portrait) · Boston → South Boston | 141 | 28 | 169 | **83.4%** (`0.834320`) | 504 | 24 |
| Card 6 (`card6_11920`) | `11925` / `11920` | 26 Sep [1879] · Boston → Newton Highlands | 95 | 1 | 96 | **99.0%** (`0.989583`) | 339 | 24 |
| **Total (6 digitized cards)** | | | **659** | **100** | **759** | **86.8%** (`0.868248`) | **2,279** | **26** |

1. **Card 1 (`11924`):** Postmarked `BOSTON FEB 29 10PM MASS` (Sunday, 29 February 1880). Loud writes that he feels somewhat better since she left him at the store and invites her to dinner Tuesday around 12:00.
2. **Card 2 (`11922`):** Dense 22-line card headed `BOSTON` (*"I PRESUME BY THIS TIME YOU HAVE GOT HOME..."*, *"YOU CAN JUDGE BY THE OTHER SIDE"*, *"LET YOU DECIDE THE WEEK IF CONVENIENT"*, *"GOING TO HAVE ANOTHER EXERCIZES"*).
3. **Card 3 (`9281`):** Loud recounts walking after tea over the Broadway Extension Bridge and Dorchester Av / Dorchester St, mailing a postal card, and feeling refreshed.
4. **Card 4 (`9283`):** Clockwise inward spiral headed `Boston Jan 25 1877`; Loud writes that he went to sleep with many happy thoughts, feels much happier, and would thank her for the world.
5. **Card 5 (`9285`):** Written over a pencil profile portrait (*"DEAR NETTIE"*, *"AFTER LEAVING YOU SATURDAY PM..."*, going to the Boston Museum where *"EVEN THE HOUSE WAS PACKED TO OVERFLOWING"*, wishing he were at `#13 — G/S` [13 Gates Street] to spend the PM with her).
6. **Card 6 (`11920`):** Postmarked `BOSTON SEP 26 12PM MASS`; Loud hopes she caught the right train home safely, jokes about waking with a stiff neck, and writes about returning tomorrow.

## Verification & Controls

- `python replay.py --write` → decodes all `2,279` transcribed cipher tokens (`659` transcribed words, `0.0%` unmarked diff across 121 lines).
- `python control.py` (5,000 random bijective permutations of all 26 glyphs, `seed=1880`): true key score `7758.70` (`501/659` = `76.0%` core English word hits) vs random null `mean = -151.57`, `sd = 151.12`, `max = 936.75` (`z = 52.35`, `0/5000` exceedances).

## Transcription doubts

- **Watermarked lower third (all 6 cards)** - read: `[watermark]`, no letters given; checked: image, decode (by the contributor in the web viewer; the maintainers did not compare the cards sign by sign); Historic Newton's 640 px web previews carry a semi-transparent `Historic Newton` watermark across the lower third; occluded words are marked `[watermark]` and counted as holes.
- **Stains, dense 640 px script, and pencil portrait shading (`11922`, `9283`, `9285`)** - read: `[?]` or `[stain]`, no letters given; checked: image, decode (by the contributor); words obscured by ink stains (`[stain]` on `9283`), heavy pencil hatching (`9285`), or low-resolution crowding (`11922`) — including previously garbled spans on Card 2 (lines 7–8 and line 14 before *going to have another exercizes*) and Card 4 (line 11) — are marked `[?]` and counted as 1-word holes each rather than guessed.
- **Short clear-text abbreviations & ligatures** - read: as marks, no value given; checked: image, decode (by the contributor); `[@]` (`exp[@]`, `ex[@]`, `my [@]`, `stiff — [@] —`), `[÷]`, `[∴]`, `[#13]`, `[G/S]`, `[BW]`, `[HOY] [B]`, and closing `[++++]` are Loud's clear-text shorthand/ligature marks and are excluded from the cipher-word count.

## Remaining gaps

- **48 undigitized postcards in Historic Newton `JHA-1809.53`** - blocker: needs-physical-access; only 6 of the 54 postcards are digitized online in the viewer at `https://historicnewton.catalogaccess.com/archives/10132`.
- **100 watermarked, stained, or illegible word-holes across the 6 digitized cards** - blocker: needs-physical-access; reading the remaining 48 cards and occluded spans requires unwatermarked high-resolution scans or archival consultation at Historic Newton.

## Escalation

- [x] siblings: all six cards that are online were used; the other 48 of the 54 are not digitized.
- [x] clear-pages: the archive says that one card has been deciphered and transcribed; that text is not online and was not seen.
- [x] known-keys: no earlier key is known; one key opens all six cards.
- [x] print: web searches for the names and the collection found no edition (PRIOR_ART.md).
- [x] key-rebuild: all 26 letters have a value.
- [n/a] retry: the open words are under the watermark, stained or too small on the web images; a second look in the viewer was asked for in the review of PR #3580.
- [x] siblings: all six cards that are online were used; the other 48 of the 54 are not digitized.
- [x] clear-pages: the archive says that one card has been deciphered and transcribed; that text is not online and was not seen.
- [x] known-keys: no earlier key is known; one key opens all six cards.
- [x] print: web searches for the names and the collection found no edition (PRIOR_ART.md).
- [x] key-rebuild: all 26 letters have a value.
- [n/a] retry: the open words are under the watermark, stained or too small on the web images; a second look in the viewer was asked for in the review of PR #3580.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, PRs, and issues (no prior solution; Nov 2026 claim expired).
- [x] Checked Historic Newton PastPerfect record `10132` (`https://historicnewton.catalogaccess.com/archives/10132`), Cipherbrain, and DECODE (no public key or transcription online).
- [x] Transcribed the legible lines of all 6 digitized postcards (`659` read words, `100` holes, `759` total cipher words, `2,279` tokens) and documented concrete visual anchor points for independent verification on the viewer images.
- [ ] Request unwatermarked high-resolution scans of the remaining 48 postcards and occluded spans from Historic Newton Archives (`JHA-1809.53`).
