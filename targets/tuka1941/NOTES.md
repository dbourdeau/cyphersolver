# Vojtech Tuka to the Slovak mission in Moscow, cipher telegram 28041 (c. 14 February 1941)

Status: attempted, open (not read; not solved). Complete 188-letter 16x-audited facsimile transcription (`transcription.txt`), 8-telegram `System K` sibling table (`siblings_system_k.tsv`, 1,264 pooled letters, 0 `W`s), a date of c. 14 February 1941, inferred from the registration numbers of dated siblings and the header `K 14` (the sheet carries no date), Bratislava HQ provenance note, and reproducible equal-effort Slovak controls (`reproduce_controls.py`), contributed by impossiblebearclaw.

Catalogue 5280.

## Source and image rights
- Slovenský národný archív (SNA), Bratislava, fond *Ministerstvo zahraničných vecí* (MZV), box 40, registration `28041`, header `K 14 183`.
- Published facsimile: Eugen Antal, Pavol Zajac, and Otokar Grošek, "Diplomatic Ciphers Used by Slovak Attaché During the WW2," *HistoCrypt 2020*, Linköping Electronic Conference Proceedings 171 (2020), fig. 6, p. 29 (`https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf#page=9`, SHA-256 `3f48f61a10ac371b153379aa3a9afc951511bdaba3fbda264e09974541c22610`; native XObject `p09_img01_Im0.jpg`, `frames.tsv`).
- Image-rights notice: The scan is linked to the published HistoCrypt 2020 facsimile; republication rights for the underlying Slovenský národný archív image were not verified. Zero PDF or image binaries are committed in this folder.

## System K, the Štolba machine, and archival provenance
- In print, Antal & Zajac (online Dec 2021, issue 2023, *The first Czechoslovak cipher machine*, *Cryptologia* 47(3), pp. 239-260, DOI `10.1080/01611194.2021.1998809`; Crypto Museum `cryptomuseum.com/crypto/stolba/`) and Antal, Reuvers & Zajac (online Aug 2024, issue 2025, *The Condenser PBJ cipher machine*, *Cryptologia* 49(4), pp. 348-371, DOI `10.1080/01611194.2024.2372254`) document Col. Josef Štolba's 25-letter (`W`-less: `ABCDEFGHIJKLMNOPQRSTUVXYZ`) pneumatic 9-rotor cipher machine, its WWII Slovak army and diplomatic use, its 9-letter daily key plus doubled `3+3` (6-letter) message indicator, and all 9 rotor wirings (`R1-R9`) plus both entry discs (`ED1`, `ED2`), while noting that the air-vent blocking pins and Selector wiring remained unresolved after >170,000 CPU hours.
- Our 8-telegram `System K` facsimile audit (`siblings_system_k.tsv`, verified by `reproduce_controls.py`) supplies strong structural and archival evidence linking MZV `System K` to the Štolba machine: `0` occurrences of `W` across `1,264` pooled letters (26-letter uniform null probability `2.95e-22`), pooled `IC1 = 0.03980`, and `7/7` sibling header counts including the 6-letter indicator prefix. On `#5280`, the 6-letter prefix is `CZJCKL` (`(c1,c4)=(C,C)`, `(c2,c5)=(Z,K)`, `(c3,c6)=(J,L)`), leaving a `182`-letter encrypted body (`S_182_drop_head6`).
- **Bratislava HQ outgoing copy and inferred date, c. 14 February 1941:** Figure 6 is addressed `Slovacka Misija / Do rúk vyslanca / Moskva`, signed `Tuka / 28041`, and endorsed in black ink `Vidi p. šéf prezídia:` ("Seen by the Head of the Presidium:"), indicating that it is the Bratislava MZV headquarters outgoing file copy rather than a Moscow legation sheet. While Moscow destroyed its cipher manuals before evacuating in June 1941, Bratislava MZV's 1941 *Podací protokol* or outgoing Slovak cleartext draft (*koncept*) for `28041/1941` may survive in SNA Bratislava fond MZV. Sibling box 40 `280xx/1941` dispatches (`#5353` `28013` 16 Jan 1941, `#5354` `28017` 21 Jan 1941, `#5454` `28020` 24 Jan 1941, `#5355` `28033` visually checked as handwritten `8/II. 41` = 8 Feb 1941 on HCPortal 75, and Dr. Šulík's circular `28.090` in March 1941) bracket `28041`, and the `14` of its header `K 14 183` then gives **c. 14 February 1941, inferred from the registration numbers of dated siblings and the header `K 14`**. No date is written on the sheet.

