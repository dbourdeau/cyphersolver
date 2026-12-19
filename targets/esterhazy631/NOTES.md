# Esterházy papers, box 631: 12-line German numerical cipher of 1744 (Slovak National Archives; catalogue 5302)

Status: Attempted, open (not deciphered). Only a 12-line paragraph (187 tokens, 121 distinct, values 2-998) of the 4-page 1744 German letter is published online, and no matching 1744 key survives on DECODE, HCPortal, or the 2026 HHCS/HCKC datasets. All blockers are listed under Remaining gaps.

## Source & Provenance

- **Archive & Shelfmark:** Slovenský národný archív (Slovak National Archives, SNA), Bratislava, fond *Esterházi - čeklíska vetva* (Cseklész / Bernolákovo branch), box no. 631 (sole cipher letter, 4 pages, 1744, German).
- **Published Facsimile:** Eugen Antal and Pavol Marák, "Automated Transcription of Historical Encrypted Manuscripts," *Tatra Mountains Mathematical Publications* 82(2) (2022), pp. 65-86, Figure 7 (p. 73 / PDF p. 9).
  - Source PDF URL: `https://www.sav.sk/journals/uploads/0210163306_10-2478-tmmp-2022-0019_Opt.pdf`
  - Source PDF size & hash: `4,275,865` bytes, 22 pages, SHA-256 `0f6a04876aec353346466fbba5f4c5b78b4707465e4a10faac0c036ec0f586e1` (logged in `frames.tsv`).
  - Native Figure 7 XObject: `tatra_p09_x00.jpg` (`998 x 498` px, CMYK JPEG, `370,959` bytes).
- **Historical & Archival Context (2022-2026 Literature Check):** During the War of the Austrian Succession (1744), Count Nicolaus (Miklós) Esterházy (1711-1764) served as Empress Maria Theresa's envoy in Dresden. Antal et al. (*HistoCrypt 2023*, §2.1, doi:10.3384/ecp195689) report four boxes of cipher material in this fond: box 631 (this single 4-page 1744 German letter), box 634 (41 documents of 1756-1757 Kaunitz-Esterházy correspondence), box 635 (1741/1744 concepts with short enciphered passages under clear text, of which a 23-code interlinear German passage is reproduced in *Tatra* 2022 Figure 6, PDF p. 8), and box 636 (`targets/esterhazy1744`, catalogue 344: six 1744 letters, five French and one German, with no plaintext). Antal, Mírka, & Kováč, "Development of obfuscation techniques in Vienna during the early modern era" (*Cryptologia* 50(3), 191-221, online May 2025 / print 2026, doi:10.1080/01611194.2025.2457096) surveys ~480 HHStA Vienna Cipher Office keys and 37 cipher instructions (nulls, annullants, and false dot separators) alongside 16 Seven Years' War documents in SNA box 634. Three 2026 publications/datasets were also checked: Antal, Marák, & Mikuš, *HHCS* (*IEEE Access* 14, Jan 2026, doi:10.1109/ACCESS.2026.3654267), Antal, Šebeňa, Mikuš, Marák, & Chrappa, *HCKC* (*IEEE Access* 2026, doi:10.1109/ACCESS.2026.3725489), and Antal, Zajac, Desenclos, & Pierrot, "HCPortal: Ten Years of Development" (*HistoCrypt 2026*). Probing `https://builder.hcportal.eu/datasets` (`HTTP 200`, 16 datasets) confirmed `hhcs_digits_seg` hosts 41 whole `4160x6240` images from SNA *Esterházi - čeklíska vetva* (`IMG_1396` to `IMG_3989`, un-underlined 1756-57 box 634 correspondence) with no box 631 full-folio scan or matching 1744 key exposed.
- **Slug Disambiguation:** Because `targets/esterhazy1744` already holds SNA box 636 (catalogue 344), this target uses `esterhazy631`.

## Transcription & Paleographic Audit

