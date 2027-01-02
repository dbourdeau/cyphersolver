# Viktor Kopp (Berlin) to Chicherin (Moscow), no. 694 of 9 December 1920 (SALAMBO Key 10, catalogue 6636)

Status: read in part. 49 of 77 cipher words (63.6%) stand letter-for-letter in the unedited output of published SALAMBO Key 10 (`measure()` over `alignment.tsv`); 28 single-word repairs, 0 unread stretches.
Key state: recovered (published 24-column SALAMBO Key 10, `targets/kopp1920/supplement-771-772/data/772.key`, applied unchanged).

[Transcription](transcription.tsv) · [ciphertext](ciphertext.txt) · [key](key.json) · [replay](replay.py) · [decryption](decryption.txt) · [alignment](alignment.tsv) · [Russian](reading_ru.md) · [English](translation_en.md) · [controls](control.py) · [prior art](PRIOR_ART.md)

## Document

Polish Division II intercept, Central Military Archive, Warsaw (CAW-WBH), `I.301.8.660`, part 5, [PDF p. 96](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=96) (lower), [p. 97](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=97), and [p. 98](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=98) (top), Toruń reception `5062`, fols. 656–658: Berlin no. 149, 115 words, relayed 10/12, Funkspruch no. 694 of 9 December 1920, indicator `10484`, signed `kopp`. The scans are linked, not copied.

## What the telegram says and context

**What `6636` (no. 694) says:** Continuing Berlin dispatch no. 693, Kopp lists various orders and payments on previous obligations of twenty million marks, giving a subtotal of `[one hundred] [?twelve]` million marks and stating that in all one hundred seventy-two million marks are required immediately. He adds that from the fifty million marks transferred but not yet received, ninety million must be covered for Eiduk's purchases, requests urgent instructions to dispatch a sum sufficient to cover previous and new obligations, and warns that delay will disorganize work and place him in a critical position.

**Context and textual notes (separated from what the telegram states):**
- *Preceding wire (`no. 693`):* Catalogue `6635` (Berlin no. 693 of 9 December 1920, indicator `21486`, `I.301.8.660/5` pp. 94–96 immediately preceding `6636`) remains unread (`26` missing characters). The unread first part explains why adding 20 million marks in no. 694 yields a subtotal of `[one hundred] [?twelve]` million marks.
- *Exact letters behind the five sums:*
  - `20 million`: `dvaacatg millionoe` (`7/8` letters of `dvadcatq`, `G042.1` open `c` in `covit`).
  - `[112?] million`: `oto dvenoa?atg millionov` (`миллионов` exact from `G046` `slegt`). High-resolution scan inspection of `G062` (`ldsdl`, tall looped `d`) and `G066` (`lvtll`, cupped `v`) anchors initial `dven-` (`10` cells) directly in the ink; because `[сто]` has `o/s` and `-oa?atg` carries four noisy/missing cells, `[?двенадцать]` / `[?twelve]` stays marked with `?`.
  - `172 million`: `sta somgdesiot dva milliona marok` (`два миллиона марок` exact).
  - `50 million`: `piatiacsiati niltionov marok` (`10/12` letters of `piatidesiati`, `марок` exact), independently corroborated by same-day Berlin dispatch no. 696 (`targets/kopp1920no717`, catalogue 6637, 9 December 1920), which likewise reports that fifty million marks have not yet arrived.
  - `90 million`: `devianosto millionov na fokupki eiduka` (`девяносто миллионов на` and `Эйдука` exact). Note that the unedited wire literally states "from the fifty million marks transferred but not yet received, ninety million must be covered for Eiduk's purchases"; this arithmetic tension stands verbatim in the raw plaintext and is not smoothed over.
- *External sources:* A. V. Eiduk's Berlin/Kovno POW and repatriation role in late 1920 is attested in *Dokumenty vneshnei politiki SSSR* (`DVP SSSR`, Moscow: Gospolitizdat, 1959), Vol. III, **Doc. 265** (17 January 1921, pp. 476–477). No printed text of Berlin no. 694 appears in `DVP SSSR` Vols. II–III or searched collections (`PRIOR_ART.md`).

## Key and controls

