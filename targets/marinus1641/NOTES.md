# Carl Marinus (Zurich) to Axel Oxenstierna, 3/13 June 1641: bare Latin homophonic cipher (Riksarkivet R0003228, SE/RA/2105/I/A/7/10)

Status: read in part (24 of 26 bare cipher words read, 92.3%; 151 of 153 cipher tokens decoded, 98.7%; 2 single-occurrence 3-digit nomenclator codes `150` and `132` left open with `blocker: no-key-material`; `docs/_validate.py` `verdict: pass`, `la-letters`, `z = 9.7` vs random keys, `z = 6.2` vs shuffled refit).

Contributed by Viktor Kvant (GitHub `Precatio`, with AI agents). Not in the catalogue or leads; no DECODE record for this 1641 letter.

## Document

Stockholm, Riksarkivet, *Diplomatica Gallica*, Legaten Hugo Grotius, Beskickningshandlingar 1639–1641, `SE/RA/2105/I/A/7/10` (digitized volume `R0003228`, Public Domain Mark 1.0, Riksarkivet IIIF `https://lbiiif.riksarkivet.se/arkis!R0003228_00455/full/max/0/default.jpg` and `https://lbiiif.riksarkivet.se/arkis!R0003228_00456/full/max/0/default.jpg`), images `00455R`, `00456L`, and `00456R`.

- **Author and date:** Contemporary Latin `Duplicat` with autograph postscript from **Carl Marinus** (Swedish resident in Zurich), dated *"Ex loco solito 3/13 Junij Ao 1641"* and addressed *"Illustrissime Domine"* / *"Excell.ae V.ae Ill.mae"* (Chancellor Axel Oxenstierna), forwarded in duplicate to Ambassador Hugo Grotius in Paris.
- **Unpublished witness:** *Briefwisseling van Hugo Grotius*, Vol. XII (1641), letter no. 5227 (French letter from C. Marin to Grotius, 13 June 1641, ARA The Hague), footnote 1 explicitly notes that this Latin duplicate in RA Stockholm (*Gallica* 10) is a separate unpublished letter addressed to Axel Oxenstierna.
- **Bare ciphertext:** Verified on 5594×4099 full-resolution IIIF scans by two independent blind AI transcription readers (`transcription_blind_A.txt`, `transcription_blind_B.txt`): **zero** contemporary interlinear or marginal decipherment glosses exist anywhere on `00455R` or `00456R` (all faint marks are mirrored verso bleed-through or show-through from the underlying leaf).

## System (`key.tsv`) and Ciphertext-Only Recovery

The cipher consists of **151 two-digit letter tokens** in the exact range **`20–88`** (54 distinct codes attested in this letter) plus **2 three-digit nomenclator codes** (`150` and `132`).

Modular analysis of the two-digit token stream immediately exposed a sharp Index of Coincidence spike at **`mod 23`** (`IC = 0.0732`, 20 distinct residues out of 23), revealing three parallel 23-letter homophone sets:
- Set 1: `20–42`
- Set 2: `43–65` (`+23`)
- Set 3: `66–88` (`+46`)

Unconstrained ciphertext-only simulated annealing (`lang/lm.py`, `la-letters`) on the `mod 23` residues recovered a **closed-form 6 × 4 column-major transposition of the 23-letter Latin alphabet** (`a–f`, `g–n`, `o–t`, `u–y` written down 4 columns and read across 6 rows):

| Row | Col 1 (`a–f`) | Col 2 (`g–n`) | Col 3 (`o–t`) | Col 4 (`u–y`) |
|---|---|---|---|---|
| 1 | `a`: 20, 43, 66 | `g`: 21, 44, 67 | `o`: 22, 45, 68 | `u`: 23, 46, 69 |
| 2 | `b`: 24, 47, 70 | `h`: 25, 48, 71 | `p`: 26, 49, 72 | `v`: 27, 50, 73 |
| 3 | `c`: 28, 51, 74 | `i`: 29, 52, 75 | `q`: 30, 53, 76 | `w`: 31, 54, 77 *(unattested)* |
| 4 | `d`: 32, 55, 78 | `l`: 33, 56, 79 | `r`: 34, 57, 80 | `x`: 35, 58, 81 *(unattested)* |
| 5 | `e`: 36, 59, 82 | `m`: 37, 60, 83 | `s`: 38, 61, 84 | `y`: 39, 62, 85 *(unattested)* |
| 6 | `f`: 40, 63, 86 | `n`: 41, 64, 87 | `t`: 42, 65, 88 | — |

