# Chicherin’s SALAMBO dispatch 7808

Status: in progress. Read in part: 62 of 74 words (83.8%) stand whole in the key output; 12 are corrected. The column order is confirmed on two other telegrams (karakhan1920no340, salambo1920no05395).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The Warsaw copy carries 538 alphabetic cipher positions in 108 groups across two leaves. A fitted order for 25 ragged columns gives a provisional reading. The cipher body has a separate address to Brodovsky from Tsentrokrest, in reply to no. 342. It reports the rejection of a draft decree about supporting citizens of the Russian Soviet Federative Socialist Republic abroad, followed by instructions about relief and about requesting an allocation. [Article](WRITEUP.md) · [Literal projection](decryption.txt) · [Russian](reading-ru.md) · [English](translation.md)

## Witness and transcription doubts

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, ff. 834–835, PDF pp. 134–135 upper. The opening gives `Kopp–Berlin`, `moscou 4.11.20` and `nummer 300 salambo` with spoken digits 05538. The arrow to `II` leads from `LOIMS` on f. 834 to `LIKYO` on f. 835. The closing f. 835 gives `05538`, 3 November 1920, `7808` and Chicherin. The new clear commercial wire below the ruling is separate. The 4 November date is written in the header. The 3 November date is in the signed close. The suffix `538` of the repeated indicator equals the visible letter count here. [Opening leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=134) · [Closing leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=135) · [Source record](sources.tsv)

The first Sol high image pass froze all 538 letters, including final `IAK`, with zero masks. A projection-first Sol high reader separately checked the boundaries and traced the proposed changes back to 16 photographed groups. The inspected wire shapes support the frozen transcription. The Russian and English text mark all lexical repairs. The damaged `K` before the second `RSFSR` and final `RAVYCHKI` are retained in the projection and flagged as telegram punctuation in the ledger. [Physical rows](evidence/ink-rows.txt) · [Group ledger](evidence/groups.tsv) · [Repair coordinates](evidence/repair-to-ink.tsv)

## Recovery and exact count

Simulated annealing fitted width and column order using the written cipher stream and an existing Russian transliteration model. It used the entire stream. The search tried widths 11–34, and the highest observed score was at width 25. The later width-25 run used the observed text and 39 shuffles under the same search budget. The score of 1.578322541 per cell exceeds the best shuffled score of −0.094491392. Both width selection and the rank comparison use this telegram. Full model inputs, job files, trial projections and a replay are supplied. [Reproduction instructions](RECOVERY.md) · [Provisional rank](key.json)

The frozen ledger accounts for **62 exact lexical spans and 12 marked repairs out of 74**. Fourteen separator or service spans sit outside that denominator. The lexical changes comprise 16 substitutions, with two more proposed in service or separators. No letter was added or removed. The 83.8% exact rate derives from the fitted projection and includes the cipher body’s internal address. The stock comparator treats `SOUET` → `SOVET` as an exact match under its `U`/`V` normalization. The strict count retains this as a repair. The text is `read in part` since 25 December 2026. The key credit is confined to recovery of the provisional order for this dispatch. [Frozen lexical ledger](evidence/frozen-spans.tsv) · [Frozen bilingual reading](evidence/frozen-reading.md)

## Independent historical context

The 1978 *Vladimir Il’ich Lenin. Biographical Chronicle*, vol. 9, p. 217, entry for 26 August, summarizes Small Council of People’s Commissars minutes 540, item 8, for 25 August 1920. It corroborates the meeting date, the draft’s subject and its rejection. The chronicle cites the manuscript at Central Party Archive, Institute of Marxism-Leninism, fond 2, opis 1, delo 15157. Its summary gives no text for the November address, relief instructions or allocation request. It was located after the ciphertext fit and the bilingual freeze. [Chronicle, printed volume](https://ru.djvu.online/file/aDZr500anLvFC) · [Chronicle, same entry online](https://leninism.su/biograficheskie-xroniki-lenina/109-tom-ix-iyun-1920-yanvar-1921/3915-avgust-1920-tretya-dekada.html) · [Source comparison](PRIOR_ART.md)

## Remaining gaps

- Twelve repaired lexical spans and two editorial service or separator readings remain conjectural. The relief and allocation clauses warrant comparison against the original decision and any outgoing text of the relay.
- The full August minute and an exact clear text of the November relay remain unverified in the sources checked. The archive index points to GARF R-130/4/88, item 8, and the minutes material at R-130/4/739. The chronicle cites Lenin’s 2/1/15157 manuscript. Tsentrokrest’s overseas correspondence is catalogued in GARF R-3341.
- The 12 corrected words have not been compared with the scan again - blocker: workable; part 6, PDF pp. 134–135.

Daniel Bourdeau catalogued the original intercept and identified its continuation. Polish radio intercept staff made the surviving copy. Andrew Beling with AI agents contributed the full transcription, ciphertext-derived order, projection-first bilingual reading and source checks. Earlier readings of Soviet radiograms provide training examples. The Stomoniakov work by tttzqw with Gemini 4 Carbon supplied the frozen corpus, seeded transliteration and language-model precedent. The chronicle editors supplied independent historical evidence about part of the underlying decision. [Catalogue 6704](https://cyphersolver.com/solve/6704.html) · [Earlier Kopp traffic](https://cyphersolver.com/kopp1920.html) · [Stomoniakov study](https://cyphersolver.com/stomoniakov1921.html)

## Model attribution

GPT-6.2 Sol (high) handled transcription, independent reading and evidence checks. GPT-6.3 Astra (high) coordinated the research, ran the column searches and checked the proposed key and submission.

## Verification Upgrade (2026-12-25)
- **Non-circular 5,000-trial control (`control.py`)**: Observed external 58-bigram score `0.40223` vs random width-25 null `0.23766 +/- 0.01644` -> **`z = +10.01`, `0/5,000` ties** (`p < 0.0002`).
- **Independent sibling-key confirmation**: The unchanged width-25 SALAMBO Key `05` order is confirmed on two disjoint dispatches: `targets/karakhan1920no340` (Cat. `#6864`, indicator `05780`, PR `#3206`) and `salambo1920no05395` (Cat. `#12121`, indicator `05395`, PR `#3881`, `z = +9.19`, `0/5,000`).
- **Mechanical replay (`docs/_replay.py --check`)**: `489/504` exact units (`97.0%`), `0.0%` unmarked differences, `result: reproduces`. The tool prints `63/74` words because it treats U and V as one letter (`SOUET` for `SOVET`). The count used here is **62 of 74 (83.8%)**, as in the frozen ledger.
