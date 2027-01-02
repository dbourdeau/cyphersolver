# Chicherin to Kopp, Moscow ELLA Dispatch 243 (no. 6305), 19 October 1920 (`chicherin1920no243`)

Status: attempted, open (decoded, not read). Key recovered; 31 of 65 lexical cipher words stand verbatim (47.7%, under the 60% line).

- **Catalogue**: `#11184` (D=3, I=3, S=4, class B)
- **Archive source**: CAW-WBH I.301.8.660 part 1, f. 12, PDF p. 13, Stacja Radiotelegraficzna Torun intercept no. 1952 (received 21 October 1920, 19:18, by Faustman; Moscow radio no. 319, w. 115, dated 19 October 1920, dispatch no. 243 / footer no. 6305). [Archived WBH scan](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=13) · [Sources](sources.tsv)
- **System & novel key**: `ELLA` single ragged columnar transposition, indicator `58466`, **width 24**, **466 grid cells** (`10` columns of length `20`, `14` columns of length `19`). Distinct from `kopp1920` cat. 6208 (`SALAMBO 58404`, width 27) and all 212 previously published column orders in the repository.
- **Column readout order (wire block -> plain column, 0-based)**: `[1, 4, 7, 13, 19, 0, 12, 11, 20, 23, 16, 3, 9, 21, 5, 2, 6, 14, 8, 15, 17, 18, 10, 22]`
- **Inverse (`wire_block_for_each_plain_column_zero_based`)**: `[5, 0, 15, 11, 1, 14, 16, 2, 18, 12, 22, 7, 6, 3, 17, 19, 10, 20, 21, 4, 8, 13, 23, 9]`
- **Reading & translation**: [Russian](reading.md) · [English](translation.md) · [Word ledger](words.tsv) · [Decryption](decryption.txt) · [Key](key.json)

## Historical summary

Chicherin informs Viktor Kopp in Berlin that the Soviet diplomatic/trade mission (with counselor, secretaries, and support staff) is ready to depart immediately for Italy as soon as entry permission is granted by the Italian government, and instructs Kopp to sound out the Italians on timing. Following an explicit telegraphic paragraph marker (`ab[z]ac`), Chicherin directs Kopp to refute the European press campaign of daily fabrications about internal Soviet uprisings as political groundwork for renewed intervention, confirming that everything is calm, there are no uprisings, and Semyon Budyonny is completely loyal.

## Alignment of the 466-cell grid (`58466`)

The raw Polish typescript on p. 13 contains 477 positions across 95 groups plus a final singleton `c` (11 more than the indicator length `466`). Pairwise column-bigram PMI analysis identified column height `~19.4` (width 24) and isolated the 11-cell discrepancy inside plain column 12 (`groups 24–26: ijir. ktios kebsli`), where the Polish clerk had underlined the 6-letter group `kebsli` with a wavy pencil line:
- Group 23 (`oszeb`) ends with `eb` (rows 0–1 of plain column 12: `sove[t]nikom`, `podsobnym`).
- Groups 24–25 (`ijir. ktios`, 10 cells) are an interference/repeat-request span, followed by `kebsli` which restarts with `keb` (repeating `eb`) and supplies `sli` (rows 2–4 of column 12: `seichas`, `t[o]lqko`, `razreshe[n]ie`).
- Two cells (`??`) are missing between `kebsli` and `aotre` for rows 5–6 of column 12 (`po[s]ondirui[te]`, `poluch[it]sia`), after which `aotreiynaxjv` runs cleanly through rows 7–18.
- Replacing `["ijir.", "ktios", "kebsli"]` with `["sli??"]` yields `477 - 16 + 5 = 466` cells, matching indicator `58466` exactly.

## Statistical controls (frozen external Russian Wikipedia LM)

Using the frozen pure-Wikipedia Russian transliteration corpus (`targets/stomoniakov1921/ru_wiki_corpus.txt.gz`, SHA-256 `6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d`, disjoint 60% solver / 40% evaluation split, zero telegram text):
- **Ctrl 1 (2,000 random 24-column permutations on exact 466-cell ciphertext, held-out 40% Wikipedia 4-gram LM):** `real = -3.432208` (408 intact 4-gram windows) vs `-5.184486 +/- 0.104794` (max `-4.817999`), **`z = 16.72`**, `0/2000` exceedances.
- **Ctrl 2 (25 shuffled ciphertexts preserving mask positions, equal-budget fresh 24-thread Rust SA + Or-opt W=24 solver, 96 restarts x 200,000 iterations):**
  - On 60% Wikipedia 5-gram LLR: `real = 1.192300` vs `0.438243 +/- 0.025648` (max `0.493520`), **`z = 29.40`**, `0/25` exceedances.
  - On held-out 40% Wikipedia 4-gram LP4: `real = -3.432208` vs `-4.516615 +/- 0.076222` (max `-4.391717`), **`z = 14.23`**, `0/25` exceedances.