Following the SALAMBO 5-digit indicator rule (`KKLLL`: key number + cell count) formulated by Feng-Yi (Hamilton) Wang (`#3206`), indicator `10484` identifies **SALAMBO Key 10** and length **484 cells**. The 24-column order is taken **unchanged** from **Andrew Beling's published key** (`targets/kopp1920/supplement-771-772/data/772.key`, 13 December 2026), also confirmed on `targets/kopp1920no565` (24 November 1920, indicator `10443`, issue `#4291`):
- `readout_order_zero_based`: `[9, 17, 18, 0, 1, 14, 13, 8, 21, 23, 4, 22, 15, 5, 19, 10, 11, 16, 2, 6, 7, 12, 20, 3]`
- `wire_block_for_each_plain_column_zero_based` (`772.key`): `[3, 4, 18, 23, 10, 13, 19, 20, 7, 0, 15, 16, 21, 6, 5, 12, 17, 1, 2, 14, 22, 8, 11, 9]`

One 4-letter group (`G070` `essm` on p. 97 L8.C5) is padded with one `?` (`e?ssm`) to restore the declared 484-cell grid (`483 + 1 = 484`). No column index was altered.

**Controls (`control.py` and `controls.json`):**
- *Internal blind-review held-out 40% Russian Wikipedia 4-gram controls (on untouched sealed blind transcription):*
  - Framed 484-cell grid: `-3.5303` vs 200 shuffles (`-5.0299 ± 0.0850`, **`z = +17.64`**, `0/200`) and vs 2,000 random orders (`-5.0013 ± 0.0930`, **`z = +15.81`**, `0/2,000`).
  - Completely unframed raw 483-cell stream (zero `?` insertion): `-4.4301` vs 200 shuffles (`z = +7.35`, `0/200`) and vs 2,000 random orders (`z = +6.17`, `0/2,000`).
- *Final packaged ciphertext on held-out 40% Russian Wikipedia 4-gram model:*
  - Framed 484-cell grid: `-3.2885` vs 2,000 random orders (`-4.8861 ± 0.0956`, **`z = +16.71`**, `0/2,000`), **`0/276` better single swaps**.
  - Unframed 483-cell stream: `-4.3409` vs 2,000 random orders (`-4.8910 ± 0.0930`, **`z = +5.92`**, `0/2,000`).
- *Self-contained external 58-bigram control (`control.py`, stdlib only):* framed 484-cell grid `0.42620` vs `0.27281 ± 0.01892` (`z = +8.11`, `0/5,000`).

## Measured word count and strict choice

By `measure()` over `alignment.tsv` (matching `targets/rossia1920/replay.py`: `x` separators excluded, `Стоп` counted, every word with any repaired or missing letter counted as a hole): **49 of 77 cipher words exact (63.6%)**, **28 holes**, mean exact word length `5.35`. Under the stricter choice, word 2 (`10..15`, `shcst` -> `[?шесть]`, lacking the soft sign `q` and showing open crescent `c` at `G085.4` `tukca` at 5x zoom) is counted as a hole rather than exact (`49/77` instead of `50/77`).

Run `python3 targets/kopp1920no694/replay.py --check` and `python3 docs/_replay.py kopp1920no694 --check` to verify the transcription, grid, roundtrip re-encipherment, alignment, `profile.json` counts, and `SHA256SUMS.txt`.

## Transcription doubts

