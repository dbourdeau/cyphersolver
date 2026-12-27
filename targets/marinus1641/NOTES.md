# Carl Marinus (Zurich) to Axel Oxenstierna, 1641 and 1644: Latin homophonic cipher (`R0003228` & `E 657` / DECODE `7688`)

Status: read in part (letter of 20 April 1637, added 22 Dec 2026, Document 3 below: 8 of 10 cipher words by the strict count, 9 of 10 with one probable word, `132` open; the figures that follow are for the letters of 1641 and 1644: 35 of 42 cipher words read across both letters, 83.3%; 231 of 238 cipher tokens decoded, 97.1% — Document 1, 1641 bare duplicate: 24/26 = 92.3%, 151/153 tokens = 98.7%; Document 2, 1644 `E 657` / DECODE `7688`: 11/16 = 68.8% [2 contemporarily glossed on p. 1 + 9 bare words read with `key.tsv` on p. 2], 80/85 tokens = 94.1%; 5 open 3-digit nomenclator codes `113, 132, 146, 150, 199` left open with `blocker: no-key-material`; `docs/_validate.py` `verdict: pass`, `la-letters`, 220 bare active tokens, `z = 10.8` vs random keys, `z = 9.6` vs shuffled refit).

Contributed by Viktor Kvant (GitHub `Precatio`, with AI agents). Neither letter is in `catalogue.json` or `research/leads.json` (DECODE `7688` is an external DECODE record; it has no key record linked, gives the cipher type as "Unknown", and its status as "Decrypted" on the strength of the online edition, see Prior art).

## Documents (one key, one entry)

1. **Document 1 (`R0003228_00455R-00456R_1641_06_13`), 3/13 June 1641 — completely bare:**
   - **Archive:** Stockholm, Riksarkivet, *Diplomatica Gallica*, Legaten Hugo Grotius, Beskickningshandlingar 1639–1641, `SE/RA/2105/I/A/7/10` (digitized volume `R0003228`, Public Domain Mark 1.0, Riksarkivet IIIF `https://lbiiif.riksarkivet.se/arkis!R0003228_00455/full/max/0/default.jpg` and `https://lbiiif.riksarkivet.se/arkis!R0003228_00456/full/max/0/default.jpg`), images `00455R`, `00456L`, and `00456R`.
   - **Author and date:** Contemporary Latin `Duplicat` with autograph postscript from **Carl Marinus** (Swedish resident in Zurich), dated *"Ex loco solito 3/13 Junij Ao 1641"* and addressed to Chancellor Axel Oxenstierna, forwarded in duplicate to Ambassador Hugo Grotius in Paris.
   - **Unpublished & bare:** *Briefwisseling van Hugo Grotius*, Vol. XII (1641), letter no. 5227 (French letter from C. Marin to Grotius, 13 June 1641, ARA The Hague), footnote 1 explicitly notes that this Latin duplicate in RA Stockholm (*Gallica* 10) is a separate unpublished letter addressed to Axel Oxenstierna. Verified on 5594×4099 IIIF scans by two independent blind AI readers (`transcription_blind_A.txt`, `transcription_blind_B.txt`): **zero** contemporary interlinear or marginal decipherment glosses exist anywhere on `00455R` or `00456R`.

