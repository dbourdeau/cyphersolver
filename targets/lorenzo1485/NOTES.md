# lorenzo1485: "Magnifico Lorenzo" cipher letter with news from Naples, c. 1485 (ASF MAP LXXII doc. 216; catalogue 2324)

Status: in progress (Gabbrielli key 24 matched, with two AI-assisted partial readings in attempt_fauxnatty/; profile retains not read pending full human paleographic verification and recovery of worn lines and nine unattested signs)

## Document

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza LXXII, doc. 216: one leaf, recto and verso, about
33 + 34 lines, mostly sign cipher between clear words. Opens "Magnifico Lorenzo, a voi mi raccomando. Questo dì ...
lettere da Napoli continenti come le cose ..."; verso has about 4 clear lines ("Seguendo, ho haute lettere dal Cambino
... e danari ci mandate ... le bombarde ..."). Small superscript letters (o, e, n, m, t, s, d, so, w) sit over about a
third of the signs (catalogue vetting, 6 Nov 2026). Images: IIIF
`.../mediceo_avanti_principato/00100072/A0000517.ptif` (recto) and `A0000518.ptif` (verso), riproduzione 79626-79627.

## Log

- 18 Dec 2026, session 1 (Claude Opus, one of five parallel agents): work folder created. The ASF server
  (archiviodistatofirenze.cultura.gov.it, and cultura.gov.it as a whole) refused TCP connections from this machine from
  13:58 to at least 14:10 (curl: "Failed to connect ... port 443"; DNS resolves to 2.42.229.114). Chrome could not load
  the MAP page either. No image cached anywhere in the checkout. Polling at 2-minute intervals.
- Prior art (web search, 18 Dec): nothing on this letter. The 1957 printed inventory lists an unrelated procura (1488)
  as old c. 216 under LXXII: the old carta numbering differs from the modern doc. number, as for doc. 171.
- Candidate keys to compare once the signs are seen: MAP LXXII 181 (Baccio Ugolini, Naples nomenclator), 178-188 generally,
  CXIX 115-127; CXXIV 184 (a Naples-barons letter of c. 1485-86 with interlinear decipherment: a key source on the same
  subject); Gabbrielli key 21 / the Capponi 1486 key (`targets/capponi1486/key.tsv`).
- Session 1 closed at 14:40 with the server still unreachable (25 polls, all connection failures, 13:58-14:40). Nothing
  transcribed; no key work done. Coordinator instruction for the next session: transcription by a Sonnet subagent
  (append after every line), spot-checked against one crop.

- 18 Dec 2026, session 1 resumed (server back, ~15:10). Fetched to `img/` (git-ignored working copies):
  216 recto/verso full size (`A517.jpg`, `A518.jpg`, 1272x1795, the server maximum: IIIF info.json lists no larger
  size); neighbours 215 (`A515-516`, the 1514 code with its own interlinear gloss, a different system) and 217
  (`A519-520`, Latin medical recipes, old c. 260): **no decipherment slip on either neighbour**. A513-514 are a strip.