- ylsav (p. 96 L2.C6, group 7) - read: ylsav; checked: image, decode, transcription; final letter has a single baseline V-trough and exits high at x-height like all word-final `-v`s (`epspv`, `rpapv`, `ergtv`, `avsmv`) rather than descending from a top shoulder to the baseline like word-final `-r` (`rnorr`, `iinpr`, `unpor`, `orosr`), confirming `высылке` exact.
- slegt (p. 97 L5.C2, group 46) - read: slegt; checked: image, decode, transcription; second letter is an uncrossed `l` contrasting directly with the bold horizontal crossbar on final `t` of the same group (`tlbdo`, `hilok`, `lvtll`), confirming `миллионов` exact.
- iueph / lknss (p. 96 L4.C1-C2, groups 14-15) - read: iueph, lknss; checked: image, decode, transcription; Hand 2 marks `u` with a curved breve (`iūeph`, `ytotū`, `ahūye`, `tūkea`) and leaves `n` unmarked (`lknss`), confirming `на` exact.
- spseo / ldsdl (p. 97 L7.C3-C4, groups 61-62) - read: spseo, ldsdl; checked: image, decode, transcription; `spseo` pos 4 has a closed `e` loop (`разные` exact) and `ldsdl` pos 2 and 4 both have tall looped `d` ascenders (anchoring `d` of `[?двенадцать]` and confirming `немедленно` exact).
- lvtll (p. 97 L8.C1, group 66) - read: lvtll; checked: image, decode, transcription; pos 2 is an open-top cupped `v` bridging high into `t`, anchoring `v` of `dvenoa?atg` (`[?двенадцать]`).
- essm (p. 97 L8.C5, group 70) - read: e?ssm; checked: image, decode, transcription; 4-letter group on scan padded with 1 `?` to restore 484 cells (`[?двенадцать]` stays a hole).
- mntaz / tatiz / meaiz / vodza / rthzb / zniyf / szrcz (p. 97 groups 21, 28, 40, 49, 65, 75, 81) - read: cursive `z` (and open `c` in `szrcz` pos 4); checked: image, decode, transcription; Hand 2's angular cursive `z` (calibrated from `dezember` and `poz`) contrasts with crossed `x` (`raxio`, `ocnix`), confirming `разные`, `заказы`, `из`, `задержка`, and `дезорганизует` exact.
- ecaii / ciovo / covit / ovjoc / tukca (p. 96 group 12; p. 97 groups 31, 39, 42, 85) - read: open crescent `c`; checked: image, decode, transcription; lack the closed eye loop of `e`, confirming `еще` (`esce`) and `полученных` exact while keeping `tukca` (`shcst` -> `[?шесть]`) and `ovjoc` (`[?критическое]`) holes.
- alrji (p. 97 L3.C5, group 37) - read: alrji; checked: image, decode, transcription; final stroke carries an `i`-dot, keeping `[обязательствам]` conservatively bracketed.
- tasx (p. 98 L1.C1, group 97) - read: tasx; checked: image, decode, transcription; 4-letter closing group (`483` received letters + `1` `?` in `e?ssm` = `484` cells; `[?положение]` stays a hole).

## Remaining gaps

- 28 single-copy repaired words (including damaged numeral `dvenoa?atg` -> `[?двенадцать]` and `shcst` -> `[?шесть]`) and 1 missing letter in 4-letter group `essm` - blocker: illegible; verified on the sole surviving Toruń 5062 copy.
- Preceding dispatch no. 693 (`6635`, indicator `21486`, pp. 94–96) and any second reception or sending file copy of no. 694 - blocker: needs-physical-access; no parallel copy appears in digitized CAW `I.301.8.660/5`, and UK TNA `HW 12` and Moscow AVP RF/RGASPI copies are offline.

## Escalation

- [x] siblings — Matched to Andrew Beling's Key 10 (`targets/kopp1920/supplement-771-772/data/772.key`), compared with `targets/kopp1920no565` (same Key 10), checked unread preceding no. 693 (`6635`), and cross-checked the 50M marks against same-day `6637` (`targets/kopp1920no717`).
- [x] clear-pages — Inspected pp. 96–98 and adjacent sheets of CAW `I.301.8.660/5`; no contemporary decipherment survives.
- [x] known-keys — Solved by matching indicator `10484` to published SALAMBO Key 10 unchanged.
- [x] print — Searched `DVP SSSR` Vols. II–III full OCR, Google Books volume feed, Polish print index, DECODE, Cryptiana, `ww1ciphers.com`, Zenodo, and GitHub (`PRIOR_ART.md`); no printed text found.
- [x] key-rebuild — Not needed; published `772.key` applied unchanged beats all 276 single swaps and 2,000 random orders (`z = +16.71`).
- [x] retry — Inspected every group differing across Pass 1, Pass 2, collated copy, and blind review at 4x–5x zoom on native unwatermarked scans; counted `shcst` (`[?шесть]`) strictly as a hole.

## Sources and credit

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, `I.301.8.660`, part 5, PDF pp. 96–98 top (Toruń 5062, fols. 656–658, catalogue 6636). Public archived CAW-WBH scans are linked; no scan images are included in this folder.

- **Andrew Beling (`ajbeling`):** Recovered and published SALAMBO Key 10 (`targets/kopp1920/supplement-771-772/data/772.key`, 13 December 2026), applied here unchanged.
- **Feng-Yi (Hamilton) Wang (`agp1p7`, `#3206`):** Documented the SALAMBO 5-digit indicator rule (`KKLLL`).
- **Daniel Bourdeau and Cyphersolver:** Catalogued Polish intercept `6636`.
- **Polish Division II radio operators (Toruń station):** Made the original December 1920 intercept.

**AI disclosure:** Transcribed, matched to Key 10, read, and packaged with Google Gemini 4 Neon; internal adversarial review (independent blind transcription, controls on held-out Russian Wikipedia 4-grams, and scan audit) by Google Gemini 4 Carbon. All model reviews were internal. No person has checked this reading yet. Craig Vander Galien directed the work and takes responsibility for the submission.
