# Berlin to Chicherin (Moscow), SALAMBO Key 68: no. 717 of 10 December 1920 (catalogue 6634) and no. 696 of 9 December 1920 (catalogue 6637)

Status: decoded, not read (49 of 167 cipher words exact, 29.3%, across both documents: catalogue 6634 42 of 131, 32.1%; catalogue 6637 7 of 36, 19.4%; both marked `decoded, not read`).
Key state: recovered (new 24-column SALAMBO Key 68, recovered from ciphertext alone on 6634 and confirmed unchanged on 6637).

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **6634** ([transcription](6634/transcription.tsv) · [ciphertext](6634/ciphertext.txt) · [decryption](6634/decryption.txt) · [alignment](6634/alignment.tsv) · [Russian](6634/reading_ru.md) · [English](6634/translation_en.md))
- **6637** ([transcription](6637/transcription.tsv) · [ciphertext](6637/ciphertext.txt) · [decryption](6637/decryption.txt) · [alignment](6637/alignment.tsv) · [Russian](6637/reading_ru.md) · [English](6637/translation_en.md))
- Shared: [key](key.json) · [replay](replay.py) · [controls](control.py) · [control results](controls.json) · [sources](sources.tsv) · [prior art](PRIOR_ART.md)

## Documents and continuation of `kopp1920ind95766`

Both radiograms are Polish Division II intercepts from the Central Military Archive, Warsaw (CAW-WBH), `I.301.8.660`, part 5 (scans linked, not copied):

- **Catalogue 6634 (Berlin no. 717, 10 December 1920, relayed 11/12; Toruń 57/3, fol. 651):** [part 5 p. 90](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=90) (lower) and [part 5 p. 91](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=91) (upper). Indicator `68752` (Key 68, 752 cells). The catalogue dates the entry 12 December; the sheet explicitly reads `funkspruch nummer 717 vom 10 dezember 1920`.
  **Continuation of `kopp1920ind95766`:** On pp. 89–90 immediately above `6634`, Toruń 57/2 (`targets/kopp1920ind95766`, catalogue 12115, indicator `95766`, Key 95, solved by Jacob Houtrouw / TheLightningCount in issue `#3759`) broke off after `Eiduk. prod. sled.` ("continuation follows"). In `#3759`, Houtrouw noted that Berlin no. 163 / Funkspruch 717 (`68752`) immediately below it "may be that continuation; I have not looked at it." Deciphering `6634` confirms that hypothesis directly: it opens `[?Прод. номера] семь [один] шесть Эйдука` ("Continuation of number seven one six of Eiduk"), establishing both that catalogue `12115` is Berlin no. 716 of 10 December 1920 and that `6634` (no. 717) is its direct continuation under a rotated SALAMBO key (Key 68 instead of Key 95).
- **Catalogue 6637 (Berlin no. 696, 9 December 1920, relayed 10/12; Toruń 5063, fol. 658):** [part 5 p. 98](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=98) (middle). Closing indicator `68226` (Key 68, 226 cells; the spelled opening omits the middle `2`). Because pencil/transmission noise leaves only 7 of 36 cipher words letter-exact (19.4%), `6637` is classified `decoded, not read` and bundled here under Key 68 as an independent zero-refit confirmation of the column order.

## What the telegrams say and historical context

**What `6634` (no. 717) says:** Continuing no. 716 of Eiduk, the telegram states that among the ten detained persons are the nephew `[…] [?Teleki]` and Count `[?Károlyi]`. The sender reports dispatching a telegram that day to Professor `[?Nansen]` `[?and]` to the representative of the Hungarian government with whom the sender had previously conducted negotiations. The sender recommends that if the first party from Hungary has already arrived in Russia, Moscow should nevertheless select from the thousand detained Hungarian officers an equal number of `"[…]"` origin, arguing that this step will not harm the Hungarian People's Commissars and will instead show that the Soviet Republic will not stop short of extreme `[?reprisals]`. After an unread 23-cell passage (Row 25) and a mention of a trip in `[?East] [?Prussia]`, the sender states that if funds arrive in the next few days to pay for an order placed for `[…]`, the sender will immediately depart for Moscow. Signed `[?Eiduk]`.