2. **Document 2 (`E657_DECODE7688_1644_05_06`), 6 May 1644 — partially glossed on p. 1, bare on p. 2:**
   - **Archive:** Stockholm, Riksarkivet, *Oxenstiernska samlingen* `E 657` (DECODE record `7688`, `Oxenstiernska samlingen_E657-4173`, images 1–4; cipher occurs on pages 1–2 only; page 3 is clear Latin with autograph P.S.; page 4 is a clear French news extract from Venice dated 30 April 1644). DECODE gives status "Decrypted", cipher type "Unknown", no key record (checked on the record and its API view, 21 Dec 2026).
   - **Glossed vs. unglossed breakdown (`word_ledger_1644.tsv`):**
     - **Page 1 (12 tokens, 3 cipher words):** Two words carry contemporary interlinear decipherment glosses (`res` above `34 82 38`; `per-` / `ditis` above `49 82 57 78 29 88 29 38`, directly attesting `78 = d`), while the 3-digit nomenclator code `113` between them is unglossed.
     - **Page 2 (73 tokens, 13 cipher words):** Completely bare — **zero** contemporary plaintext glosses exist on page 2 (the interlinear line between lines 7 and 8, `46·38 atq[ue] si 29·46·38·61·23`, is an authorial cipher insertion in Marinus's own hand joined by a curved leader-arc right after `66·51·28·69·38·43·88` to form *accusatus atque si iussu*). All **69 active two-digit tokens** (9 words: *invidiam, sustinent, pagus, accusatus, iussu, faventium, Tigur[i]nos, acuant, trip[u]diatum*) decode cleanly with `key.tsv` recovered ciphertext-only from 1641 (`0.0` polyphony), while 4 unglossed 3-digit nomenclator occurrences (`146, 132, 199, 132`) remain open.
     - Two minor encipherment omissions occur on page 2 (*tigurnos* for *Tigurinos*, *tripdiatum* for *tripudiatum*); both are preserved verbatim in `decryption_1644.txt` and `word_ledger_1644.tsv` and normalized in brackets in `reading_1644.md`.

3. **Document 3 (`R0003222_00289-00290_1637_04_20`), 20 April 1637, bare; added 22 December 2026 by Brice Dudout with Claude agents:** Riksarkivet, *Diplomatica Gallica*, Legaten Hugo Grotius, `SE/RA/2105/I/A/7/9` (1636–1638), digitized volume `R0003222`, images 289 (right page) and 290, Latin, "Dabantur Tiguri 20 Aprilis 1637". Attribution to Marinus is inferred (Zurich, key); so is Oxenstierna as addressee.
   - Read with `key.tsv`, unchanged (the key is Viktor Kvant's work). 64 of 65 groups have a value. Strict count: 8 of 10 cipher words sure, *patre* probable (one blotted group), `132` open; 9 of 10 if *patre* is counted. Two cells that were interpolated in the key, `56 = l` (*clam*) and `63 = f` (*confesario*), are used here for the first time and fit; `key.tsv` still marks them `matrix`.
   - Only the sentences that carry cipher are transcribed and translated, not the whole letter (`transcription_1637.txt`, `word_ledger_1637.tsv`, `decryption_1637.txt`, `reading_1637.md`, `translation_1637.md`).
   - One measure, on a blind AI transcription (`dudout/`): z = 4.21 against 200 random letter orders on the same grid (bar: z >= 4 and above every control). Words had been recognised by eye before the protocol was frozen, and the freeze is local. No person has checked the reading.
   - Novelty not established: Jönsson's edition of the Marinus–Oxenstierna letters (behind a CAPTCHA) and DECODE were not consulted.

## System (`key.tsv`) and Ciphertext-Only Recovery

Across both letters, the alphabetical cipher occupies the exact **69-code block `20–88`** (55 distinct codes directly attested — 54 in 1641 plus `78 = d` attested by the 1644 p. 1 gloss *perditis* — and 14 matrix-interpolated) plus **5 open three-digit nomenclator codes** above 100 (`150, 132` in 1641; `113, 146, 132, 199` in 1644; 60 distinct symbols observed in total).

Modular analysis of the bare 1641 two-digit token stream immediately exposed a sharp Index of Coincidence spike at **`mod 23`** (`IC = 0.0732`, 20 distinct residues out of 23), revealing three parallel 23-letter homophone sets:
- Set 1: `20–42`
- Set 2: `43–65` (`+23`)
- Set 3: `66–88` (`+46`)

Unconstrained ciphertext-only simulated annealing (`lang/lm.py`, `la-letters`) on the 1641 `mod 23` residues recovered a **closed-form 6 × 4 column-major transposition of the 23-letter Latin alphabet** (`a–f`, `g–n`, `o–t`, `u–y` written down 4 columns and read across 6 rows):

| Row | Col 1 (`a–f`) | Col 2 (`g–n`) | Col 3 (`o–t`) | Col 4 (`u–y`) |
|---|---|---|---|---|
| 1 | `a`: 20, 43, 66 | `g`: 21, 44, 67 | `o`: 22, 45, 68 | `u`: 23, 46, 69 |
| 2 | `b`: 24 *(m)*, 47, 70 | `h`: 25, 48, 71 | `p`: 26, 49, 72 | `v`: 27, 50, 73 |
| 3 | `c`: 28, 51, 74 | `i`: 29, 52, 75 | `q`: 30, 53 *(m)*, 76 | `w`: 31 *(m)*, 54 *(m)*, 77 *(m)* |
| 4 | `d`: 32, 55, **78** *(1644)* | `l`: 33, 56 *(m)*, 79 | `r`: 34, 57, 80 | `x`: 35 *(m)*, 58 *(m)*, 81 *(m)* |
| 5 | `e`: 36, 59, 82 | `m`: 37, 60, 83 | `s`: 38, 61, 84 | `y`: 39 *(m)*, 62 *(m)*, 85 *(m)* |
| 6 | `f`: 40, 63 *(m)*, 86 *(m)* | `n`: 41, 64, 87 | `t`: 42, 65, 88 | — |

*(Cells marked `(m)` are matrix-interpolated and unattested in both letters; `78 = d` is newly attested in 1644 p. 1 `perditis`.)*

All 231 active two-digit tokens across both letters (151 in 1641 + 11 glossed on 1644 p. 1 + 69 bare on 1644 p. 2) fit this exact 6×4×3 grid with zero exceptions (`0.0` polyphony), proving that Marinus used the exact same cipher table from at least June 1641 through May 1644. Code `132` recurs unglossed in both letters (`conversique ad vicini <132> opem` in 1641; `quorundam ex senatu <132> faventium` and `in favorem tam <199> quam <132>` in 1644), strongly pointing contextually to France (*Gallia* / *Galli*, paired with Sweden `199`), while `150` (1641), `113` (1644 p. 1), and `146` (1644 p. 2) contextually fit the Bernese authorities, *nostras* / *Suecicas*, and the Swiss Protestants respectively. Because none of these five 3-digit values is directly attested by a gloss or key sheet, all five are left honestly open in `key.tsv` and the word ledgers.

## Validation & Reproducibility

- **`docs/_validate.py marinus1641`** (`validation.tsv`, `la-letters` order 4 nospace): scores **strictly unglossed** ciphertext across both letters — 151 active tokens from 1641 + 69 bare active tokens from 1644 page 2 = **220 read tokens** (6 unread open nomenclator tokens `150, 132, 146, 132, 199, 132`, 54 types, 4.07 tokens/type); the 11 contemporarily glossed tokens on 1644 page 1 (`res`, `perditis`) and `113` are deliberately excluded from `validation.tsv`:
  - Reading (key K): **`-2.370`** (`polyphony 0.0`)
  - Random keys (`n = 200`): `-6.173 ± 0.353`, max `-5.225`, **`z = 10.8`**, `p = 0.005`
  - Shuffled refit (`n = 6`): `-2.952 ± 0.061`, max `-2.891`, **`z = 9.6`**, `p = 0.1429`
  - Annealer power: `-2.576`
  - **Verdict: `pass`**.
- **`python3 targets/marinus1641/verify_replay.py --perm`**: verifies all 69 cells of the `6×4×3` matrix + 5 open nomenclator codes, deterministic replay of all 238 tokens (`153` in 1641 + `85` in 1644 = `100.0%`), exact reconciliation of both `word_ledger.tsv` (`24/26 = 92.3%`) and `word_ledger_1644.tsv` (`11/16 = 68.8%`; combined `35/42 = 83.3%`), exact blind-reader collations (`1641`: `152/153 = 99.3%`; `1644`: `85/85 = 100.0%` between blind Readers A and B, `84/85` vs final unclipped scan after fixing `140 -> 146`), and seeded `la-letters` permutation tests (`n = 500`) for 1641 bare, 1644 page 2 bare, and combined bare text.
- **Blindness and provenance:** Both blind transcriptions for 1641 (`transcription_blind_A.txt`, `transcription_blind_B.txt`) and both blind transcriptions for 1644 (`transcription_1644_blind_A.txt`, `transcription_1644_blind_B.txt`) were performed by fresh AI subagents viewing only the cropped scans, with zero access to `key.tsv` or plaintext. No human palaeographer has inspected the scans yet.

## Prior art

- Checked `origin/main` (`targets/`, `catalogue.json`, `research/leads.json`) and all 1,699 `key*.tsv` files on `origin/main`: zero matches (`marinus1641` is absent, and no existing key matches `20–88` mod 23 at >= 45%).
- Checked *Briefwisseling van Hugo Grotius*, Vol. XII, no. 5227 (13 June 1641, Huygens ING `grotius.huygens.knaw.nl/letters/5227/`): footnote 1 explicitly identifies the 1641 Latin duplicate in RA Stockholm (*Gallica* 10) as an unpublished parallel letter to Axel Oxenstierna.
- **Printed AOSB (*Rikskanslern Axel Oxenstiernas skrifter och brefvexling*, Senare avdelningen):** Checked the printed volumes of *AOSB Senare avdelningen* (vols. 1–14, Kungl. Vitterhetsakademien / Riksarkivet). Carl Marinus's letters to Axel Oxenstierna (1633–1649) are **not** included in printed volumes 1–14; they are designated as *Avd. 2, Bd 15* (*Brev från Carl Marinus till Axel Oxenstierna 1633–1649*, ed. Arne Jönsson) and published via Riksarkivet's online Oxenstierna database rather than in the older printed volumes.
- **DECODE `7688` and Riksarkivet record `ao_4173`:** DECODE record `7688` (`Oxenstiernska samlingen_E657-4173`, 6 May 1644, cipher type "Unknown", no key record) states in its additional information: "The edited and decrypted text can be found in the Riksarkivet's digital archive" (`sok.riksarkivet.se/?Sokord=1644-05-06+ex+loco+solito&...&postid=ao_4173`), for the **6 May 1644** letter (not the 1641 letter), and gives the record status as "Decrypted" (maintainers, 21 Dec 2026, from the record page and the DECODE API view; the PR text had read "key listed as Unknown", which is the record's cipher-type field). So a decipherment of the 1644 letter very probably exists in Jönsson's online edition; its extent (the recipient's two glosses only, or the editor's solution of page 2 and of the codes) is not known. Whether the edition also has the letter of 3/13 June 1641 (the R0003228 text is a duplicate; where the original sent to Oxenstierna is was not checked) is not known either. Riksarkivet's Oxenstierna web interface is gated behind CAPTCHA and was not accessed; our transcription and reading of the 1644 letter derive directly from the DECODE `7688` scans and `key.tsv`.

- **The edition's open pages (maintainers, 21 Dec 2026).** The introduction to the Marinus edition (`sok.riksarkivet.se/oxenstierna/carl-marinus`, signed Arne Jönsson, open without a CAPTCHA) says Marinus, an exiled Bohemian Protestant, served from 1633 to 1649 as Swedish agent and resident in Switzerland, stationed mainly at Zurich; that he wrote to Oxenstierna in Latin and to Grotius in French (that correspondence printed in the *Briefwisseling*); and that he stayed in Sweden in 1644-1645 and from 1649 until his death in 1651. It also says that in 1633-1634 Gustav Horn stood at Lake Constance trying to take Konstanz. It does not mention cipher. DECODE 7688 gives the author as "Chancery scribe and Carl Marinus" (record page and API view, 21 Dec 2026). The editorial principles page (`sok.riksarkivet.se/oxenstierna/utgivningsprinciper`, open) says solved cipher is printed in italics, in angle brackets when the solution is the editor's, without them when it is the recipient's. The list of letters and each letter record redirect to a CAPTCHA (checked by plain request, 21 Dec 2026; not passed).

- **22 Dec 2026, letter of 20 April 1637:** *Briefwisseling van Hugo Grotius* vol. 8 (1637), table of contents on DBNL: the letter is not in it; its only letter of 20 April 1637 is no. 3037, from Peiresc.
- **22 Dec 2026, letter of 20 April 1637:** the letter is not in this repository (`origin/main` af3a072d) nor in the titles and descriptions of the 104 open pull requests. The volume is: `research/sweep_2026-11_riksarkivet_west/findings.md` lists `R0003222` as "no cipher seen", from a sample of 15 of its 447 images.

## Clear-text collation (maintainers, 21 Dec 2026)

The cipher groups were not changed. The clear Latin of the contributed transcription and reading was compared by eye
with the Riksarkivet IIIF images 00455 and 00456 and the DECODE 7688 pages 1-3 at the write-up, and these slips were
corrected in `reading.md`, `transcription.txt`, `translation.md`, `reading_1644.md`, `transcription_1644.txt` and
`translation_1644.md`:

- 1641, 00455R: *modo quaeque pars aequitati* (not *quisque suae*); *volunt. Lenitiva suorum Amicorum respuant* (not *Consilia*): the "gentle remedies" set against the *cathartico* of the next line.
- 1641, 00456L: *Populo ac eius Primoribus* (not *Aulis*); *quorum fiducia ausa* (not *potentia*); the clause *dubitatur ne brevi et Praefectum Austriacum in Vulturenam expediat, qui [...] nomine Rhaetorum ... partem ibi administrationis capessat* and the sentence *De quo plura mihi hic scribenda essent, nisi aliena nunc a tempore ducerem* were missing from the reading (the translation had the first); one word of the clause is unread.
- 1641, 00456R: *Si in Rhaetia mihi manere* (not *Silesia*); the autograph postscript (Harcourt, Prince Thomas, Catalonia) added to the reading in Latin, two words unread.
- 1644, p. 1: *in Caesaris favorem Purpuratorum animis* (not *Turcarum*); p. 2: *ad propudiosam hinc proficiscendi*; p. 3: *acceptoque iam ex Germania*, and in the postscript *accepero, cogar*.

This was one pass by an AI session, not a full collation; no person has checked the clear text.

## Second copy (issue #4075, 25 Dec 2026)

Copied again from the full-size Riksarkivet images before this folder was opened: the first 40 numbers of the letter of 20 April 1637 and the first 40 of image 455 (1641). 1637: 39 agree and the blotted fourth number was left unread. 1641: all 40 agree. The author had seen the letter table on our page, but did not decode while copying.

The 1637 letter tests the key, because `key.tsv` was last changed on 21 December 2026 and the 1637 files came on 22 December. The new copy gives *pat?e iosefo confesario <132> tigurini clam hofqir*. It has two numbers that no other letter shows and whose values came from the 6x4x3 table alone: 63 = f in *confesario* and 56 = l in *clam*.

The blotted number (*patre*): at 5519 x 4112 pixels the second figure looks like a 4 and the first cannot be read. That fits 34 and not the 49 of the first blind reader. It stays a doubt.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. The rest of both letters and the letter of 1644 were not copied again.

## Transcription doubts

Readers were AI sessions (two independent blind Gemini subagents per letter directed by Viktor Kvant on the Riksarkivet IIIF 5594×4099 scans for 1641 and the DECODE 7688 scans for 1644); no human palaeographer has checked the scans yet.

- 29 (1641, 00455R Block 1, Line 6, 10th group, between 50 and 28 in `vicini`) - read: 29; checked: image, decode, transcription; both blind readers read `29[?39]` because the tall ascender loop of `h` from `cathartico` below intersects the left side of the `2`; baseline foot favors `29` (`i` in `vicini`, whereas `39` = `y` is impossible).
- 61 (1641, 00455R Block 2, Line 1, 6th group, between 52 and 60 in `gentis`) - read: 61; checked: image, decode, transcription; Reader B read `61` unambiguously while Reader A read `62[?61]` on the cramped second digit; `61` decodes to `s` in `gentis` (`62` = `y`).
- 80 (1641, 00455R Block 2, Line 2, 4th group, immediately after `ac` in `relligionis`) - read: 80; checked: image, decode, transcription; Reader B read `80` unambiguously while Reader A flagged `80[?88]` due to a tight top-left closure on the `0`; `80` decodes to `r` in `relligionis` (`88` = `t`).
- 146 (1644, E 657 p. 2, Line 5, after `Interea eius causa`) - read: 146; checked: image, transcription, decode (open code: the decode cannot decide it); the initial cropped strip given to blind readers clipped the upper ~20% of line 5, causing both blind readers to read `140` (Reader A flagged `140[?146/148]`); an unclipped 4x zoom of full page `IMG_R7688_I34655_P2.jpg` clearly shows the tall ascending curve of `6` matching every other `6` on the page, fixing `146` (open 3-digit nomenclator code).
- 52 (1644, E 657 p. 2, Line 6, 1st group, in `inuidiam`) - read: 52; checked: image, decode, transcription; both blind readers read `52[?12]` because the narrow sinuous `5` has a minimal top flag; `52` decodes to `i` in `inuidiam` (`12` is outside the `20–88` key range).
- 55 (1644, E 657 p. 2, Line 6, 2nd group, in `inuidiam`) - read: 55; checked: image, decode, transcription; heavily re-inked/overwritten and crossed on the left by the `p`-descender of `Septimanas` above; both blind readers read `55` as primary (`55[?35/85]` / `55[?57/?35/?85]`); `55` decodes to `d` in `inuidiam`.
- 61 (1644, E 657 p. 2, interlinear insertion between Lines 7 and 8, 6th group, in `iussu`) - read: 61; checked: image, decode, transcription; the arch of `6` touches the top of the curved `1`; both blind readers read `61` as primary (`61[?67/69]` / `61[?67]`); `61` decodes to `s` in `iussu` (`67` = `g`, `69` = `u`).
- 43 (1644, E 657 p. 2, Line 8, 6th group, in `accusatus`) - read: 43; checked: image, decode, transcription; authorial overwrite in dark ink (`4` clearly written over an earlier curved digit, likely `6`, followed by bold `3`); both blind readers read `43` (`43[?45]` / `43`); `43` decodes to `a` in `accusatus`.
- 43 (1644, E 657 p. 2, Line 16, 7th group, in `tripdiatum`) - read: 43; checked: image, decode, transcription; right contour of `3` is heavily inked/blotted and touched underneath by the top loop of `C` in `Constantiam`; both blind readers read `43` as primary (`43[?48/45]` / `43[?48]`); `43` decodes to `a` in `tripdiatum` (`48` = `h`).

## Remaining gaps

- `<150>` (1641, 00455R Block 1, Line 1: `Sed Prudentiores metuunt ne <150> qvi pro magnis principibus haberi ... volunt`) - blocker: no-key-material; single-occurrence 3-digit nomenclator code, contextually the Bernese authorities (*Bernates* / *Bernenses*), unrecoverable without Marinus's nomenclator key sheet or a glossed witness.
- `<132>` (1641, 00455R Block 1, Line 6: `conversiqve ad vicini <132> opem`; and 1644, E 657 p. 2 twice: `quorundam ex senatu <132> faventium`, `in favorem tam <199> quam <132> acta sunt`) - blocker: no-key-material; 3-digit nomenclator code occurring unglossed three times across 1641–1644, contextually France (*Galli* / *Galliae*), unrecoverable without the nomenclator key sheet or a glossed copy.
- `<113>` (1644, E 657 p. 1: `ut res <113> pro perditis teneant`) - blocker: no-key-material; single-occurrence unglossed 3-digit nomenclator code, contextually *nostras* / *Suecicas*, unrecoverable without Marinus's nomenclator key sheet.
- `<146>` (1644, E 657 p. 2: `Interea eius causâ <146> magnam invidiam sustinent`) - blocker: no-key-material; single-occurrence unglossed 3-digit nomenclator code, contextually *Helvetii* / *Protestantes*, unrecoverable without Marinus's nomenclator key sheet.
- `<199>` (1644, E 657 p. 2: `in favorem tam <199> quam <132> acta sunt`) - blocker: no-key-material; single-occurrence unglossed 3-digit nomenclator code paired with `<132>`, contextually Sweden (*Suecia* / *Sueci*), unrecoverable without Marinus's nomenclator key sheet.
- Prior art: Jönsson's online edition (AOSB II:15) not checked - blocker: needs-physical-access; DECODE 7688 states that the edited and decrypted text of the 1644 letter is there; the online edition of Marinus's letters (AOSB II:15, ed. Arne Jönsson, sok.riksarkivet.se/oxenstierna) prints solved cipher by its editorial principles ('utgivningsprinciper': in italics, in angle brackets where the solution is the editor's); its letter records are behind a CAPTCHA and were not checked (21 Dec 2026), so whether it already deciphers either letter is open. (added by the maintainers at the merge, review round 20)
- `patre` (1637, `R0003222` image 289), 4th group blotted: `34` from the sense, `49` for the blind reader. Blocker: illegible on the 2000-pixel scan; on the full-size image the second figure looks like a 4 and the first cannot be read (issue #4075).
- `<132>` occurs once more in the 1637 letter (*Iosefo confesario <132>, qui ut pontifici*). Blocker: no-key-material.

## Escalation

- [x] siblings: checked the full 512-image volume `R0003228` (`SE/RA/2105/I/A/7/10`) via local OCR sweep and inspected surrounding leaves (no other bare Marinus cipher letter or clear copy of the 1641 dispatch exists in `R0003228`), and added Carl Marinus's 6 May 1644 sibling letter (`Oxenstiernska samlingen` `E 657`, DECODE `7688`) as Document 2 in this target, confirming exact key identity across 1641–1644. (Maintainers, 21 Dec 2026: the project's harvest of the DECODE record list (10,106 records, September 2026, kept outside the repository) has no other record naming Marinus.)
- [x] clear-pages: read all clear pages of both documents (`00455R–00456R` for 1641; pages 1–3 plus the left margin and autograph P.S. for 1644, noting page 4 as a clear French Venetian news extract) and cross-checked 1641 against Marinus's parallel clear French letter to Grotius of the same date (*Briefwisseling* XII, no. 5227).
- [x] known-keys: checked against all 1,699 `key*.tsv` files on `origin/main` (zero matches >= 45%) and against DECODE (`7688` has no key record linked; cipher type "Unknown").
- [x] print: checked *Briefwisseling van Hugo Grotius* Vol. XII no. 5227 (Huygens ING; footnote 1 confirms the 1641 Latin duplicate in RA Stockholm is unpublished) and verified that printed *AOSB Senare avdelningen* vols. 1–14 do not print Carl Marinus's correspondence (designated for online *Avd. 2, Bd 15*, ed. Arne Jönsson; Riksarkivet web record `ao_4173` is behind CAPTCHA and was not accessed).
- [x] key-rebuild: all 69 active letter cells (`20–88`) fixed by the exact `6×4×3` mod-23 formula (55 directly attested across 1641–1644, 14 matrix-interpolated); 231/231 active two-digit tokens decoded (`0.0` polyphony); all 5 unattested three-digit nomenclator codes (`113, 132, 146, 150, 199`) honestly left open.
- [x] retry: re-cropped the upward-sloping 1641 Block 2 (`00455R`) at full 5594×4099 resolution (152/153 blind agreement) and re-cropped 1644 p. 2 line 5 unclipped at 4x zoom to resolve `140 -> 146` after initial top-edge clipping.