## Eight-telegram `System K` sibling audit (`siblings_system_k.tsv`)
- Visual transcription of `#5280` plus all 7 accessible `System K` sibling facsimiles in `catalogue.json` (`#5353` `K 16 142` = 142, `#5354` `K 21 215` = 215, `#5454` `K 24 30` = 30, `#5355` `K 8 183` = 183, `#5366` `K 14 75` = 75, `#5367` `K 14 116` = 116, `#5368` `K 23 315` = 315) is bundled in `siblings_system_k.tsv` and checked programmatically by `reproduce_controls.py`:
  - **Header convention:** `7/7` siblings match their stated header count exactly, indicating that MZV `K` headers count total typed letters including the 6-letter indicator. On `#5280`, where `183` sits slightly elevated above `K 14` while the body has `37 x 5 + 3 = 188` letters, `183` is a 1-group clerk counting error for `188`.
  - **Pooled `W` absence:** `0` `W`s in `1,264` pooled letters (`p = 2.95e-22` under a uniform 26-letter null), pooled `IC1 = 0.03980`.
  - **Depth and indicator check:** `0` same-day pairs, `0` repeated 6-letter indicators, and `#5368` (315 letters, 23 Oct 1940) is a single continuous 8-line block with no repeated indicator.

## Structural diagnostics, Štolba screen, and equal-effort controls (`reproduce_controls.py --full`)
- `reproduce_controls.py --full` (100% stdlib, 105k-char Slovak bigram/trigram/quadgram LM, 0 disk writes by default) evaluates **7 indicator slices** (`S_188_full`, `S_182_drop_head6`, `S_183_drop_g1`, `S_185_drop_tail3`, `S_185_drop_head3`, `S_179_drop_head6_tail3`, `S_180_drop_g1_tail3`):
  - `S_188_full`: `N=188`, `K=25` (`W` missing), `IC1 = 0.03942` (25-letter uniform `0.04000`), `IC2 = 0.00160`, `H1 = 4.5583` bits, `chi2_unif_25 = 21.31` (`df=24`, `p ~ 0.62`), `chi2_unif_26 = 29.68`, `chi2_sk_25 = 999.75`, `X_X = 10`, top lags `18` (`0.0765`), `8` (`0.0722`), `23` (`0.0667`).
  - `S_182_drop_head6` (primary body slice): `N=182`, `K=25` (`W` missing), `IC1 = 0.03940`, `IC2 = 0.00171`, `H1 = 4.5572`, `chi2_unif_25 = 21.30`, `chi2_unif_26 = 29.43`, `chi2_sk_25 = 1028.68`.
  - 5-group positional marginals (`pos 1..5`): `IC1 = 0.03003-0.03983`, vowel shares `0.132-0.316`.
- **Published Štolba wiring and baseline stepping screen (`stolba_wiring_and_stepping`):** All `11` published 25-letter wirings (`R1-R9`, `ED1`, `ED2`) verify as bijections on `ALPHA25`. Degenerate stepping of `ED1 -> R1..R6 -> ED2` on `S_182_drop_head6` against `20` equal-effort shuffled controls yields noise-level scores: 200 static rotor states `97.29` vs `91.25 +/- 2.26` (`z = +2.67`), and 500 regular single-fast-rotor `R1` odometer states `95.57` vs `92.98 +/- 1.63` (`z = +1.59`).
- **Equal-effort controls on `S_182_drop_head6` (`n_ctrl = 20` shuffled + `n_ctrl = 20` length-matched held-out Slovak synthetic controls across all 5 models):**
  - **Model 1 (Slovak Hand Cipher `C`, monoalphabetic fwd & rev):** `mod25` syn `13/20` (mean `0.808`, max `1.000`), real `z_fwd = +0.80`, `z_rev = -0.33`; `mod26` syn `8/20` (mean `0.659`, max `1.000`), real `z_fwd = -0.57`, `z_rev = +0.73` (not found by this solver).
  - **Model 2 (Transposition `XQ`/`R`):** flat unigram `chi2_sk_25 = 1028.68` separates `#5280` from bare transposition; single columnar widths `7..16` real `z = -1.87` (syn `3/20`, mean `0.309`; underdetermined for this SA budget).
  - **Model 3 (Periodic `Vigenère`/`Beaufort`/`Variant Beaufort`, `p = 1..25`, all 3 modes on real and shuffled):** `mod25` real `z = -0.57` (syn `p5: 15/20`, `p8: 16/20`, `p12: 9/20`, `p18: 0/20`); `mod26` real `z = -2.99` (syn `p5: 19/20`, `p8: 18/20`, `p12: 16/20`, `p18: 1/20`).
  - **Model 4 (Autokey `L = 1..12` at `iters = 25` & Progressive `unit = 1, 5`):** `mod25` autokey syn `20/20` (mean `0.987`), real `z = -1.61`, progressive syn `20/20`, real `z = -1.82`; `mod26` autokey syn `18/20` (mean `0.930`), real `z = -1.37`, progressive syn `20/20`, real `z = -0.20`.
  - **Model 5 (Straight-stator Kryha-39, `pi_out = identity`, 17 sectors):** `mod25` syn `2/20` (mean `0.330`), real `130.73` vs `129.07 +/- 2.79` (`z = +0.59`); `mod26` syn `2/20` (mean `0.317`), real `127.48` vs `125.94 +/- 2.11` (`z = +0.73`; underdetermined at `N = 182`).

