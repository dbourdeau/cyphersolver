# Sevastopol Naval Radiogram No. 173 (Catalogue `6961`), 7 February 1922

**Prior discovery & attribution:** **The cipher key and five-column shift rule for Catalogue `6961` were found by the Cyphersolver maintainers' own hunt of 23 December 2026 (`wbh_x3`, independently replayed and controlled in `wbh_x4`), derived from the Polish Cipher Bureau's interlinear gloss on [CAW-WBH I.301.8.654/6, p. 117](https://web.archive.org/web/20200703135532id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_654_6.pdf#page=117) (Sevastopol no. 503, 17 February 1922).** This folder claims **only** the independent blind double-pass transcription of [654/6 p. 98](https://web.archive.org/web/20200703135532id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_654_6.pdf#page=98), the strict word count, two visual scan corrections to `wbh_x3`, and reproducible target packaging.

- **Status:** read in part (`23` of `34` strict unedited cipher words read, `67.65%`, under the `wbh_x3` 33-value key; `10/34 = 29.41%` under the `26` Bureau-glossed values on `654/6` p. 117 alone; key `partial`)
- **Method:** `read after matching with key from external sources` (Polish Cipher Bureau interlinear gloss on `654/6` p. 117 + maintainers' hunt `wbh_x3`/`wbh_x4` of 23 December 2026)
- **Archive:** [CAW-WBH I.301.8.654, part 6, PDF p. 98](https://web.archive.org/web/20200703135532id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_654_6.pdf#page=98), folio `790` (Równe direction-finding station K2, `L.dz. 64/p`, `nr 186 w 73 le 7/2 1835 wtoricznaä`, original `nr 173`)
- **Correspondents:** `FIN` → `REG` (Sevastopol; signed `nr 173 Komissar ägenko` [Yagenko])

---

## 1. Key structure, the 26 Bureau-glossed values, the 7 hunt-supplied values, and the 7 unmapped codes

Following the blue-underlined opening indicator `96125`, the `67` five-digit body groups (`335` digits = `167` two-digit pairs plus `1` leftover trailing digit `6`) are read at digit phase `0`. Each pair at index `i` (`0..166`) is shifted backwards by **`shifts[i mod 5] = (0, -1, 1, 2, 4)`** steps inside its own parity sequence — odd codes `11, 13, 15, ..., 99` (`45` codes) or even codes `12, 14, 16, ..., 98` (`36` codes), skipping multiples of `10` — recovering the unshifted base code of `654/6` p. 117.

Every base code is explicitly tagged by origin in `key.tsv`:

1. **26 values directly attested in the Polish Cipher Bureau's ink interlinear gloss on `CAW-WBH I.301.8.654/6` p. 117** (verified visually on the native scan, rows 1–6: `сводка о стоящих судах в зап отделе к 24 часам 10 февраля 1922 года тчк сводка ос ... хлп`):
   - **21 letters:** `13=а, 14=л, 16=м, 17=в, 19=г, 21=д, 22=о, 23=е, 24=п, 26=р, 27=з, 28=с, 29=и, 31=к, 32=т, 34=у, 36=ф, 48=х, 54=ч, 58=щ, 72=я`
   - **5 digits:** `41=1, 43=2, 47=4, 49=0, 59=9`
   - On `6961` alone, these 26 Bureau-glossed values map `134/167` (`80.2%`) of pairs and yield `10/34` (`29.41%`) complete exact words (`зпт` ×2, `тчк` ×2, `в` ×2, `час`, `доставил`, `котла`, `и`).
2. **7 values supplied from context by the maintainers' hunt `wbh_x3` (23 December 2026)** (absent from the Bureau's gloss on rows 1–6 of p. 117):
   - Occurring in `6961` (**4 codes**, all 4 also independently attested in the unglossed second half of `654/6` p. 117): **`15=б`** (×4), **`18=н`** (×13), **`56=ш`** (×2), **`62=ы`** (×1).
   - Not occurring in `6961` (**3 codes**, supplied by `wbh_x3` from `654/6` p. 117): **`25=ж`**, **`64=ь`**, **`68=ю`**.
3. **7 base codes occurring in `6961` that NO archival sheet and neither hunt supplies (`8` occurrences, all kept bracketed):**
   - **`[42]`** (×1, `теку[42]`; wants `32=т` in `текут` — single-digit tens slip),
   - **`[45]`** (×1, `[45]9 мин`; unglossed odd digit in the `41..59` digit block),
   - **`[46]`** (×1, `фев[46]аля`; wants `26=р` — single-digit tens slip),
   - **`[52]`** (×1, `миноносе[52]`; sits immediately before `54=ч, 56=ш, 58=щ` in even alphabetical order, pointing to `ц`),
   - **`[53]`** (×2, `в 1[53] час` and `миноносе[52] 2[53]9`; unglossed odd digit),
   - **`[74]`** and **`[91]`** (×1 each, `т[74][91]` where `тчк` is expected).

---

## 2. Two visual corrections to the preliminary `wbh_x3` transcript

Blind double-pass transcription of the native RGB extraction of `CAW-WBH I.301.8.654/6` p. 98 (100% pass-1/pass-2 agreement across all 68 five-digit groups) produced two visual corrections to `wbh_x3`'s `sevastopol1922_pairs.txt`:

1. **`g27 = 14111` (`американскии`):** Although crossed by the clerk's diagonal cancellation stroke, the digits `14111` are clear on the scan, giving base code `13=а` (**`американскии`**, strict) instead of `wbh_x3`'s `ммериканский` (`16=м`).
2. **`g36 = 55767` (`2[53]9`):** On the scan, `d3` and `d5` of `g36` are unmistakably crossed **`7`**s (identical to `7` in `12237`, `34287`), not `55167`. This changes the hull number from `wbh_x3`'s `249` (USS *Hopkins* DD-249, which did not deploy to European/Turkish waters until October 1922) to **`2[53]9`**, using the same unglossed odd digit `[53]` as `в 1[53] час`. Outside naval history confirms **USS *Overton* (DD-239)** operated with the U.S. Black Sea Detachment from October 1920 through July 1922 (including relief/diplomatic visits to Crimean and Black Sea ports); because `[53]` is not attested in the Bureau gloss on p. 117, both `1[53]` and `2[53]9` remain bracketed as holes.

---

## 3. Strict word count and statistical controls

Counting all `34` cipher words uniformly (including spelled telegraphic punctuation `зпт`/`тчк` and numbers, keeping `одесу`, `конлодке`, bare `0`, closing `дф`, and all `7` unmapped-code tokens as holes): **`23/34` (`67.65%`)** strict exact words under the `wbh_x3` 33-value key (`19/29 = 65.52%` excluding spelled `зпт`/`тчк`; `25/34 = 73.53%` if period spellings `одесу` and `конлодке` are accepted; `10/34 = 29.41%` under the `26` Bureau-glossed values on p. 117 alone).

In `controls.tsv` and `ru_validate.py`:
- Full wire (`167` pairs): `LM4 = -1.2938` vs 200 pair-shuffled controls maximizing over all 5 start columns (`-1.9775 ± 0.0468`, `z = +14.61`, `0/200`) and vs 200 same-parity random keys (`-1.9795 ± 0.0763`, `z = +8.98`, `0/200`).
- Tail slice (`gr 46–68`, `57` pairs, fixed key): `LM4 = -1.3593` vs 200 shuffles (`-2.0573 ± 0.1182`, `z = +5.91`, `0/200`).
- Whole-text `ru_validate.py`: **`pass`** (`tokens = 154`, `types = 23`, `score = -3.181`, random keys `z = 9.0`, shuffled refit `z = 10.6`, max `-3.787`); `--control` scored `-4.010` (`underdetermined`).

---

## Transcription doubts

- `g01 (96125)` (`6961`, `654/6` p. 98 L01) - read: `96125`; checked: image, decode; blue-underlined opening indicator group is overwritten on the sheet (`96?2?5?`), stands outside the decoded body starting at `g02 = 21182`.
- `g27 (14111)` (`6961`, `654/6` p. 98 L05 c04) - read: `14111`; checked: image, decode, transcription; native scan shows clear `14111` beneath the diagonal slash, yielding `13=а` (`американскии`) and correcting `wbh_x3`'s `ммериканский`.
- `g36 (55767)` (`6961`, `654/6` p. 98 L06 c06) - read: `55767`; checked: image, decode, transcription; native scan shows clear crossed `7` at `d3` and `d5` (matching `12237`, `34287`), yielding base `[53]` (`2[53]9`) and correcting `wbh_x3`'s `55167` (`249`).

## Remaining gaps

- `6961, seven unmapped base codes ([42], [45], [46], [52], [53] x2, [74], [91])` - blocker: no-key-material; none of these seven codes is glossed on `CAW-WBH I.301.8.654/6` p. 117 or supplied by `wbh_x3`, leaving seven words/numbers bracketed.
- `6961, bare '0' before февраля, non-standard spellings ('одесу', 'конлодке'), and unidentified closing 'дф'` - blocker: illegible; single-witness Polish intercept sheet carries no further gloss or second copy in `CAW 654/6`.

## Escalation

- [x] siblings — Checked `CAW-WBH I.301.8.654/6` p. 117 (Sevastopol no. 503, the Bureau-glossed sibling from which `wbh_x3` extracted the base table) and searched 78,968 local CAW OCR and transcription files for shared five-figure groups (zero duplicate copies of `6961`).
- [x] clear-pages — Inspected `654/6` p. 98 (only a few incomplete pencil trial letters over the opening groups, no Bureau reading) and `654/6` p. 117 (verified all 26 ink gloss values directly on the scan).
- [x] known-keys — Applied the `654/6` p. 117 / `wbh_x3` key and 5-column parity-class shift vector `(0, -1, 1, 2, 4)`.
- [x] print — Searched `PRINT_INDEX.tsv`, Soviet Black Sea Fleet archival references, and Russian phrase queries (`"благополучно доставил американский миноносец"`, `"машина требует срочной переборки и ремонта"`); no published text of telegram no. 173 was found.
- [x] key-rebuild — Kept `wbh_x3`'s 7 context-supplied values explicitly marked in `key.tsv` and left the 7 unattested codes (`[42], [45], [46], [52], [53], [74], [91]`) unmapped rather than over-filling from single occurrences.
- [x] retry — Verified every group of `654/6` p. 98 in two blind passes (100% agreement) and re-checked `g27` and `g36` at full native resolution.

## Reproduction and disclosure

Run from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 targets/sevastopol1922no173/replay.py
PYTHONDONTWRITEBYTECODE=1 python3 docs/_replay.py sevastopol1922no173 --check
PYTHONDONTWRITEBYTECODE=1 python3 targets/sevastopol1922no173/ru_validate.py
PYTHONDONTWRITEBYTECODE=1 python3 targets/sevastopol1922no173/ru_validate.py --control
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_profile.py sevastopol1922no173
PYTHONDONTWRITEBYTECODE=1 python3 docs/_check_reading.py sevastopol1922no173
```

AI disclosure: The key and 5-column shift were discovered during the Cyphersolver maintainers' AI-assisted hunt of 23 December 2026 (`wbh_x3`, replayed in `wbh_x4`). Here AI models (Claude, Gemini) were used for the independent blind double-pass transcription, scan verification of `654/6` p. 117, strict word counting, statistical controls, and packaging. Credits: Daniel Bourdeau / Cyphersolver maintainers' hunt `wbh_x3` & `wbh_x4` (`bourdeau`, solution and catalogue entry `6961`); Polish Cipher Bureau (`polish-cipher-bureau-1920`, interlinear gloss on `654/6` p. 117); Craig Vander Galien (`vandergalien`, transcription, scan corrections, and packaging).