**What `6637` (no. 696, `decoded, not read`) says:** Addressed to Lezhava with a copy transmitted to `[?Solomon]`, it states that `[…]` fifty million marks have not yet arrived, asks for a telegraphic transfer of at least part of the sum given the desperate situation, and reports that today `[…]` payments exceed the treasury cash balance by three million. Signed Kopp.

**Historical sources (separated from what the telegrams state):**
- *Hungarian officers and People's Commissars (`6634`):* The telegram itself names only `Эйдука` / `[?Эйдук]`, `[?Телеки]`, `граф [?Кароли]`, `[профессору] [?Нансену]`, an unnamed representative of the Hungarian government, the thousand Hungarian officers, the ten set apart, and the Hungarian People's Commissars. External Soviet diplomatic documents establish the contemporary context: in *Dokumenty vneshnei politiki SSSR* (`DVP SSSR`, Moscow: Gospolitizdat, 1959), Vol. III, **Doc. 41** (6 August 1920, No. 1117, pp. 89–90) and **Doc. 174** (12 November 1920, No. 8563, pp. 325–326), Chicherin addressed radio notes to Hungarian Foreign Minister Count Pál Teleki as ten former People's Commissars of the 1919 Hungarian Soviet Republic stood trial in Budapest, stating that Soviet authorities held 1,000 Hungarian officers in Russia and naming ten officers as hostages, headed by Major Árpád Károlyi and including Lieutenant Count Valentin (Bálint) Széchényi. The telegram's `граф [?Кароли]` does not match Major Árpád Károlyi's military rank in Docs. 41 and 174, and `[?Телеки]` (`texileki`, 8 cells) is severely garbled and remains marked with `?`.
- *Hungarian envoy and Fridtjof Nansen (inferred):* `DVP SSSR`, Vol. II (Moscow, 1958), **Doc. 357** (21 May 1920, pp. 539–541) prints the Copenhagen POW repatriation agreement signed by M. Litvinov and Dr. Mihály Jungerth (head of section, Royal Hungarian Foreign Ministry); Vol. III, **Doc. 241** (30 December 1920, No. 11931, pp. 439–440) and **endnote 22** (pp. 666–667) record Jungerth's subsequent talks with Litvinov in Reval (January 1921), the Budapest trial sentences (four former People's Commissars sentenced to death, six to life imprisonment), and the 28 July 1921 Riga exchange agreement (400 Hungarian communists for Hungarian officer POWs). That Jungerth is the unnamed Hungarian representative mentioned in `6634` is an external inference, not stated in the telegram. Vol. III, **Doc. 55** (11 August 1920, pp. 117–118) attests Fridtjof Nansen's intermediary role in 1920 prisoner repatriation, and **Doc. 265** (17 January 1921, pp. 476–477) cites Eiduk's September 1920 Kovno memorandum on repatriating prisoners of war and interned Red Army soldiers from Germany.
- *Lezhava, `[?Solomon]`, and the 50 million marks (`6637`):* `DVP SSSR`, Vol. III, **Doc. 164** (1 November 1920, pp. 310–311) attests A. Lezhava as Acting People's Commissar for Foreign Trade. The 50 million marks not yet received matches same-day Berlin dispatch no. 694 (`targets/kopp1920no694`, catalogue 6636, 9 December 1920), which likewise reports fifty million marks transferred but not yet received. Identification of `[?Соломону]` (`salomou`, ending uncertain) with Soviet trade representative G. A. Solomon is an inference and stays marked with `?`.

## Key recovery, holdout, and controls

SALAMBO uses single ragged columnar transposition of Latin-transliterated Russian with `x` as a name/clause separator and `q` for the soft sign `ь`. Following the 5-digit indicator convention (`KKLLL`: key number + grid cell count) documented by Feng-Yi (Hamilton) Wang (`#3206`), indicators `68752` (`6634`) and `68226` (`6637`) share **Key 68**.