- `transcription.txt` records all 12 lines (`187` dot-separated numeric tokens, `121` distinct, IC `0.0063`, values `2..998`, zero 4-digit groups, zero clear-text words; verified with `docs/_check_profile.py --measure --digits`).
- Dual independent visual passes (Pass A top-to-bottom, Pass B bottom-to-top) agreed on `177/187` tokens (`94.65%`). All 10 inter-pass discrepancies were settled on 16x raw + CIELAB ink-separation plates against `0..9` exemplars from the same scribe; a pre-PR centered 16x re-audit corrected `L03 g02` from `795` to `495` (matching `L01 g05` `495`) and verified `L03 g11`, `L04 g02`, `L05 g02`, `L07 g01`, and `L12 g01`.
- Both left and right margins are intact across all 12 lines (zero clipped digits); Line 12 terminates cleanly after 7 groups (`814. 39. 427. 518. 743. 689. 380.`).
- Horizontal underlining is confirmed as recto foreground ink (not verso bleed-through): 3-digit groups are underlined individually or in 2-4 group spans, whereas 1-digit and most 2-digit groups (`7, 8, 3, 5, 23, 9, 2, 6, 39, 8`) are un-underlined (with the lone exception of `33` on Line 2 inside `419. 33. 308.`).

## Structural Diagnostics, Null-Digit Projections & Sibling Comparisons

Pre-registered 75/25 split (Lines 1-9 Training, `N=148`; Lines 10-12 Quarantined Holdout) was stamped via DigiCert RFC 3161 (`Dec 16 14:15:39 2026 GMT`, SHA-256 `0823b8da19b8e7fbd316e1a4cbc3b68e2369f99818b24056492cfc40b09f05da`). Full 12-line metrics from `reproduce_controls.py --full` (`restarts=4, iters=3000`, `n_shuf=20`, strictly leave-one-out order-3 German LM for synthetic controls):

| Stream / Projection | N | V | N/V | IC | Real DE Score | Shuffled Mean | z vs Shuffled | LOO Matched Controls (>=80%) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `raw` (full 12 lines) | 187 | 121 | 1.545 | 0.0063 | -2.771 | -2.690 | -1.22 | 0/20 (mean 0.102) |
| `underlined` (echoes stripped) | 171 | 112 | 1.527 | 0.0069 | -2.524 | -2.645 | +1.58 | 0/20 (mean 0.090) |
| `P_drop_first` (`d2d3`) | 170 | 69 | 2.464 | 0.0191 | -2.408 | -2.461 | +0.68 | 0/20 (mean 0.134) |
| `P_drop_last` (`d1d2`) | 170 | 67 | 2.537 | 0.0157 | -2.520 | -2.549 | +0.40 | 0/20 (mean 0.117) |
| `cont_2digit` | 262 | 83 | 3.157 | 0.0134 | -2.611 | -2.768 | +1.83 | 0/20 (mean 0.113) |
| `d1_3digit` | 170 | 9 | 18.889 | 0.1284 | -2.667 | -2.614 | -1.01 | 0/20 (mean 0.196) |

- **Preceding-Digit Echo Observation (`echo_single_digits`, post hoc):** Formulated post hoc during structural inspection, all `14/14` un-underlined single-digit tokens in Figure 7 repeat a digit `{d1, d2, d3}` of the immediately preceding 3-digit token (`397->7, 308->8, 308->3, 471->7, 256->5, 419->9, 308->8, 822->2, 297->2, 236->6, 973->3, 477->7, 996->9, 980->8`; `p < 0.001`, exact binomial `p = 1.152e-08` against `p0 = 0.271`), and `8/14` match the exact final digit `d3` (`p < 0.001`, exact `p = 1.721e-05` against `p0 = 0.10`). This holds regardless of `L03 g05` (`471` vs initial `441`, `14/14` vs `13/14`, both `p < 0.001`), and suggests the un-underlined single digits may function as echo nulls or modifiers skipped when underlining the 3-digit lookup groups (consistent with Viennese null/obfuscation practice, Antal, Mírka, & Kováč 2025/2026). Even after stripping all un-underlined tokens (`underlined` stream, `N=171, V=112`), SA scores at shuffle baseline (`z = +1.58`, `0/20` LOO recovery). All 6 tested projections (`raw`, `underlined`, `P_drop_first`, `P_drop_last`, `cont_2digit`, `d1_3digit`) remain non-significant (`z = -1.22` to `+1.83`, with `shuffled_de_max` beating `real_de` on `P_drop_last` at `z = +0.40`).

