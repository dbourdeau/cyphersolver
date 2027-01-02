# SOBOL / SOBOLX: 27 Soviet diplomatic and trade radiograms (Moscow, Stockholm, Berlin), December 1920 – March 1921

- **Status:** read in part (`469` of `669` strict single-sheet cipher words read, `70.10%`, across `14` counted telegrams including `6928` read in full at `22/22 = 100.0%`; `13` damaged, truncated, or short telegrams marked `decoded, not read`; `729` of `1,168` strict words across all `27` telegrams; key `recovered`)
- **Method:** `key recovered from ciphertext-only`
- **Archive:** Central Military Archive – Military Historical Bureau (`CAW-WBH`, Warsaw), Oddział II NDWP, `I.301.8.660`, parts 5, 6, 7, and 8 (22 catalogue entries: `6641`, `6642`, `6643`, `6674`, `6769`–`6777`, `6927`, `6928` no. 30, `6930`, `6936`, `6937`, `11227`, `11229`, `11230`, and the six SOBOL dispatches in `12097`)
- **Correspondents:** Georgy Chicherin, Lev Karakhan, Andrei Lezhava, Nikolai Krestinsky, Leonid Krasin, Pyotr Voikov, and the NKVT Import Directorate (Moscow) ↔ Yuri Lomonosov, Platon Kerzhentsev, and commercial agent Iona (Berlin and Stockholm)

---

## 1. Cipher mechanism

`SOBOL` (written `sobol`, `sobolx`, `subol`, `sssobol`, or corrupted `sololm` in clear radio preambles) is a two-layer Russian diplomatic and foreign-trade hand cipher:

1. **Inner 100-cell homophonic table (`key.tsv`):** Each symbol is encoded as a two-digit number `00`..`99` with no word-space sign:
   - `86` cells represent `29` Cyrillic letters (`е, и, с, т` × 7; `а, о` × 6; `н` × 4; `б, в, г, д, к, л, п, р` × 3; `м, у, ш, я` × 2; `ж, з, ф, х, ц, ч, щ, ы, ь, ю` × 1), compressing `й → и` and `ё/э → е` and omitting medial/final `ъ`.
   - `10` cells represent decimal digits `0`..`9` (`12=0, 93=1, 61=2, 06=3, 98=4, 32=5, 10=6, 62=7, 73=8, 09=9`).
   - `4` cells represent punctuation and symbols (`70='.'`, `90=','`, `04=':'`, `64='№'`).
2. **Outer alternating-group mod-100 decimal-borrow superencipherment (`key.json`):**
   - Each 5-digit group enciphers two table cells `c1, c2` (four payload digits) together with one arbitrary per-group decimal key digit `k ∈ {0..9}`.
   - Group 1 of an intact telegram begins in **type A**, and successive groups alternate `A, B, A, B, ...`:
     - **Type A (odd groups):** `g = k || p1 || p2` (digit 1 is `k`; digits 2–3 and 4–5 are two 2-digit pairs `p1, p2`).
     - **Type B (even groups):** `g = p1 || p2 || k` (digits 1–2 and 3–4 are `p1, p2`; digit 5 is `k`).
   - Encryption adds `k` modulo 100 to each 2-digit cell (`p1 = (c1 + k) mod 100`, `p2 = (c2 + k) mod 100`), carrying `+1` into the tens digit whenever `units(c) + k >= 10`. Decryption subtracts `k` modulo 100 with decimal borrow across the tens digit (`c1 = (p1 - k) mod 100`, `c2 = (p2 - k) mod 100`) and emits `key.tsv[c1]` followed by `key.tsv[c2]`. (Digitwise mod-10 subtraction without borrow fails immediately wherever `units(p) < k`, e.g. `6928` group 3 `76064` with `k=7`, `60 - 7 = 53 = р` in `крестинского` rather than `63 = с`.)
   - **Padding and parity:** When a plaintext has an odd number of symbols, the unused second 2-digit slot of the final group is padded with literal `00` (or enciphered cell `00` in `6774`). An in-place mutilated group copied onto an intercept sheet (`4??31`, `70?82`, or a 4-digit/6-digit garble) occupies its slot and preserves `A/B` alternation; a physically dropped or duplicated group shifts subsequent `A/B` parity by one step.

---

## 2. How the key was found and which telegrams were held out