All 20 attested letters (54 attested codes) fit this exact 6×4×3 grid with zero exceptions (`0.0` polyphony, 151/151 two-digit tokens decoding to grammatical Latin words: *metuunt ne, qui pro magnis principibus haberi, imperio, respuant conversique ad vicini, opem, gentis mores, Dei, relligionis contemtus, perversa regendi rem, ratione parum, Hofchirchii*).

**Independent corroboration on DECODE 7688 (1644):** After breaking `marinus1641` ciphertext-only, the recovered `6×4×3` matrix was tested against Carl Marinus's later letter to Axel Oxenstierna of 6 May 1644 (Riksarkivet, *Oxenstiernska samlingen* `E 657`, DECODE record `7688`, where the key is listed as `"Unknown"`). The exact same `20–88` `mod 23` key directly decodes both the interlinearly glossed words on page 1 (`34 82 38` = *res*, `49 82 57 78 29 88 29 38` = *perditis*) and the unglossed cipher passages on page 2 (`26 66 21 69 38` = *pagus*, `66 51 28 69 38 43 88` = *accusat*, `40 66 69 59 41 88 29 46 37` = *faventium*, `20 28 69 43 41 65` = *acuant*), confirming that Marinus used this exact cipher table from at least 1641 to 1644. Code `132` also recurs unglossed twice in DECODE 7688 page 2 (*quorundam ex senatu 132 faventium commeatum in Uberlingam transportare debuisset*; *in favorem tam 199 quam 132*), pointing contextually to France (*Galli* / *Galliae*, paired with Sweden `199`), while `150` in 1641 contextually refers to the Bernese authorities (*Bernates* / *Bernenses*). Because neither 3-digit value is directly attested by a gloss or original key sheet, both are left open in `key.tsv` and `word_ledger.tsv`.

## Validation & Reproducibility

- **`docs/_validate.py marinus1641`** (`validation.tsv`, `la-letters` order 4 nospace, 151 read tokens, 2 unread, 54 types, 2.8 tokens/type):
  - Reading (key K): **`-2.202`** (`polyphony 0.0`)
  - Random keys (`n = 200`): `-6.177 ± 0.411`, max `-5.237`, **`z = 9.7`**, `p = 0.005`
  - Shuffled refit (`n = 6`): `-2.674 ± 0.076`, max `-2.604`, **`z = 6.2`**, `p = 0.1429`
  - Annealer power: `-2.615`
  - **Verdict: `pass`**.
- **`python3 targets/marinus1641/verify_replay.py --perm`**: verifies all 69 cells of the `6×4×3` matrix, deterministic replay of all 153 tokens (`100.0%`), exact reconciliation of `word_ledger.tsv` (`24/26 = 92.3%`), exact blind-reader collation (`152/153 = 99.3%` exact agreement between independent AI Blind Readers A and B), and seeded `la-letters` permutations (`n = 500`, `seed = 1641`).
- **Blindness and provenance:** Both blind transcriptions (`transcription_blind_A.txt`, `transcription_blind_B.txt`) were performed by fresh AI subagents viewing only the full-resolution cropped scans, with zero knowledge of the key or plaintext. No human palaeographer has inspected the scans yet.

## Prior art

- Checked `origin/main` (`targets/`, `catalogue.json`, `research/leads.json`) and all 1,699 `key*.tsv` files on `origin/main`: zero matches (`marinus1641` is absent, and no existing key matches `20–88` mod 23 at ≥ 45%).
- Checked *Briefwisseling van Hugo Grotius*, Vol. XII, no. 5227 (13 June 1641, Huygens ING `grotius.huygens.knaw.nl/letters/5227/`): footnote 1 explicitly identifies this Latin duplicate in RA Stockholm (*Gallica* 10) as an unpublished parallel letter to Axel Oxenstierna.
- Checked DECODE: record `7688` covers a later 1644 letter (*Oxenstiernska samlingen* `E 657`, 6 May 1644, key marked `"Unknown"`), not this 1641 duplicate in *Diplomatica Gallica*. Riksarkivet's Oxenstierna web edition (`sok.riksarkivet.se/oxenstierna`, `ao_4173`) is behind captcha and was not accessed.