- **Repeated 4-gram:** `308. 8. 651. 217.` repeats identically on Line 2 (`419. 33. 308. 8. 651. 217.`) and Line 4 (`419. 9. 308. 8. 651. 217.`), demonstrating that un-underlined single-digit tokens such as `8` can occur inside recurring multi-token phrases.
- **Two-Tier Core & Periodic Tests:** Masking singletons (`core_N=106, core_V=40`) yields `real_de=-2.228` vs `shuffled_mean=-2.270` (`z=+0.72`). Periodic mod 26 shifts across `p=2..16` peak at `-3.177` (noise). Secondary French and Latin LMs also score at baseline (`-2.88` to `-3.13`).
- **Cross-Box 635 Comparison (*Tatra* 2022 Fig. 6, PDF p. 8):** Sibling SNA box 635 (1741/1744) has a published 23-code interlinear German passage (`tatra_p08_x02_fig6` in `frames.tsv`, 22 distinct codes, values `25..1178`, with clear text `"... das schlimmste hiebey ist mir daß 1178. 275. 25 ... / ... das gemüth des Königs ist wie ich öffters ..."` and interlinear glosses including `188` = *auch*, `198` = *den*, `659` = *von*, `912` = *und*, `791` = *übel*, `631` = *worden*, `58` x2). Against Box 631 Fig. 7, Box 635 shares only `1` value (`631`, hypergeometric `p=0.9353` over pop=1000, `p=0.7485` over pop=2000), uses 4-digit codes (`1178`), leaves 3-digit codes un-underlined, and its high-frequency German word codes (`58, 188, 198, 659, 858, 912, 920, 977`) are absent from Box 631: different key table.
- **Cross-Box 636 Comparison (`targets/esterhazy1744`):** Against the published French Moscow letter of box 636 (176 tokens, 157 distinct, values `7-1737` and `3018-3297`), box 631 shares `14` distinct values on full 12 lines (`p=0.09013` over pop=1000, `p=0.08627` over pop=2000, `0` shared contiguous bigrams) and has zero 4-digit groups (`max=998` vs `3297`): different key table.
- **Statistical Honesty & Power:** Pure 2-opt swap monoalphabetic (`K<=26`) LOO controls at identical effort (`restarts=4, iters=3000`) recover `19/20 (95%, mean 0.951)`, proving strong solver power on compact 1-to-1 substitution. However, `raw` (`V=121`) and `P_drop_first`/`P_drop_last` (`V=69`/`67`) already exceed 1-to-1 alphabet cardinality, real streams score at shuffle baseline, and cardinality-matched LOO controls recover `0/20`: high-cardinality homophonic substitution and ~1,000-element 18th-century nomenclator systems are **underdetermined at 12 lines (`N=187, V=121`)** without the physical SNA *Esterházi - čeklíska vetva* cipher key or longer co-keyed dispatches from box 631/634/636.

## Remaining gaps