**Ciphertext-only recovery on `6634` (`key.json`):**
- Widths `14..30` were swept blindly on `6634` using simulated annealing over column orders scored with an out-of-sample Russian 4-gram language model while holding out the bottom six rows (`rows 26–31`, 128 cells). Only width `24` produced an isolated holdout spike.
- In an internal adversarial review, an independent simulated-annealing + 2-opt/block-shift solver ran strictly on `rows 0–25` of a separately sealed blind transcription (`blind_6634.tsv`), trained on the first 60% of the frozen Russian Wikipedia corpus (`targets/stomoniakov1921`), and recovered all **24/24 columns** identically to `key.json`:
  `readout_order_zero_based = [1, 18, 6, 4, 11, 15, 20, 12, 22, 0, 13, 14, 10, 5, 9, 21, 17, 23, 7, 2, 3, 8, 16, 19]`.
- Exhaustive comparison against 315 unique permutations across `upstream/main` (including 24 width-24 orders under all 4,608 dihedral/rotational/value-shift symmetries and 154 wider-key projections) found zero matches (maximum accidental positional overlap `7/24`).

**Controls (`control.py` and `controls.json`):**
- *Internal blind-review held-out 40% Russian Wikipedia 4-gram controls (on untouched sealed blind transcriptions):*
  - `6634` full vs 20 full SA refits on letter-shuffled `6634`: `-3.9833` vs `-4.7444 ± 0.0488` (max `-4.6502`), **`z = +15.58`** (`0/20`).
  - `6634` **held-out rows 26–31** vs 20 SA refits on shuffled `6634`: **`-4.3201`** vs `-5.3988 ± 0.2058` (max `-5.0828`), **`z = +5.24`** (`0/20`); vs 2,000 random orders: **`z = +5.71`** (`0/2,000`).
  - `6637` **zero-refit transfer** (same 24-column order unchanged, single 4-char dropout auto-located at offset 216): `-3.9218` vs 20 gap-optimized shuffles (`-4.8029 ± 0.1259`, **`z = +7.00`**, `0/20`), vs 200 gap-optimized random orders (`-4.7566 ± 0.1230`, **`z = +6.78`**, `0/200`), and vs 2,000 fixed-gap random orders (`-4.9555 ± 0.1393`, **`z = +7.42`**, `0/2,000`).
- *Final packaged ciphertexts on the held-out 40% Russian Wikipedia 4-gram model:*
  - `6634` full: `-3.5591` vs 2,000 random orders (`-4.8143 ± 0.0765`, **`z = +16.41`**, `0/2,000`), **`0/276` better single swaps**.
  - `6634` rows 26–31: `-3.1526` vs 2,000 random orders (`-4.8236 ± 0.2137`, **`z = +7.82`**, `0/2,000`).
  - `6637` zero-refit: `-3.6211` vs 2,000 random orders (`-4.8329 ± 0.1544`, **`z = +7.85`**, `0/2,000`).
- *Self-contained external 58-bigram control (`control.py`, stdlib only):* `6634` full `0.37483` vs `0.24737 ± 0.01431` (`z = +8.91`, `0/5,000`); `6637` equal-budget 200-trial 4-char gap scan `0.33803` vs `0.25167 ± 0.02114` (`z = +4.09`, `0/200`).

## Measured word counts and strict choices

Counts use `measure()` over `alignment.tsv` (matching `targets/rossia1920/replay.py`: transmitted `x` separators excluded, `стп` counted, every word with any repaired or missing letter counted as 1 hole, unread spans counted as `max(1, round(chars / mean_exact_word_len))`):
- **`6634` (`decoded, not read`): 42 of 131 cipher words exact (32.1%), 89 holes** (73 single-word repairs + 16 estimated hole words across 7 unread spans; mean exact word length `3.98`). Two stricter choices reduce the count below the internal review's provisional `44/127`: (1) Row 25 (`597..620`, `vorvretiliaq moi adenty er`, 23 cells — tentatively glossed in review as *возвратились мои агенты из* "my agents returned from", with exact `moi`) is kept unread (`[…]`) because multiple surrounding words require repair; (2) `G108` (`p. 91` L4.C4) shows a cupped 2-minim `u` after 3-arched `m` (`ilmuk`), so `162..169` reads `nanseuu` (`[?Нансену]`, hole) rather than selecting `n` for the name (initial `n` in `G008` `mxenu` is verified on the scan, confirming Nansen as recipient separate from the Hungarian envoy).
- **`6637` (`decoded, not read`): 7 of 36 cipher words exact (19.4%), 29 holes** (24 single-word repairs + 5 estimated hole words across `31..41` `ollsiaunye` and `163..175` `skuyeduevnye`; mean exact word length `5.29`). One stricter choice reduces the count from the internal review's `8/36`: `G024` (`p. 98` L3.C8) visibly contains six letters `pdupst` (matching the `ps` ligature in `papsu` directly beside it); choosing `p` over `s` requires knowing `stp`, so slot 4 is masked to `?` (`pdu?t`, `[стп]` counted as a hole).