## Checker outputs
- `docs/_check_reading.py tuka1941` (rc=0): (no output; no reading files to score)

## Transcription doubts
- `c` (`L1g6 pos 5, yhlmc`) - read: `c`; checked: image; 16x crop shows an open right side with no horizontal crossbar, matching `c` in `plhec` rather than `e` in `evmyn`.
- `c` (`L2g1 pos 1, cmakv`) - read: `c`; checked: image; 16x crop shows an open right aperture matching `c` in `czjck` rather than closed oval `o` in `vadco`.
- `c` (`L2g3 pos 3, hfcpm`) - read: `c`; checked: image; 16x crop shows an open right side without the central bar of `e` in `plhec` and `ekota`.
- `z` (`L2g7 pos 3, mmzkg`) - read: `z`; checked: image; 16x crop shows flat horizontal top and bottom bars with a diagonal stroke matching `z` in `lzlsa` and `fszze`, distinct from curved `s` in `alisf`.
- `m` (`L5g6 pos 2, gmhuh`) - read: `m`; checked: image; 16x crop shows full three-leg width matching `m` in `mmzkg`, `cmakv`, and `mlbaq`, distinct from single-bowl `a`.
- `z` (`L5g3 pos 3, rbzfj`) - read: `z`; checked: image; tiny red ink speck touches the diagonal while the black horizontal bars and diagonal match `z` in `lzlsa` and `fszze`.
- `ch` (`L5g5 pos 3-4, aechu`) - read: `ch`; checked: image; faint red smudge lies below the baseline and leaves the black `c` and `h` strokes clear.
- `183` (`header K 14 183 vs 188 typed letters`) - read: `188` typed letters (`37 x 5 + 3`); checked: image; `183` sits slightly above `K 14` and undercounts by one 5-letter group relative to the 7/7 sibling `System K` convention that counts total typed letters including the 6-letter indicator.

## Remaining gaps
- Unresolved Štolba pneumatic Selector / control-rotor blocking-pin logic and missing 9-letter daily key for the day (c. 14 February 1941, inferred) - blocker: no-key-material; all 9 rotor wirings and `ED1`/`ED2` are published, while Selector/pin stepping remains unreconstructed despite >170,000 CPU hours (Antal & Zajac 2021/2023).
- Slovenský národný archív (Bratislava) fond MZV box 40 / 1941 Presidium *Podací protokol* and outgoing cleartext *koncept* for `28041/1941` (endorsed `Vidi p. šéf prezídia:`), plus Štolba files in ABS Prague (`BF 395`), VÚA Prague, and VHA Bratislava - blocker: needs-physical-access; not digitized online.

## Escalation
- [x] siblings: transcribed and audited all 7 accessible `System K` sibling facsimiles in `catalogue.json` (`#5353`, `#5354`, `#5454`, `#5355`, `#5366`, `#5367`, `#5368`) in `siblings_system_k.tsv` (`1,264` pooled letters, `0` `W`s, 7/7 exact header counts, 0 same-day pairs).
- [x] clear-pages: transcribed all clear framing text (`Slovacka Misija`, `Do rúk vyslanca`, `Moskva`, `K 14 183`, `Tuka`, `28041`, `Vidi p. šéf prezídia:`) and checked handwritten `8/II. 41` on sibling `28033`.
- [x] known-keys: verified all 11 published 25-letter Štolba wirings (`R1-R9`, `ED1`, `ED2`) from Antal & Zajac (2021/2023) / Crypto Museum and checked HCPortal AI Decipherment Register (`0` hits).
- [x] print: searched HistoCrypt 2020, *Cryptologia* (2021/2023, 2024/2025), MysteryTwister, and Slovak cryptology literature (`0` published readings for `28041`).
- [x] key-rebuild: ran reproducible pure-stdlib 25-letter & 26-letter equal-effort controls (`n_ctrl = 20`) across 7 indicator slices, 5 cipher models, and Štolba baseline stepping (`reproduce_controls.py --full`).
- [x] retry: completed dual-pass transcription and 16x comparative heavy-ribbon glyph audit across all 188 letters.