- full 4-page 1744 German cipher letter in SNA box 631 (only 12 lines / 187 tokens shown in print) - blocker: needs-physical-access; order full-folio scans of fond Esterházi - čeklíska vetva, box 631 from the Slovenský národný archív, Drotárska cesta 42, Bratislava
- 1744 3-digit (<=999) Habsburg/Esterházy German nomenclator key - blocker: no-key-material; no matching 1744 key is digitized on DECODE, HCPortal, or HCKC; candidates include HHStA R1562 (1743 German, <1000) and the 3-digit Maria Theresa-Esterházy key in the ÖStA cited for the 31 July 1744 Dorotheum letter

## Transcription doubts

- 397 (L01 g02) - read: 397; checked: image, transcription; centered 16x LAB plate shows wavy top + single downstroke matching scribe 7 exemplar (Pass A 394, Pass B 397).
- 495 (L03 g02) - read: 495; checked: image, transcription; centered 16x LAB plate shows sharp triangular angle, horizontal crossbar, and crossing stem of 4 matching L01 g05 495 (corrected from initial 795).
- 471 (L03 g05) - read: 471; checked: image, transcription; centered 16x LAB plate shows triangular 4, wavy-top 7 middle digit (matching L07 707 and L09 477), and vertical 1 (corrected from initial 441).
- 753 (L03 g11) - read: 753 (or 453); checked: image, transcription; centered 16x LAB plate shows wavy top bar with slight left hook, closer to 7 than crossbar 4, kept as 753 with 453 noted.
- 766 (L04 g02) - read: 766; checked: image, transcription; centered 16x LAB plate shows wavy top bar and single curved downstroke matching 7 exemplar.
- 321 (L05 g02) - read: 321; checked: image, transcription; centered 16x LAB plate shows double-looped 3 matching adjacent 369 (Pass A 321, Pass B 221).
- 552 (L06 g03) - read: 552; checked: image, transcription; centered 16x LAB plate shows open-top 5 matching first digit 5 (Pass A 552, Pass B 562).
- 216 (L07 g01) - read: 216; checked: image, transcription; centered 16x LAB plate shows tall open upper stem curving into single bottom loop (6), matching L04 g08 216.
- 707, 407, 697 (L07 g08, L07 g09, L07 g15, L08 g03, L08 g05) - read: 707, 407, 697; checked: image, transcription; 16x LAB plate confirms final wavy-top 7 without crossbar vs triangular crossbar 4.
- 477 (L09 g10) - read: 477; checked: image, transcription; centered 16x LAB plate shows triangular 4 followed by two wavy-top 7s, matching L08 g06 477.
- 497 (L11 g09) - read: 497; checked: image, transcription; 16x LAB plate shows triangular 4, loop 9, and wavy-top 7.
- 814 (L12 g01) - read: 814; checked: image, transcription; centered 16x LAB plate shows 8 darkened by left-margin ink smudge followed by clear 1 and triangular crossbar 4.

## Escalation

- [x] siblings: checked SNA Esterházi - čeklíska vetva boxes 634 (1756-57 Kaunitz), 635 (Tatra 2022 fig. 6 interlinear German passage, 1 shared code 631, p=0.9353, reaches 1178), and 636 (targets/esterhazy1744, 1744 Moscow letter, 14 shared codes, p=0.09013, reaches 3297)
- [n/a] clear-pages: Antal & Marák (2022) and Antal et al. (2023) report no contemporary plaintext for box 631; Figure 7 contains zero clear-text words
- [x] known-keys: checked 1740-1746 HHStA/Prussian DECODE keys documented in targets/esterhazy1744 (R1562, R1574, R1593-R1598, R1601, R1644, R1691, R4366, R4367) and 2026 HCKC/HCPortal; none digitized fits box 631
- [x] print: searched Tatra 2022, HistoCrypt 2020-2026, Cryptologia 2022-2026, IEEE Access 2026 (HHCS, HCKC), DECODE, HCPortal, and builder.hcportal.eu/datasets; no reading of box 631 found
- [n/a] key-rebuild: zero tokens deciphered and 0/20 cardinality-matched LOO controls recover at N=187, V=121
- [n/a] retry: no reading to retry