Run `python3 targets/kopp1920no717/replay.py --check` and `python3 docs/_replay.py kopp1920no717 --check` to verify both transcriptions, grids, roundtrip re-encipherments, alignments, `profile.json` counts, and `SHA256SUMS.txt`.

## Transcription doubts

- veeex (6634, p. 90 L1.C1, group 1) - read: veeex; checked: image, decode, transcription; pos 5 shows Hand 1's two-arc cursive `x` matching `xoxga` immediately beside it (restoring `x` separator at cell 97).
- mxenu (6634, p. 90 L2.C3, group 8) - read: mxenu; checked: image, decode, transcription; four minims after `e` (arched `n` + cupped `u`), not five (`mxemu`), verifying initial `n` of `[?Нансену]`.
- prse / eapp (6634, p. 90 L3.C8 group 22; p. 91 L6.C4 group 127) - read: p?rse, ea?pp; checked: image, decode, transcription; both are 4-letter groups on the sheet, padded with `?` to reach declared length 752 (`[если]` and `[?Сегодня]` stay holes).
- ilmuk (6634, p. 91 L4.C4, group 108) - read: ilmuk; checked: image, decode, transcription; pos 4 after three-arched `m` is cupped `u` rather than arched `n` (blind review flagged `4:n/u`), kept as `u` so `[?Нансену]` (`nanseuu`) is not counted exact.
- moyxs / xavve / eaexg (6634, p. 91 L4.C5 group 109, L5.C3 group 116, L8.C3 group 147) - read: moyxs, xavve, eaexg; checked: image, decode, transcription; two-arc cursive `x` matching `xoqūe` and `txiga`, restoring `x` separators around `Венгрии` and `[?Россию]`.
- nnxev / nndiv (6634, p. 91 L4.C9 group 113, L6.C9 group 132) - read: nnxev, nndiv; checked: image, decode, transcription; four arched minims (`nn`) before `x` and `d` respectively (not five `um`), verifying `сделанного` and `деньги`; `G132` pos 5 kept conservatively as `v`.
- aisaso (6634, p. 91 L5.C5, group 118) - read: aisas (6 letters `aisaso` written on sheet); checked: image, decode, transcription; extraneous trailing `o` trimmed to maintain the 752-cell grid.
- iiven / vssep / ejavn / jgphv (6634, p. 90 L6.C2/C4, p. 91 L2.C8, L7.C8) - read: conservative `v`; checked: image, decode, transcription; Hand 1 `v`/`r` shapes are close, so these stay `v` (`[прибыла]`, `[напротив]`, `[?венгерским]`, `[народным]` remain holes).
- ktja (6637, p. 98 L2.C8, group 15) - read: kt?ja; checked: image, decode, transcription; 4-letter group on scan with no `e` loop between `t` and `j`, padded with `?` (`[?Сегодня]` and `[платежи]` stay holes).
- pdupst (6637, p. 98 L3.C8, group 24) - read: pdu?t (6 letters `pdupst` written on sheet); checked: image, decode, transcription; both `p` descender and `s` belly are visible (matching `papsu` beside it), so slot 4 is masked `?` rather than selecting `p` for `[стп]`.
- einas (6637, p. 98 L6.C4, group 44) - read: ei????nas; checked: image, decode, transcription; 4-character transmission dropout placed at wire offset 217 to match declared length 226.