1. **Batch 1 transcriptions and texts kept aside (the order of work rests on the author's record; `CAW I.301.8.660/7–8`):** Twenty-one catalogued items in parts 7–8 were transcribed in two visual passes before cryptanalysis. Three items proved not to be SOBOL (`6928` upper message no. 1051 is en clair on a Dippe seed offer; `6929` [163 groups] and the mis-filed tail of no. `4171` on `660/8` p. 13 [17 groups] belong to other cipher systems). Of the 19 SOBOL wires in parts 7–8, **three were sealed prior to statistical analysis** (`6769`, `6928` no. 30, and `6936`—the dispatch noted by David Oranchak in section 9 of his SWET study as belonging to a separate system), leaving **16 training wires**.
2. **Outer-layer break and 95-cell freeze:** Testing the 16 training ciphertexts ruled out a 5-digit codebook, SWET syllabary indicators, columnar dinome transposition, and digitwise mod-10 addition. Comparing pair distributions conditioned on candidate key digits at positions 1 and 5 isolated the `A/B` alternation and mod-100 decimal-borrow rule (`r = +0.61` to `+0.71` peak at shift `s = k` for every `k`). Simulated annealing and contextual verification on the 16 training wires locked **95 of 100 cells** (all 86 letter cells, all 4 symbol cells, and 5 digit cells `{12=0, 93=1, 61=2, 62=7, 09=9}`), leaving only `{06, 10, 32, 73, 98} = {3, 4, 5, 6, 8}` marked as `[Dxx]` placeholders before unsealing `6769`, `6928`, and `6936`.
3. **Blind batch 2 expansion (`CAW I.301.8.660/5–7`):** After the 95 cells were frozen, **eight earlier December 1920 – January 1921 wires** (`6674`, `6642`, `12097-5073`, `6643`, `11230`, `6641`, `11229`, `11227`) were transcribed in two blind passes and decoded zero-refit with the unchanged 95-cell table. An internal second-model blind audit independently transcribed `6642`, `6643`, `11230`, and `6928` (`282` groups, matching `1,409 / 1,410` pre-decode digits = `99.93%`) and wrote a standalone decoder from the prose rule alone before inspecting earlier readings. All ten post-decode stroke adjustments proposed during batch-2 triage were reverted so every `cipher.txt` reflects strictly pre-decode primary-sheet readings.

---

## 3. Fixing the five remaining digit cells (`{06, 10, 32, 73, 98} = {3, 4, 5, 6, 8}`)

Evaluating all `5! = 120` bijections of `{3, 4, 5, 6, 8}` onto `{06, 10, 32, 73, 98}` selects a unique assignment passing all five textual and chronological constraints (`06 = 3, 10 = 6, 32 = 5, 73 = 8, 98 = 4`):

- **H1 (`06 = 3`):** `11227` (received 2 January 1921) closes `[D06]1 де[кабря]`; among `{3, 4, 5, 6, 8}` only `3` yields a valid calendar date (`31` December), corroborated by `11229` (`ваша телег[р]амма 1[D06]` = `13` December, replying to `6642` and `12097-5073` of 13 December) and consecutive NKVT serials `822` (`6937`) and `82[D06] = 823` (`6936`, both 5 March 1921).
- **H2 (`10 = 6`):** `6643` (`фразу моеи 727[D10]`) quotes the closing sentence of `6642`, whose clear radio footer reads `dezember 13 numer 7276` (`10 = 6`), corroborated by `12097-5073` (`еще [D10]0 тон золота` = `60` tons under the October 1920 Swedish locomotive contract) and `6771` (`выкипани[я] до 1[D10]0 градусов` = `160` °C benzine).
- **H3 (`32 = 5`):** `12097-5073` (13 December 1920, group 392 `32440` → cell `32`) refers to `привезенных мнои в ревель и оставшихся там 1[D32] тон з[о]лота`, matching Lomonosov's same-day `6642` where the identical Reval balance is spelled out in Russian words as `оставленые там мнои пятн[а]дцать тон` (`15` tons).
- **H4 (`73 = 8`):** `11227` specifies the two-part German/Swedish locomotive payment terms as `20 процентов при по[дп]исании договора и [D73]0 процентов против отправо[ч]ных доку[м]ент[о]в` with no third installment (`20% + 80% = 100%`).
- **H5 (1921 NKVT chronological serial monotonicity, fixed in batch 1 before batch 2 was opened):** Across ten dated Moscow-to-Stockholm NKVT dispatches (`2[D73]` on 8 Jan `< min([D98][D06], [D98][D32], [D10]1)` on 11 Jan `< 309` spelled out in words on 10 Feb `< [D98][D73]9` on 12 Feb `< [D10][D32]1` on 24 Feb `< min([D73]22, [D73]2[D06])` on 5 Mar `< 99[D98]` on 18 Mar), monotonicity independently forces `73 = 8` on all `20/120` passing permutations and yields linear serial progression `28 < 43, 45, 61 < 309 < 489 < 651 < 822, 823 < 994` (`R^2 = 0.9843`). Bijection leaves `98 = 4` (corroborated by `6641` `ссуды в 48 милионов`).

**Methodological note and runner-up caveat:** Constraint `H5` was fixed in code before batch 2 was unsealed, whereas the specific word equations `H1`–`H4` were written after listing the decoded `[Dxx]` contexts of batch 2. The actual second-best permutation (`06=3, 10=6, 32=4, 73=8, 98=5`, passing `H1, H2, H4, H5`) swaps `32 ↔ 98` (`4 ↔ 5`) and is excluded specifically by `H3` (`15` tons in `12097-5073` matching spelled-out `пятн[а]дцать тон` in `6642`, reinforced in `6928` where `648` crates of `30,008` kg pure gold gives `46.31` kg = `59,812` gold rubles per crate—within `0.31%` wear of standard `60,000`-ruble Imperial crates—versus `658` crates = `58,903` rubles/crate). Because `H3` rests on a single cipher dinome (`12097-5073` group 392), a hypothetical sender slip writing `14` for `15` in `12097-5073` is the sole narrow residual caveat between `{32=5, 98=4}` and `{32=4, 98=5}`.

**Literal text of gold telegram `6928`:** On `660/8` p. 5 (lower message, no. 30 of 24 January 1921), every figure is crystal clear (`22/22 = 100.0%` strict words, `0` flips): `после точного изследования монеты в отпущенных мне 648 ящиках там оказалось 30008 килограм чистого золота и 3000,8 килограм лигатуры`. Because `[D06]000[D73]` and `[D06]000,[D73]` repeat the identical digit cells separated only by comma cell `90`, the `10:1` pure-gold-to-alloy ratio is algebraically invariant under all 120 digit permutations (a sender arithmetic slip taking `10%` of pure gold instead of `1/9 = 3,334.2` kg for `900`-fine coin). Both `ru.txt` and `en.txt` present the literal figures as sent without correcting the sender.

---

## 4. Phase-change freedom, negative controls, and presentation of `6769` and `6674`

- **Degrees of freedom (`controls.tsv`):** Fifteen of the 27 primary sheets decode with **`K = 0` phase flips** (`1` binary initial-phase choice: start A vs start B). Twelve sheets have `K ∈ {1..6}` flips caused by dropped groups or on-air Morse retransmissions (`1` initial bit plus `K` flip boundaries among `N - 1` positions, `2 * sum_{j=0..K} C(N-1, j)` paths). In `controls.tsv`, every pure 0-edit `cipher.txt` (and every independent `copy_b.txt`) is tested against 200 shuffled-group controls and 200 random-key controls under both unbounded `Vit8` (`flip_pen = 8.0`, where post-Viterbi bigram scoring actually grants null controls more flips than real wires) and symmetric **matched-freedom `FREE-K` oracle DP** (granting every shuffled text and random key the exact same `<= K` free flip budget as the real wire). All 14 counted telegrams score **`0/200`** across `Vit8` shuffled, `Vit8` random-key, `FREE-K` shuffled, and `FREE-K` random-key controls (`FREE-K` shuffle `z = +5.31` to `+16.26`), and whole-text `docs/_validate.py` (`ru_validate.py`) passes over all `6,846` de-additived letter tokens (`score = -3.079`, `z = 19.6` vs 200 random keys, `z = 65.8` vs 6 shuffled refits).
- **Presentation of `6769` and `6674`:**
  - **`6769`** (`18 March 1921`, no. `451/s`) is weak on its primary Lwów 452 sheet (`51` physical groups, `10/18 = 55.56%` strict words, `15/200` on 0-flip shuffles, `4/200` on `Vit8` shuffles, `2/200` on `FREE-1` shuffles) and is therefore presented as **`decoded, not read`** (`read: "not read"` in `profile.json`), excluded from `outcome.fraction_read`, while packaging the independent Pluton 2 Rydlewski intercept in `texts/6769/copy_b.txt` (`14/18 = 77.78%` single-sheet words, `0/200` on all controls, `FREE-2` shuffle `z = +4.52`) and citing its four rescued single-sheet words in brackets.
  - **`6674`** (`11 December 1920`, no. `7264`, `56` groups, `K = 0` flips) passes matched `K = 0` 0-flip controls (`0/200` shuffles, `z = +3.74`; `0/200` random keys, `z = +4.26`) and reaches `11/18 = 61.11%` unedited words, **but fails unbounded `Vit8` shuffled controls** (`16/200`, `z = +1.40` under the 95-cell frozen key; `12/200`, `z = +1.53` under the 100-cell key) because short 56-group shuffles can exploit extra Viterbi flips. It is therefore conservatively presented as **`decoded, not read`** (`read: "not read"` in `profile.json`) and excluded from the folder's counted word total.

---

## 5. Historical context and proper names

- **Soviet officials and agents:** **Yuri Vladimirovich Lomonosov** (`Ломоносов`, railway mission chief in Berlin and Stockholm; see Anthony Heywood, *Modernising Lenin's Russia: Economic Reconstruction, Foreign Trade and the Railways*, Cambridge UP, 1999); **Andrei Matveevich Lezhava** (`Лежава`, Deputy Commissar of Foreign Trade, NKVT); **Nikolai Nikolaevich Krestinsky** (`Крестинский`, Commissar of Finance); **Leonid Borisovich Krasin** (`Красин` / telegraphic `Крассин`, Commissar of Foreign Trade and envoy in London); **Lev Davidovich Trotsky** (`Троцкий`) and **Vladimir Ilyich Lenin** (`Ленин`) in `6641`, `11230`, `11227`; **Platon Mikhailovich Kerzhentsev** (`Керженцев`, Soviet representative in Stockholm from February 1921, *DVP SSSR* III–IV); **Fyodor Aronovich Rothstein** (`Ротштейн` in `6674`); **Pyotr Lazarevich Voikov** (`Войков`, NKVT directorate, `6771`); **Georgy Aleksandrovich Solomon** (`Соломон`, Tallinn/Reval trade mission; *Sredi krasnykh vozhdei*, 1930); **Mikhail Yakovlevich Lazerson / M. J. Larsons** (`Лазерсон`, financial deputy on Baltic/Stockholm gold shipments; *V sovetsком labirinte*, Paris, 1932); **Iona** (`Иона`, declined `для Ионы` / `передайте Иону`, NKVT technical purchasing agent in Stockholm, kept literally as sent).
- **Banks and foreign firms:** **Northern Bank of 21 October** (`Северным банком от 21 октября` in `11227` and `12097-5073`) is **AB Nordiska Handelsbanken** (financing vehicle with NOHAB / *Nydqvist & Holm* for the October 1920 `60`-ton gold / locomotive agreement, contrasted with **Olof Aschberg** [`Ашберг`] of *Nya Banken*, Heywood 1999 chs. 4–5). **Sleer** (`Слеер` / `Слеера` in `6936`) is **AB Julius Slöör** (*Slöörs*, Järntorget, Stockholm, and *AB Julius Slöörs Redskapsfabrik*, Tierp; Swedish `öö` transliterated `ее`), compared against **Rudolf Sack** (`Сакке` as sent, Leipzig plow manufacturer). Industrial brands `Денлоп` (Dunlop), `Гудьир` / `Гудир` (Goodyear), `Мишлен` (Michelin), `Континенталь` (Continental), `Бош` (Bosch), `Стубсу` (Stubs wire/sheet gauge), and `Наган` (Nagant) appear directly in the ciphertexts.

---

## Transcription doubts

- `d3` of `g063` (`12097-3667`, `660/7` p. 109 r1, `86008`) - read: `0`; checked: image, decode; 3x scan zoom shows flat-sided `0` matching `d4` rather than waisted `8` in `d1/d5`, giving period `.` + trailing `00`-pad (`alternatives.tsv` records `86808`).
- `d3` of `g004` (`12097-76`, `660/7` p. 118 r2, `2164`) - read: `6`; checked: image, decode; 3x scan zoom on the 4-digit group shows open-top `6` matching `33306` rather than closed `8` (`alternatives.tsv` records `2184`; masked as `??` inside `[?красина]`).
- `d3` of `g020` (`12097-76`, `660/7` p. 118 r4, `49471`) - read: `4`; checked: image, decode; 3x scan zoom shows angular open `4` matching `d1` with an ink fleck above the crossbar, decoding inside exact `рубли` (`alternatives.tsv` records `49671`).
- `d2` of `g002` (`6927`, `660/8` p. 4 r1, `13372`) - read: `3`; checked: image, decode; 3x scan zoom shows `d2` and `d3` are identical cursive `3`s in Boniewicz's hand, decoding inside exact `ваши` (`alternatives.tsv` records `13572`).
- `d1` of `g103` (`6936`, `660/8` p. 27 r15, `65418`) - read: `6`; checked: image, decode; 2x zoom on Zysnarski's manuscript shows closed bottom loop of `6`, while independent Lenart copy B (`660/8` p. 18) and Hughes tape read `55418` (`[?вдвое (копия Б: 55418)]`).
- `d1` of `g040` (`6643`, `660/5` p. 115 r1 c1, `92220`) - read: `9`; checked: image, decode; 4x native RGB zoom confirms closed upper oval and leftward descender hook of `9` lacking the rightward baseline foot of adjacent `222`, giving `платежи` (`alternatives.tsv` records `22220`).
- `d3` of `g022` (`11227`, `660/7` p. 97 r4 c4, `70?82`) - read: `?`; checked: image, decode; 3x zoom shows Polish operator Elert's own superscript `?` over `d3`, kept masked as `?` inside `[?красину]`.
- `d1` of `g021` (`12097-5073`, `660/5` p. 103 r3 c5, `60011`) - read: `6`; checked: image, decode; 3x zoom shows tall curved upper stem of `6` rising above adjacent `00`, settled pre-decode (`alternatives.tsv` records `00011`).
- `d4` of `g008` (`6674`, `660/5` p. 116 r1 c8, `15281`) - read: `8`; checked: image, decode; pre-decode `15281` (`сведенаям`) is kept unedited in `cipher.txt` because a red crayon slash crosses `d4`, though `4x` RGB zoom shows `15231` (`сведениям`) is plausible under the crayon (`[?сведениям]`, uncounted).
- `d1` of `g154` (`11227`, `660/7` p. 99 r1 c2, `20453`) - read: `2`; checked: image, decode; pre-decode `20453` (`кск`) is kept unedited in `cipher.txt` so no post-key edit enters the word count, while `alternatives.tsv` notes two-bay cursive `3` (`30453` → `[?как]`, uncounted).
- `d4` of `g432` (`12097-5073`, `660/5` p. 107 r7 c4, `16820`) - read: `2`; checked: image, decode; Pass 1 (`16820`) vs Pass 2 (`16890`) split on open loop `d4` inside `[?только]`, kept at pre-decode `16820` (`alternatives.tsv` records `16890`, uncounted).

## Remaining gaps

- `6641, 6642, 6643, 6772, 6774, and 6777, isolated single-digit radio reception slips with no clean copy` - blocker: illegible; telegram `6928` reads in full with zero holes, whereas isolated single-digit radio reception slips on unique intercept sheets in `6641`, `6642`, `6643`, `6772`, `6774`, and `6777` leave single-letter garbles with no upstream clean copy in CAW.
- `11229, 6770, and 12097-281, missing archival continuation sheets and atmospheric truncations` - blocker: needs-physical-access; sheet 3 of `11229` (`66` of `201` groups) is missing from `CAW I.301.8.660/5`, `6770` breaks off at `91` of `148` groups, and `12097-281` stops at `125` of `186` groups due to atmospheric interference.
- `12097-5073, 12097-3667, 12097-3669, and 12097-3670, omitted openings on headless intercept sheets plus radio digit slips` - blocker: needs-physical-access; all four dispatches begin mid-sentence on the surviving Polish intercept forms and carry single-witness Morse digit slips keeping three of the four under 60%.
- `11227, 6927, 6771, 6936, and 6937, radio interference gaps (prg / przeszkoda) and single-sheet Morse garbles` - blocker: illegible; physical interference lacunae, 4- or 6-digit mutilated groups, and per-sheet Morse reception errors leave partial holes (neither single sheet of `6937` reaches 60% on its own: `42/78` and `41/78`).
- `6773, 6775, 6776, 6930, and 11230, mutilated figures and heavy single-sheet radio reception corruption` - blocker: illegible; missing tape figures (`1515?`, `42?79`, `561?8`, `25???`) and dense transmission errors keep strict primary-sheet word shares between `45.8%` and `58.8%` (`decoded, not read`).
- `6674, 12097-76, and 6769, short ciphertexts with mutilated 4-digit groups or weak primary-copy controls` - blocker: too-short; `12097-76` (`21` groups), `6674` (`56` groups, scoring `12/200` on `Vit8` shuffled controls), and primary Lwów 452 sheet of `6769` (`51` groups, `10/18` strict words) are too short and noisy on their primary sheets to pass the counted bar.

## Escalation

- [x] siblings — Checked all parts of `CAW-WBH I.301.8.660` (parts 1–8) and `I.301.8.653` for duplicate intercepts, Hughes tapes, and continuation leaves; collated all eight duplicate/repeat witnesses in `texts/*/copy_b.txt` and `collation.tsv`, and verified that adjacent `6928` no. 1051 (en clair), `6929`, and `4171` p. 13 do not belong to SOBOL.
- [x] clear-pages — Inspected surrounding folios in `CAW-WBH I.301.8.660` parts 5–8 (including the blank Polish cover sheet *OPRACOWANIE Szyfru Sobol Berlin* on `660/5` p. 111); no Polish Biuro Szyfrów worksheet, key table, or deciphered plaintext exists in the files.
- [x] known-keys — Tested 449 historical two-digit tables across Cyphersolver `targets/` and `CAW I.301.8.631` (direct, transposed, and all 100 cyclic shifts); none matches `key.tsv` above chance (`<= 12/100`).
- [x] print — Searched `PRINT_INDEX.tsv`, *Dokumenty vneshnei politiki SSSR* vols. II–VI, *Sovetsko-germanskie otnosheniia* vol. II, `docs.historyrussia.org`, Heywood's studies on Lomonosov and Soviet gold, Lazerson's and Solomon's memoirs, Nowik, Pepłoński, and Russian phrase queries; none of the 27 radiograms was found in print.
- [x] key-rebuild — Recovered all 100 cells of `key.tsv` (`key: recovered`); every remaining gap comes from missing archival sheets, radio interference, or reception digit errors rather than unknown key cells.
- [x] retry — Audited every group and phase boundary across all 27 sheets against native scan images at 2x–4x RGB zoom, reverted all post-key figure edits, and recorded doubtful strokes in `alternatives.tsv` without counting repairs as strict words.

## Reproduction and disclosure

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 targets/sobol1921/replay.py
PYTHONDONTWRITEBYTECODE=1 python3 docs/_replay.py sobol1921 --check
PYTHONDONTWRITEBYTECODE=1 python3 targets/sobol1921/ru_validate.py
PYTHONDONTWRITEBYTECODE=1 python3 targets/sobol1921/ru_validate.py --control
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_profile.py sobol1921
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_reading.py sobol1921
```

AI disclosure: AI models (Claude, Gemini) were used for two-pass blind scan transcription, ciphertext-only cryptanalysis, statistical validation, historical source verification, and an internal second-model blind audit against native archival scans. No human has checked the readings.
Credits: Craig Vander Galien (`vandergalien`, solution); David Oranchak (`oranchak`, published note identifying `6936` as a separate non-SWET system); Daniel Bourdeau (`bourdeau`, archival cataloguing).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Moscow to Lomonosov, Berlin, 22 December 1920](https://www.ww1ciphers.com/m/2734). 61% of the words of his text stand without brackets. Our own key on our own transcription gives 58% letter for letter. State kept: no higher state by our count.
- [Karakhan to Lomonosov, Stockholm, 18 March 1921](https://www.ww1ciphers.com/m/2782). 55% of the words of his text stand without brackets. Our own key on our own transcription gives 27% letter for letter. State kept.
- [Station PTG to Station OJA, 12 February 1921](https://www.ww1ciphers.com/m/2785). 60% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
- [Station PTG to Lomonosov, Stockholm, 12 February 1921](https://www.ww1ciphers.com/m/2786). 41% of the words of his text stand without brackets. Our own key on our own transcription gives 41% letter for letter. State kept: no more sure words than ours.
- [Chicherin, Station PTG, to Station SAJ, 12 February 1921](https://www.ww1ciphers.com/m/2787). 73% of the words of his text stand without brackets. Our own key on our own transcription gives 67% letter for letter. State kept: no higher state by our count.
- [Station PTG to Kerzhentsev, Stockholm, 24 February 1921](https://www.ww1ciphers.com/m/2788). 84% of the words of his text stand without brackets. Our own key on our own transcription gives 64% letter for letter. State kept: no higher state by our count.
- [Stockholm to Chicherin, Moscow, 28 January 1921](https://www.ww1ciphers.com/m/2789). 43% of the words of his text stand without brackets. Our own key on our own transcription gives 43% letter for letter. State kept: no more sure words than ours.
- [Station PTG to Lomonosov, Stockholm, 11 January 1921](https://www.ww1ciphers.com/m/2790). 48% of the words of his text stand without brackets. Our own key on our own transcription gives 41% letter for letter. State kept: no more sure words than ours.
- [Chicherin to Lomonosov, Stockholm, 11 January 1921](https://www.ww1ciphers.com/m/2791). 57% of the words of his text stand without brackets. Our own key on our own transcription gives 51% letter for letter. State kept: no higher state by our count.
- [Chicherin to Lomonosov, Stockholm, 11 January 1921](https://www.ww1ciphers.com/m/2792). 43% of the words of his text stand without brackets. Our own key on our own transcription gives 43% letter for letter. State kept: no more sure words than ours.
- [Station PTG to Lomonosov, Stockholm, 11 January 1921](https://www.ww1ciphers.com/m/2793). 42% of the words of his text stand without brackets. Our own key on our own transcription gives 42% letter for letter. State kept: no more sure words than ours.
- [Station PTG to Lomonosov, Stockholm, 8 January 1921](https://www.ww1ciphers.com/m/2794). 46% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
- [Chicherin to Lomonosov, Stockholm, 10 February 1921](https://www.ww1ciphers.com/m/2795). 72% of the words of his text stand without brackets. Our own key on our own transcription gives 69% letter for letter. State kept: no higher state by our count.
- [Georgy Chicherin, Moscow, to Yuri Lomonosov, Stockholm, 23 January 1921](https://www.ww1ciphers.com/m/15400). 35% of the words of his text stand without brackets. Our own key on our own transcription gives 32% letter for letter. State kept.
- [Lomonosov to Georgy Chicherin, 16 December 1920](https://www.ww1ciphers.com/m/15464). 75% of the words of his text stand without brackets. Our own key on our own transcription gives 56% letter for letter. State kept: no more sure words than ours.
- [Georgy Chicherin, Moscow, to Yuri Lomonosov, Stockholm, 5 March 1921](https://www.ww1ciphers.com/m/15508). 42% of the words of his text stand without brackets. Our own key on our own transcription gives 28% letter for letter. State kept.
- [Georgy Chicherin, Moscow, to Yuri Lomonosov, Stockholm, 19 February 1921](https://www.ww1ciphers.com/m/15509). 46% of the words of his text stand without brackets. Our own key on our own transcription gives 44% letter for letter. State kept: no more sure words than ours.
- [CAW-WBH, I.301.8.660/7, p. 97, to Georgy Chicherin, Moscow, 2 January 1921](https://www.ww1ciphers.com/m/15645). 43% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
- [Georgy Chicherin, Moscow, CAW-WBH, I.301.8.660/8, p. 29, 5 March 1921](https://www.ww1ciphers.com/m/15647). 47% of the words of his text stand without brackets. Our own key on our own transcription gives 34% letter for letter. State kept.
- [Yuri Lomonosov to Moscow, 13 December 1920](https://www.ww1ciphers.com/m/16424). 76% of the words of his text stand without brackets. Our own key on our own transcription gives 45% letter for letter. State kept: no more sure words than ours.