- **Transcription** (`transcription.txt`, legend `sign_legend.md`): a Sonnet subagent, line by line on 2.5x crops in
  `img/lines/`, appending per line. Recto 26 lines (r22-r26 in two columns), verso 26 lines; 2,654 cipher tokens by
  my parse (`--measure`: 2,790 tokens incl. clear words, 305 distinct because superscripts are fused to their base
  sign), **1,094 of them marked `?` or `?x` (41%)**. The signs are 8-12 px tall at the only resolution served.
  Spot checks by me against the crops: v15 agrees with my own reading on about 85% of signs; r03 on about 70%
  (the dark centre of the recto, r08-r19, and v18-v26 are worse). Clear text: r01-r02 ("Magnifico Lorenzo, a voi mi
  raccomando ... lettere di Napoli continenti come le cose ..."), v06-v09 ("... et ho visto le bombarde ..."), r25R
  and r26L short clear lines; the subagent's clear words are partly guessed.
- Sign profile (base signs): 8 (254), 1 (184), 5 (147), = (138), n (136), 7 (135), o (120), 4 (116), 0 (113),
  m (111), 3 (85), 9 (76): a digit-heavy set with cursive letter-like signs (n, m, o, b, z, y, u), a big-loop sign
  (D/∂), ⊙ on the verso, recurring groups "u u g"/"u m", "n o b", "5 o", "8 u m". Superscripts (o, m, w, s, n,
  so) over ~5% of tokens as transcribed; the same superscript sits over different base signs and one base sign
  carries different superscripts, so they are not a running value list (agrees with the vetting).
- **Key comparison** (sheets fetched and viewed as contact sheets, alphabets zoomed):
  - LXXII 178-188 (images A0000417-454): 184 (`K427`) and 188 (`K439`) share one alphabet (a = + || c, e = 3 m,
    i = 8 7 6, h = T ⊥ ...): applied by shape (`key184_K427.tsv`) it gives no Italian. 179 ser Andrea (`K419`:
    a = 1 2 3, b-g = 4-9, h-z Greek): digit-heavy like the letter but gives gibberish (`key179_K419.tsv`,
    seed score -4.34/char). 185 (`K431`), 186 "indiavolata" (`K433`), 183 (`K425`, symbols), 180-182: sign sets
    do not match (186 is #/‡-type symbols; 183 dots and strokes).
  - CXIX 115-127 (images 00100119/A0000274-298, `X119_*.jpg`): 115 "Con lo duca de Calabria (1485)" (symbols
    + 2 ÷ ħ m g f ...), 124 (a-i = 1 5 3 p 4 6 8 7 9 ...: applied, `key_cxix124.tsv`, no Italian), 116-123, 125-127:
    none matches the letter's sign set by eye.
  - CXXIV 184 (00100124/A0000381, riproduzione 123171; c. 1485-86 Naples barons with interlinear gloss): its signs
    (b, y, w, g, o, γ) are a different set; not this key.
- **Anneal** (`anneal.py`, it-cinquecento order 4, homophonic, `?x` taken as x, bare `?` a break): unpenalised it
  collapses to "iiii" (the corpus scores roman numerals well); with a unigram KL penalty (LAM 3) the best of 3
  restarts is -2.938/char against **-2.963/char for the shuffled-token control** (`anneal_kl.log`,
  `anneal_kl_control.log`): no signal. Real Italian scores about -1.5 to -1.9.

- 18 Dec 2026, second round (coordinator's list):
  - **Resolution.** The 1272-px cap is the scan's, not the viewer's: IIIF info.json and the IIP `OBJ=Max-size`
    give 1272x1795 with 6 resolution levels; a region at size `full`/`max` returns native pixels (400x400 for a
    400x400 region), `pct:200` or `800,` only upsample. No higher scan to tile.
  - **Second blind reader** (Sonnet, `transcription_b.txt`, crops in `img/linesB/`, did not see reader A's file):
    lines r02-r07, v13-v17. `agree.py` aligns A and B: **247 of 615 aligned positions agree (40.2%)**, best on v15
    (39 of ~60), worst on r04 (8 of 50). `agreed.txt` keeps only the agreed signs; it is broken into runs of 2-4
    signs. Reader B also reports the verso lines slope (flat crops mix neighbouring lines), which explains part of
    the disagreement.
  - **Anneal on the agreed signs** (`agreed_anneal_*.log`, 3 restarts each): plain -0.705/char, shuffled control
    -0.722, seeded with 179 -0.671, 184 -0.701, CXIX 124 -0.757: all overfit tiny segments; no difference from the
    control. Seed scores before annealing: 179 -2.63, 184 -2.64, CXIX 124 -4.03. No signal.
  - **Key 184 re-read** with cursive equivalences (π written like n, ÷ like =, σ like 0, s like 5;
    `key184_K427_v2.tsv`): applied to the full transcription, still no Italian ("aooiueilsi", "oeiuiuiisrru ...").
  - **Cribs** (`crib.py`; homophonic rule, ≤2 wildcards): over the full transcription "cambino" fits at 698 of
    2,630 positions, "napoli" 968, "bombarde" 497, "danari" 1,025, "re ferdinando" 68, "duca di calabria" 21; with
    the eight commonest signs held to vowels or n/r/l/s/t, still 109 / 541 / 37 / 582. On the agreed lines 45 / 81 /
    28. Cribs do not select a position at this noise level.
  - **Nomenclator test.** Digits are 51% of the cipher signs and digit runs fall off geometrically (236 singles,
    103 pairs, 69 triples ...), so the digits are alphabet signs, not a numbered code. But some pairs are enriched
    over chance: 1-0 38 vs 8.8 expected, 1-1 32 vs 14.4, 1-6 10 vs 4.7, 1-2 8 vs 3.4, 1-3 11 vs 6.6, while 1-4,
    1-5, 1-7, 1-9 fall below chance; 3-0, 3-3, 3-4 and 5-4, 5-5 are about 2x. In key LXXII 184 (`K427`, read
    18 Dec) the nomenclator runs Papa 10, Re di Napoli 11, Viniziani 12, Fiorentini 13, Duca di Milano 14,
    S. Lorenzo 15, Duca di Calabria 16, Duca di Ferrara 17, Marchese di Mantova 18, Don Federigo 19, Duca d'Urbino
    20, Re di Francia 30, Re di Spagna 31, Duca di Lorena 32, Duca di Savoia 33, Contessa di Furlì 34, Senesi 40,
    Genovesi 41, Lucchesi 42, Napoli 54, Siena 55, Ascanio 56, Datario 57, Aleria 58. The enriched numbers are
    the Barons' War actors (Pope, King of Naples, Venetians, Florentines, Duke of Calabria). **A lead, not a
    result:** numbering names from 10 is common to several Laurentian keys (CXIX 120 also starts at 10), and
    1-0 / 1-1 may be cursive ligatures read as two digits (contexts like "1 0 1 0"). It does suggest a letter
    alphabet plus a two-digit name code, c. 1484-90.

- 18 Dec 2026, third round: **shape-by-shape comparison** by me (no subagent) of the clearest line (v15, crop
  `img/lines/v15.png`) against the key 184 alphabet rows (`img/cmp_v15_k184.jpg`; 188/`K439` has the same alphabet).
  The letter's commonest groups have no counterpart in 184/188: the double-bowl "uu"/"um" sign (in "8 uu g",
  "7 uu g", "uu y"), the hanging triangle ∇, the run "n o b". Signs that do look alike (3 = e, 8 and 7 = i, 4 and
  q = r, o = s, 1 and p = u, 5 = c, + = a) give v15 as "i i r u s s ? i e c c r ...", not Italian; with key 179
  (digits a-g, Greek h-z) "f e ? u p p d f a c c b ...". No shape-to-shape mapping gives a word on the line, so the
  10/11/16 = Papa / Re di Napoli / Duca di Calabria test could not be run in context (no surrounding plaintext).
  **Stopped here** on the coordinator's rule: blocked on legibility at the only online resolution.

## Remaining gaps

- **Worn and creased passages (`R13–R15`, `R22–R26`, `V23–V26` and faint ink along the recto fold):** mostly unread at the 1272 × 1795 server maximum; the 18 Dec pre-key 40.2% inter-reader agreement and negative tests on MAP LXXII 178–188, CXIX 115–127 and CXXIV 184 are preserved in the log above. **Blocker: `illegible`** (requires higher-resolution photography or physical inspection at ASFi).
- **Nine unattested signs (`X1`, `NU`, `BOXE`, `LOOP`, `LOOP2`, `K`, `H~`, `M~`, `L~`) and one context-inferred syllable (`X2 = fi*` on `R05`):** absent from Yale frame 58-28, and frame 58-29 begins key 25 (1492). **Blocker: `open-codes`** (requires another copy of key 24 or a glossed sister letter using key 24, such as MAP XLIII docs 10 and 12).
- **Full human paleographic check of the 52-line reading:** only 25 pre-key `V11–V26` tokens (`verso_v11_v26_audit.tsv`) and 7 specific doubtful spots (`second_reading/crop_check.tsv`) have been checked personally by `fauxnatty`; `R02 <X1>`, `R07 <NU>`, and the rest of the 52 lines remain AI-only. **Blocker: `workable`** (on existing crops for the clearer lines; `illegible` on the worn lines).
- **Sender, Duke, and exact date:** ASFi lists doc. 216 as anonymous and undated; Piero di Gino Capponi (May–June 1486) is provisional. **Blocker: `needs-physical-access`** (ASFi Dieci di Balìa, Responsive 36, ff. 330r, 352r, 362r are not digitized online and remain uninspected).

## Escalation

0. Done 18 Dec: steps 1-2 below at contact-sheet level, and one anneal with a control (no signal).
1. (done) Fetch `A0000517.ptif` and `A0000518.ptif` full size (`.../iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100072/A0000517.ptif/full/full/0/default.jpg`) into `img/`, plus neighbours 515-516, 519-520 (docs 215, 217) for any slip.
2. Sign inventory; compare at once with key sheets LXXII 178-188 (181 Ugolini/Naples first), CXIX 115-127, the
   CXXIV 184 glossed Naples letter, and `targets/capponi1486/key.tsv` (Gabbrielli key 21).
3. Superscript values as seeds; anneal on `lang` Italian (`it-cinquecento`); read clear-word context (Cambino, danari, bombarde).
4. Re-transcribe v13-v17 and r02-r07 by a second blind reader; keep only signs both agree on; rerun the anneal and
   the control on that subset; try seeding with the 179 and 184/188 keys again.
5. Crib: "Cambino", "Napoli", "Re", "Duca di Calabria", "bombarde", "danari" from the clear passages, dragged over
   the cleaned lines.
6. Other Laurentian keys outside MAP LXXII/CXIX (Gabbrielli key volume, Dieci di Balia; `targets/capponi1486`
   key 21 for 1486) against the sign profile above.
7. (done 18 Dec) steps 4-6 tried at the level the transcription allows: no signal (see log).
8. Next: a sign-by-sign comparison of the letter's shapes with the key 184/188 alphabet, not by ASCII code
   (shape crops of each frequent sign next to the key sheet), and a test of 10/11/16 as Papa / Re di Napoli /
   Duca di Calabria in context once a line reads.

## 19 December 2026 — Second attempt (fauxnatty): Gabbrielli key 24 matched, with two AI-assisted partial readings

**Status.** The cipher system and its external key are identified, and two AI-assisted partial readings cover all 52 lines. Because worn lines remain mostly unread, nine signs lack attested values on Yale frame 58-28, and full human paleographic verification is pending, the profile retains `not read` (`state: "decoded, not read"` on both text entries) and claims no whole-letter word-read percentage or human reading grade.

**AI tools used (18–19 December 2026).** OpenAI Codex produced the 52-line pre-key transcription on 18 December, and the Gabbrielli key 24 sheet comparison and the frozen/key-guided replays on 19 December. Google Gemini (Antigravity) verified the ASFi MAP LXXXII doc. 142 and LXXXVIII doc. 414 negative key checks on 18 December, and on 19 December ran the `V11–V26` pre-key paleography audit (four parallel workers and one cross-checker) and packaged and verified this combined branch. Claude Opus 5.5 produced the second full-page eye reading and the automated cross-comparison (`second_reading/`) on 19 December.

### Key and direct visual evidence

The 18 Dec session's observation that superscript marks are integral to cipher signs rather than a running value list is confirmed by [Gabbrielli key 24, Yale reel 58 frame 58-28](https://doi.org/10.60600/YU/XKVOWE/LGEOEA), headed Piero Capponi, 1486. A direct image comparison on the clearest portions of both sides matches the crossed p (C), the tall hook with a tucked oval (H), and narrow z (E); the corresponding pre-key labels `p hookoval dash2` occur 16 times. A marked z (PE), n (R), and those same three signs give PERCHE in four clean pre-key occurrences. The marked g shapes supply TO, SI, QUE and other syllables; the triangle is G, marked eights give NO, RE, TA and DI, and the 16 pair is O. The earlier lead from key LXXII 184 where 16 names the Duke of Calabria relates to that different key; key 24 instead explicitly assigns 16 to O.

Frame [58-25, key 21](https://doi.org/10.60600/YU/XKVOWE/1MW2IX), the alphabet used in `capponi1486`, does have a downward triangle (E), alongside ordinary digit/letter shapes. The key 21 frame shows the alphabet and nulls; the separate gloss-derived working key supplies the nomenclator values pace, papa and Virginio. Frame [58-26, key 22](https://doi.org/10.60600/YU/XKVOWE/T4OTYY) includes marked forms and a small nomenclator as well. Frame 58-28 has the matching syllable table and the G triangle. The immediately following [58-29](https://doi.org/10.60600/YU/XKVOWE/XWOACJ) begins key 25 dated 1492, so no continuation of key 24 appears on that frame.

[`attempt_fauxnatty/key_gabbrielli24.tsv`](attempt_fauxnatty/key_gabbrielli24.tsv) records 120 physically attested entries (31 alphabet entries including shared U/V forms, 13 doubles or digraphs, 68 syllables and eight nomenclator entries). No null list appears on this sheet. Blank Q, fi, ru, vu and ze cells and an obliterated doubles-section item supply no attested value. The sheet includes visually similar forms, especially 9 for I/FA, u with a ring for BE/FU, the ruled bars for Z/ZA and the duplicate U/V columns. The TSV records these as shape ambiguities rather than arbitrarily equating them. The 1486 annotation belongs to the key and the 18 Dec session supplied the `c. 1485` estimate for the letter; ASFi's printed inventory III p. 184 lists doc. 216 as anonymous and undated.

### Frozen and key-guided replay

The 52-line pre-key transcription and the subsequently tightened V11–V26 stream are preserved verbatim in [`attempt_fauxnatty/frozen_transcription.txt`](attempt_fauxnatty/frozen_transcription.txt) and [`attempt_fauxnatty/frozen_v11_v26.txt`](attempt_fauxnatty/frozen_v11_v26.txt). The former has 2,035 tokens, 549 with a literal `?`, 76 unsegmented gaps, 241 exact distinct forms including flagged variants, and 92 distinct forms among unflagged tokens. The latter has 812 tokens, 80 flagged, 23 gaps, 134 exact distinct forms including flagged variants and 84 distinct among unflagged tokens. These counts exclude clear Italian and gap markers from cipher tokens. In [`attempt_fauxnatty/verso_v11_v26_audit.tsv`](attempt_fauxnatty/verso_v11_v26_audit.tsv) (88 isolated `?` rows audited by Google Gemini's four parallel workers and one cross-checker), the `human_verdict` column holds **25 human decisions** by `fauxnatty` (22 resolutions/deletions and 3 kept `?`), **27 entries marked `AI_CONSENSUS_HIGH`**, and 36 unreviewed (blank) rows; unreviewed positions remain AI-assisted. The 18 Dec session's 40.2% inter-reader alignment on its separate transcription is consistent with the resolution problem seen here.

`frozen_shape_map.tsv` was written after the first discovery and before the subsequent 52-line key-guided re-reading. It is a deterministic application to unchanged earlier ciphertext streams, with no plaintext-derived key entries. It is not auditably blind to the discovery. The strict single-token replay maps 989 of 2,035 full-page positions and 522 of 812 tightened positions. The additional span mode maps 1,058 and 558 respectively by recognizing explicitly listed multi-character glyphs such as 16, retaining the original token positions. These are mapped positions, not words read. [`frozen_blind_decode.txt`](attempt_fauxnatty/frozen_blind_decode.txt) records both modes with token-to-value alignments; the raw tightened replay includes FACTO SI PIGLI without any change to the input. The original SHA-256 values are in `frozen_checksums.sha256`.

The second pass inspected all 52 line crops (both halves). [`guided_overrides.tsv`](attempt_fauxnatty/guided_overrides.tsv) records 65 directly inspected source spans on 38 lines, with exact frozen positions and sheet sign IDs. `guided_additions.tsv` records candidate shape equivalences for the remaining positions. [`key_guided_transcription.txt`](attempt_fauxnatty/key_guided_transcription.txt) covers every line, with 356 directly reviewed sign IDs, 1,260 tentative sign IDs, 295 unassigned positions, 76 original unsegmented gaps and nine retained cleartext spans. These are positions in the revised transcription after grouping, not a percent of words read. The candidate replay is in [`key_guided_decipherment.txt`](attempt_fauxnatty/key_guided_decipherment.txt), with all uncertain values marked `[VALUE?]`. The more conservative [`key_guided_direct_only.txt`](attempt_fauxnatty/key_guided_direct_only.txt) suppresses every tentative value. [`guided_audit.tsv`](attempt_fauxnatty/guided_audit.tsv) aligns every output span with its literal frozen source.

Examples from directly inspected first-pass spans (**first pass, partially superseded** by [`second_reading/decoded_corrected.txt`](attempt_fauxnatty/second_reading/decoded_corrected.txt); capitalized unspaced values are from the first-pass key; ellipses separate gaps):

| Line | First-pass excerpt | Corrected gloss / reconciliation with `second_reading/decoded_corrected.txt` |
|---|---|---|
| R06 | EQUESTOFACTO | e questo facto / and this matter (`second_reading`: *si è questo facto di Serzana*) |
| R07 | CHEPAPADICE | che Papa dice / that the Pope says |
| R12, R22 | SIGNORE | signore / lord (`R12`: *Signore Lodovico*) |
| V11 | OGNIALTROCHEVORE[?]ONOI[?]CHEAQUESTO | ogni altro che vorre[n]o noi… che a questo / every other that we would want… that to this |
| V12 | FACTOSIPIGLI … DIBAGNUOLO … FACTIDICIER | facto si pigli… / matter be taken…; di Bagnuolo / of Bagnolo; first-pass `FACTIDICIER` is superseded by `second_reading` *facti di Ser\|zana* (`12` with raised hook = `se`, confirmed on `R06` and `V22` crops) |
| V15 | REAFACTINOSTRIET … NONPIGLINO | `[pensa]re` (continued from `V14` `a pensa\|`) a facti nostri et… non piglino / [to think] of our affairs and… they do not take (not "king") |
| V16 | PERCHEALTRINONIN | perché altri non in… / so that others do not in… (confirmed in `decoded_corrected.txt` `V16–V17`: *perche altri non in[te?]nda questa pratica*) |
| V19 | NEHANNO … QUESTOANNO | ne hanno… questo anno / they have of it… this year (confirmed in `decoded_corrected.txt` `V19`: *questo anno*) |
| V20 | CONCHEHONORE | con che honore / with what honour |
| V21 | CHESIFACCINONSIFACEN | che si facci non si facen… / that it be done, not making… (confirmed in `decoded_corrected.txt` `V21–V22`: *che si facci, non si facen[do] mentione di Serzana*) |
| V22 | FAREAVOI | fare a voi / do for you (`second_reading` reads `a ve? i`) |
| V25 | CHECISONO … CHENON … CESTATO | che ci sono… che non… c'è stato / that there are… that not… there has been (`decoded_corrected.txt` adopts `che ci? so? no?` as doubtful) |

These first-pass excerpts establish the key by direct visual transfer and intelligible passages over both sides; a complete translation awaits full verification and recovery of the worn lines. The prior 18 Dec shorter controls and the 40.2% agreement concern the pre-key transcription and do not contradict the external-key match. In the first pass, no new key value was assigned by plaintext inference; the second reading below infers one syllable (`X2 = fi*` on `R05`, where Yale frame 58-28 leaves `fi` blank).

Reproduce from the namespaced folder with `python3 guided_replay.py --check` and `python3 verify_replay.py`. The first checks deterministic output and the original frozen replay. The second uses a separate implementation to apply the key to each revised sign, compare both output files, check complete source-span coverage, recount, and verify the freeze hashes. These are automated and same-session self-checks, not a human paleographic review.

**Erratum on first-pass key table.** Row 43 of [`attempt_fauxnatty/key_gabbrielli24.tsv`](attempt_fauxnatty/key_gabbrielli24.tsv) transcribes plain `6` as `de`, whereas Yale frame 58-28 gives `dr`. This affects plain `6` in `frozen_shape_map.tsv` and 19 tokens across 14 lines (`R05`, `R15`, `V02`, `V03`, `V11`, `V13`, `V14`, `V15`, `V18`, `V20`, `V22`, `V23`, `V25`, `V26`) of `key_guided_decipherment.txt`. Codex's frozen and first-pass files are left untouched here so the recorded SHA-256 checksums and deterministic replay remain exact; the corrected key value (`6 = dr`) is used in the second reading below.

### Second full-page reading (`attempt_fauxnatty/second_reading/`)

A separate full-page eye reading of all 52 lines with Gabbrielli key 24 was made by Claude Opus 5.5 from the same 1272 × 1795 scan and placed beside the first-pass replay in [`attempt_fauxnatty/second_reading/`](attempt_fauxnatty/second_reading/README.md). It is not a blind reading: the model had seen a few first-pass values and phrases (`T = co`, `facto si pigli`, `Papa non`) beforehand, though it did not open the first-pass files before freezing its initial sign transcription ([`signs_recto.txt`](attempt_fauxnatty/second_reading/signs_recto.txt), [`signs_verso.txt`](attempt_fauxnatty/second_reading/signs_verso.txt), [`decoded.txt`](attempt_fauxnatty/second_reading/decoded.txt)). Those three files are as first recorded; [`reading.md`](attempt_fauxnatty/second_reading/reading.md) was later updated with the five corrections described below.

- **Key and counts.** [`second_reading/key24.tsv`](attempt_fauxnatty/second_reading/key24.tsv) records 118 entries from Yale frame 58-28 (with `6 = dr`), one context-inferred syllable (`X2 = fi*` on R05 `dif-fi*-culta`, where the sheet leaves `fi` blank), and nine unexpanded unknown signs (`X1`, `NU`, `BOXE`, `LOOP`, `LOOP2`, `K`, `H~`, `M~`, `L~`). The initial decode (`decoded.txt`) covers 1,814 signs (1,471 read without doubt and in the key, 324 doubtful, 19 clear with no known value).
- **Cross-comparison and five corrections.** Running `python3 compare.py ../key_guided_decipherment.txt` over the 49 shared cipher lines gives **93.9% agreement on the 561 letters marked settled by the first pass** (wrong-line baseline: 31.4% mean, 40.5% max over 200 shuffles) and **68.4% across all 2,516 letters** (baseline: 27.0% mean, 33.1% max). Inspecting the settled-letter differences on the scan yielded five corrections recorded in [`second_reading/corrections.tsv`](attempt_fauxnatty/second_reading/corrections.tsv) (`V16`, `V17`, `V19`, `V21`, `V25`) and applied in [`second_reading/decoded_corrected.txt`](attempt_fauxnatty/second_reading/decoded_corrected.txt) and [`second_reading/reading.md`](attempt_fauxnatty/second_reading/reading.md) (1,817 signs: 1,472 read without doubt and in the key, 326 doubtful, 19 clear with no known value; verified by `python3 decode.py --corrected`). In particular, `V16–V17` reads `perche altri non in[te?]nda questa pratica` and `V21–V22` reads `che si facci non si facen[do] mentione di Serzana`, while `R06`, `V12–V13` and `V22` confirm `12` with raised hook (`se`) in `Serzana`.
- **Crop check and limits.** Seven specific doubtful spots were personally checked by `fauxnatty` on image crops on 19 December 2026 and recorded in [`second_reading/crop_check.tsv`](attempt_fauxnatty/second_reading/crop_check.tsv) and [`second_reading/comparison.md`](attempt_fauxnatty/second_reading/comparison.md): `X1` (`R03`, `R08`, `R11`, `V20`) and `NU` (`V04` twice, `V19`) are each one repeated sign left unexpanded; square `E` (`BOXE` in `V02`) is distinct from round `E` (`RE FERRANDO` in `V17`); `V17`'s first sign stays doubtful (`in[te?]nda`); `se` (`12` with raised hook) holds in `Serzana` (`R06`, `V22`); `LOOP` (`V02`) and `LOOP2` (`V10`) are distinct unknown signs; and `R06` `[?]iga` stays unread (`fatiga` does not fit the ink). `<X1>` in `R02` and `<NU>` in `R07` were not on the crop sheet, and the rest of the 52-line reading has not been checked by a person. Because the worn lines (`R13–R15`, `R22–R26`, `V23–V26`) remain mostly unread and full human paleographic verification is still pending, `profile.json` retains `not read`.

## Transcription doubts

- **Seven doubtful spots checked on enlarged image crops without overlay (`second_reading/crop_check.tsv`, reviewed personally by `fauxnatty` on 19 December 2026):**
  - `X1` (`R03`, `R08`, `R11`, `V20`): enlarged crops confirm one repeated tall `T`-bar sign; decoded context suggests a feminine singular noun (*pace*, *lega* or *tregua*), left unexpanded because absent from frame 58-28. `R02` (`X1` twice) was not on the crop sheet (model reading only).
  - `NU` (`V04` twice, `V19`): enlarged crops confirm one repeated joined `N`+`U` sign distinct from sheet `M = gr`; decoded plural context (*con li NU … la cedono*) fits *Genovesi*, left unexpanded. `R07` (`NU`) was not on the crop sheet (model reading only).
  - `BOXE` (`V02`) vs. `E` (`V17`): enlarged crops confirm square `E` in `V02` is a different sign from rounded `E = RE FERRANDO` in `V17`; kept separate.
  - `V16–V17` (`in[te?]nda`): enlarged crops confirm `no-n-i-n` at the end of `V16` (caught by the first pass) and `n-da` on `V17`; the first sign of `V17` (`te?`) is too faint to settle on the image and stays marked doubtful.
  - `Serzana` (`R06`, `V22`, and `V12–V13`): enlarged crops of `R06` and `V22` confirm `12` with a raised hook (`se`) before `n` (`r`), settling the second reading's `Serzana` over the first pass's `ci-e-r` (`1` + `z`).
  - `LOOP` (`V02`) vs. `LOOP2` (`V10`): enlarged crops confirm two distinct unknown signs absent from frame 58-28; kept separate.
  - `R06` `[?]iga`: enlarged crop shows a tail-less blot with a round mark above it followed by a small zigzag; neither *briga* nor *fatiga* fits the ink; left unread.
- **Cross-comparison settled-letter diffs checked on the scan by Claude Opus 5.5 against Codex's first pass (`second_reading/comparison.md`, `corrections.tsv`):**
  - `R08` (`havuto` vs. `ha i i`), `V13` (`alla scoperta` vs. `ale a scoperta`), `V15` (`alle conditioni` vs. `ale e con`): second reading supported by image and decoded Italian.
  - `V16` (`altri non in-`), `V19` (`questo anno` vs. `questo a mio`), `V21` (`che si facci` vs. `che si fa a i`), `V25` (`che ci sono` vs. `che [?]`): first pass supported on the image; applied in `corrections.tsv`, `decoded_corrected.txt`, and `reading.md` (`V25` kept doubtful).
  - `V23` start (`[?]o che ca ti` vs. `de che io`): unsettled on both passes due to worn ink.
- **Pre-key `V11–V26` isolated `?` audit (`attempt_fauxnatty/verso_v11_v26_audit.tsv`):** 88 isolated `?` tokens inspected across four parallel Google Gemini workers and one Gemini cross-checker; `human_verdict` records 25 personal decisions by `fauxnatty` (22 resolutions/deletions, 3 kept `?`), 27 marked `AI_CONSENSUS_HIGH`, and 36 unreviewed (blank).
- **Remaining unresolved tokens:** 326 `?`-flagged signs and 19 clear unknown signs in `second_reading/decoded_corrected.txt` (concentrated in worn lines `R13–R15`, `R22–R26`, `V23–V26`), and 295 unassigned positions plus 76 unsegmented gaps in the first pass, remain unsettled at 1272 × 1795 and require higher-resolution images or physical inspection.

### Attribution, archive and access

Malcolm McBratney's notes of 2 December 2026 (`research/vetting_2026-12-02_mcbratney_loose_ends/`) earlier identified Gabbrielli key 24 as the probable key for MAP XLIII docs 10 and 12.

Piero di Gino Capponi's May–June 1486 correspondence is a strong provisional attribution because the key is headed in his name and an earlier handwriting comparison of the clear opening favoured his 1486 letters — **note that this handwriting comparison was the contributor's (`fauxnatty`'s) own judgement, not a paleographic specialist's.** The date and autograph remain open. The campaign's Montorio is Montorio di Sorano, Grosseto, Tuscany. The 24–25 May artillery requests and Milanese cost-sharing (ASFi MAP XLV 246r–247r, XXXIX 516r) and the 27 May Trivulzio report give relevant context; they do not reproduce the letter. ASFi Dieci di Balìa, Responsive 36, ff. 330r, 352r, 362r remains a lead requiring original inspection. Earlier ASFi shelfmark checks (by Google Gemini) identify the undated pseudonym list as MAP LXXXII doc. 142 c. 443 (rather than doc. 72), and the Capponi–Vettori cipher table as MAP LXXXVIII doc. 414 c. 551 (rather than LXXXVII).

ASFi's [MAP project page](https://archiviodistatofirenze.cultura.gov.it/map/progetto/) states that document images may not be downloaded or printed. Local working copies were viewed during earlier analysis before that restriction was noted; this second pass used only the already existing local doc. 216 crops. No new ASFi MAP document images were downloaded and no image files are included in this contribution. The four Yale frame files were used under the dataset's CC0 licence and remain outside the repository. The narrow outstanding bottleneck is human reading of the faint and overlapping signs, especially the recto crease; the key sheet cannot restore pixels missing from the source scan.