## Remaining gaps

- 6634: 73 repaired single words and 7 unread stretches (including Row 25 `vorvretiliaq moi adenty er`, quoted adjective `vereatnogo`, and garbled name `texileki`) - blocker: illegible; verified on the sole surviving Toruń 57/3 copy (2 missing letters in 4-letter groups `prse` and `eapp`, plus cursive/Morse reception slips).
- 6637: 24 repaired single words and 2 unread stretches (`ollsiaunye`, `skuyeduevnye`), plus 4-character transmission dropout in group 44, 4-letter `ktja`, and 6-letter `pdupst` - blocker: illegible; verified on the sole surviving Toruń 5063 pencil sheet (`decoded, not read`).
- Second receptions or sending file copies for 6634 and 6637 - blocker: needs-physical-access; no second copy appears in digitized CAW `I.301.8.660/5`, and UK TNA `HW 12` and Moscow AVP RF/RGASPI copies are offline.

## Escalation

- [x] siblings — Checked `kopp1920ind95766` (no. 716, Key 95, immediately preceding 6634 on p. 90), same-day `kopp1920no694` (no. 694, Key 10, corroborating the 50M marks in 6637), and all 18 CAW 660/5 pp. 76–140 intercepts; paired 6634 and 6637 under Key 68.
- [x] clear-pages — Inspected all 65 pages of CAW `I.301.8.660/5` pp. 76–140 and clear headers/closings; no contemporary decipherment or key table survives on or beside either wire.
- [x] known-keys — Compared Key 68 against all 315 unique permutations across `upstream/main` (including all 24 width-24 orders under 4,608 symmetries and 154 wider-key projections); confirmed Key 68 is new.
- [x] print — Searched `DVP SSSR` Vols. II–III full OCR, Google Books volume feed (exact Russian and Polish phrase queries), Polish print index, DECODE, Cryptiana, `ww1ciphers.com`, Zenodo, and GitHub (`PRIOR_ART.md`); no printed text found.
- [x] key-rebuild — Swept widths 14–30 with locked 6-row holdout (`rows 26–31`), independently recovered 24/24 columns on a sealed blind transcription, checked all 276 swaps, and confirmed zero-refit transfer to 6637.
- [x] retry — Inspected every group differing across Pass 1, Pass 2, collated copy, and blind review at 4x–5x zoom on native unwatermarked scans; withheld `Нансену` (`ilmuk`), Row 25 (`6634`), and `[стп]` (`pdupst` in `6637`) under the strict bar.

## Sources and credit

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, `I.301.8.660`, part 5, PDF pp. 90–91 (Toruń 57/3, catalogue 6634) and p. 98 middle (Toruń 5063, catalogue 6637). Public archived CAW-WBH scans are linked; no scan images are included in this folder.

- **Jacob Houtrouw (TheLightningCount, `#3759`):** Read the preceding telegram no. 716 (`targets/kopp1920ind95766`) and noted no. 717 (`68752`) below it as its likely continuation.
- **Feng-Yi (Hamilton) Wang (`agp1p7`, `#3206`):** Documented the SALAMBO 5-digit indicator rule (`KKLLL`).
- **Daniel Bourdeau and Cyphersolver:** Catalogued Polish intercepts `6634` and `6637`.
- **Stomoniakov verification corpus (`tttzqw` with Gemini 4 Carbon):** Held-out Russian Wikipedia 4-gram verification model referenced in internal review controls.
- **Polish Division II radio operators (Toruń station):** Made the original December 1920 intercepts.

**AI disclosure:** Transcribed, solved (Key 68 recovered from ciphertext alone), read, and packaged with Google Gemini 4 Neon; internal adversarial review (independent blind transcription, free 6-row-holdout SA recovery, upstream permutation novelty audit, and text audit) by Google Gemini 4 Carbon. All model reviews were internal. No person has checked these readings yet. Craig Vander Galien directed the work and takes responsibility for the submission.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 10 December 1920](https://www.ww1ciphers.com/m/15624). 19% of the words of his text stand without brackets. Our own key on our own transcription gives 16% letter for letter. State kept.