## Transcription doubts

Readers were AI sessions (two independent blind Gemini subagents directed by Viktor Kvant on 5594×4099 IIIF scans); no human palaeographer has checked the scans yet.

- 29 (00455R, Block 1, Line 6, 10th group, between 50 and 28 in `vicini`) - read: 29; checked: image, decode, transcription; both blind readers read `29[?39]` because the tall ascender loop of `h` from `cathartico` below intersects the left side of the `2`; baseline foot favors `29` (`i` in `vicini`, whereas `39` = `y` is impossible).
- 61 (00455R, Block 2, Line 1, 6th group, between 52 and 60 in `gentis`) - read: 61; checked: image, decode, transcription; Reader B read `61` unambiguously while Reader A read `62[?61]` on the cramped second digit; `61` decodes to `s` in `gentis` (`62` = `y`).
- 80 (00455R, Block 2, Line 2, 4th group, immediately after `ac` in `relligionis`) - read: 80; checked: image, decode, transcription; Reader B read `80` unambiguously while Reader A flagged `80[?88]` due to a tight top-left closure on the `0`; `80` decodes to `r` in `relligionis` (`88` = `t`).

## Remaining gaps

- `<150>` (00455R, Block 1, Line 1: `Sed Prudentiores metuunt ne <150> qvi pro magnis principibus haberi ... volunt`) - blocker: no-key-material; single-occurrence 3-digit nomenclator code, contextually the Bernese authorities (*Bernates* / *Bernenses*), unrecoverable without Marinus's nomenclator key sheet or a glossed witness.
- `<132>` (00455R, Block 1, Line 6: `conversiqve ad vicini <132> opem`) - blocker: no-key-material; single-occurrence 3-digit nomenclator code in this letter (also recurs unglossed twice in DECODE 7688 / E 657, 6 May 1644, contextually *Galli* / *Galliae*), unrecoverable without the nomenclator key sheet or a glossed copy.

## Escalation

- [x] siblings: checked the full 512-image volume `R0003228` (`SE/RA/2105/I/A/7/10`) via local OCR sweep and inspected surrounding leaves; no other bare Marinus cipher letter or clear copy of this dispatch exists in `R0003228`. Tested the recovered key against DECODE 7688 (6 May 1644, *Oxenstiernska samlingen* `E 657`), confirming exact key identity across 1641–1644.
- [x] clear-pages: all three pages (`00455R`, `00456L`, `00456R`) of the Latin duplicate read in full as historical and grammatical context, and cross-checked against Marinus's parallel clear French letter to Grotius of the same date (*Briefwisseling* XII, no. 5227).
- [x] known-keys: checked against all 1,699 `key*.tsv` files on `origin/main` (zero matches >= 45%) and against DECODE (`7688` lists the key as `"Unknown"`).
- [x] print: checked *Briefwisseling van Hugo Grotius* Vol. XII no. 5227 (Huygens ING); footnote 1 confirms this Latin duplicate in RA Stockholm is unpublished. Riksarkivet's Oxenstierna web edition (`sok.riksarkivet.se/oxenstierna`) is behind captcha and was not accessed.
- [x] key-rebuild: all 69 active letter cells (`20–88`) fixed by the exact `6×4×3` mod-23 formula (54 directly attested, 15 matrix-interpolated); 151/151 two-digit tokens decoded (`0.0` polyphony); 2 three-digit nomenclator codes (`150`, `132`) honestly left open.
- [x] retry: re-cropped the upward-sloping Block 2 (`00455R`) at full 5594×4099 resolution so both blind readers could read every line-end token unclipped, achieving 152/153 (99.3%) exact blind agreement.