## Transcription doubts

- `ijir. ktios kebsli` (p. 13, row 3, groups 7–9) - read: aligned to `sli??` in `key.json` (`kebsli` underlined with wavy pencil on scan); checked: image, decode, transcription.
- `.....` (p. 13, row 4, group 4) - read: `?????` (5 missing cells in plain column 11, rows 3–7); checked: image, decode.
- `sovan` (p. 13, row 7, group 1) - read: `soran` (pencil `r` sits directly over `v`, preserving typed `o` for `dostigla` and `r` for `razmer[o]v`); checked: 3x image crop, decode.
- `biaxs` (p. 13, row 3, group 1) - read: `hiacs` (pencil `h` over `b` gives `ih`, pencil `c` over `x` gives `intervencii`); checked: 3x image crop, decode.
- `vkpcs` (p. 13, row 6, group 9) and `eincp` (p. 13, row 4, group 9) - read: open typed `c` in both groups (`italiancev`, `p[o]litiches[ki]i`); checked: 3x image crop, decode.
- `rhdnu` (p. 13, row 9, group 8) - read: `rhdnu` (crisp `d` gives `budennyi`); checked: 3x image crop, decode.
- `xpeke` (p. 13, row 1, group 9) - read: `xpeke` (crossbarred `e` gives `ehat[q]`); checked: 3x image crop, decode.
- `aotre` (p. 13, row 4, group 1) - read: `aotre` (pencil `t` clarifies faint typed `t`, retaining `o` for `polo[j]enii`); checked: 3x image crop, decode.
- `roph totolr` (p. 13, row 9, groups 3–4) - read: `roph` (4 letters, wavy pencil underline) + `totolr` (6 letters, sum = 10 cells, no grid shift); checked: 3x image crop, decode.

## Remaining gaps

- **Morse/typescript slips and 16 missing cells across 34 bracketed holes** (`blocker: needs-physical-access`): All 34 repaired words are grammatically and contextually clear in Russian, but confirming verbatim transmitted letters requires an independent intercept or the Soviet outgoing copy in Moscow (AVP RF).

## Escalation

- [x] siblings — Checked adjacent leaves of I.301.8.660 part 1 (PDF pp. 12 and 14) and catalogue entries for 1920-10-19; no second reception of dispatch 243 / 6305 located.
- [x] clear-pages — Read full Polish routing form, service numbers (`nr. 319 w 115`), spoken indicator (`ella piatj wosiem czetyre szestj, szestj`), numeric indicator (`58466`), date (`19 oktober 1920`), serial (`6305`), and signature (`tchitcherin`).
- [x] known-keys — Tested all 212 unique column orders in `cyphersolver/targets/` (including SALAMBO `58404` width 27 in `kopp1920` and ELLA targets `chicherin1920no6985`, `chicherin1920no6993`); none matched (best LP4 = `-4.8597`).
- [x] print — Checked *DVP SSSR* Vol. III, *Sovetsko-germanskie otnosheniya* Vol. 2, DECODE, Cryptiana, Lasry, and HistoCrypt/Cryptologia indexes (`PRIOR_ART.md`); no prior reading located.
- [x] key-rebuild — Verified novel 24-column order with round-trip mechanical replay (`replay.py`), 2,000-permutation control (`z = 16.72`), and 25-shuffle equal-budget fresh solver refit control (`z = 29.40` on LLR5 / `z = 14.23` on held-out LP4).
- [x] retry — Inspected 3x zoom crops of all 28 Polish clerk pencil annotations and ambiguous glyphs on PDF p. 13, confirming 24 of 28 pencil corrections and resolving `vkpcs`, `soran`, `hiacs`, `eincp`, `rhdnu`, and `xpeke`.
- [ ] physical — Remaining 34 bracketed holes require an independent reception or Soviet outgoing copy (AVP RF / TNA HW 12).

## Credit and license

- **Researcher**: Joao Costa (`joaocpst-code`, https://github.com/joaocpst-code), Independent Researcher, with Antigravity (Gemini Neon).
- **Method & corpus provenance**: Frozen Russian Wikipedia corpus (`targets/stomoniakov1921/ru_wiki_corpus.txt.gz`, CC BY-SA 4.0) from `tttzqw` with Gemini 4 Carbon (`targets/stomoniakov1921`).
- **License**: Data and documentation under CC BY 4.0; scripts (`replay.py`, `control.py`) under MIT.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 19 October 1920](https://www.ww1ciphers.com/m/2610). 47% of the words of his text stand without brackets. Our own key on our own transcription gives 47% letter for letter. State kept: no more sure words than ours.
