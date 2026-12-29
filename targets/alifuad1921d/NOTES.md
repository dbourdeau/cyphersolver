# Ankara embassy cipher, July 1921 (Key D, CAW-WBH I.301.8.658/1; catalogue 6913 and 6912)

Status: decoded, not read (partial key recovered: 28 settled groups; 24 of 62 editorial reading words, 38.7%, exact as received, or 19 of 54 pure divider-delimited runs, 35.2%; holes in over half of 6913 and most of 6912; human review: none). Method: **key recovered from ciphertext-only**. Catalogue: **6913** and **6912**.

## Summary

Two Ottoman Turkish diplomatic/military telegrams of early July 1921, intercepted by Polish radio intelligence and preserved in Central Military Archive (CAW-WBH) file I.301.8.658, part 1 (PDF pp. 9, 11, 12; folios 637-639; L. dz. 962/w and 961/w). They use **Key D** of the Ankara government's three-digit letter cipher (digits 1-9 only, digit 0 absent; homophonic substitution over the Ottoman Arabic-script alphabet with explicit word-divider groups), distinct from Keys A (`alifuad1921a`, March-April 1921) and B (`alifuad1921`, February-March 1921).

- **Catalogue 6913** (pp. 11-12, Trebizond no. 434, 5 July 1921, signed `commandant de division de trebizonde seifi`, addressed to `moscouve a ulembassade de turqie tuapsa consulat de turqie`): 313 measured tokens (309 complete three-digit groups on the sheets — 308 cipher groups plus unencrypted serial `434` on p. 12 L21 — 3 partial `19?, 3??, 6?9`, 1 `?`; plus two struck-through groups `~359~`, `~829~`). Decodes with **23 of 50 reading words exact as received (46.0%)** (**18 of 43 pure divider-delimited runs = 41.9%**); reports that the physician (`طبیبی`) of `[Regiment]` Eleven (`اونبر`) of the `[?3rd]` Caucasian Division (`قفقاس فرقهسی`), transferred (`نقل`) to Regiment `[?7]`, went into hiding (`اختفا`) during the regiment's `[movement]` and afterwards (`وبالاخره`) fled (`فرار`) `[to Tuapse]` `[?with family]`, naming `[?Captain]` `[?Doctor]` `Rai[-]k` Efendi's (`افندینك`), and asks that his `[?dispatch]` under `[?guard]` to `T[r]abzon` by the first means of transport (`ایلك واسطه ایله`) be ensured (`تاءمین`) and that wireless (`تلسز ایله`) notice be kindly given (`بیورلمسی`) of by what (`نه`) `[means]` and what (`نه`) `[day]` he was `[dispatched]` from Tuapse (`وتواپسهدن`), closing `نومرو [434]در` ("Number `[434]` it is").
- **Catalogue 6912** (p. 9, Angora no. 12427/2729, 2/3 July 1921, signed `au nom du ministere des finances yeguaz`, addressed to `bureu uguleu de contabilite de lambassade de turqie moscov`): 70 measured tokens (62 complete groups, 5 partial `?68, 8??, 3??, 32?, 8?6`, 3 `?`; announced as 270 groups before 11-minute and 3-minute interference outages). Only **1 of 12 reading words (`سفیر`, Ambassador) is exact as received (8.3%; 1 of 11 pure divider runs = 9.1%)**.
- Both telegrams open with `بطاریه` (*batarya*, "battery"; `[-]بطاریه` with initial dittography on 6912), sent from two different offices (Trabzon Division and Ankara Ministry of Finance), showing that *batarya* is a procedural/key indicator word rather than message content.
- **Catalogue corrections:** Catalogue 6913 lists `nr 484` and `968/w`; the native scan reads `nr 434` (matching `434` on p. 12 L21) and `~960/w~ 961/w`. Both 6912 and 6913 were listed as unidentified cipher/language.

## Counts (strict zero-repair bracket rule, `replay.py`, and pure divider runs)

| reading | document | measured tokens | in key_D (28) | editorial words | holes | strict read share | pure divider runs (exact / total) |
|---|---|---:|---:|---:|---:|---:|---:|
| `reading/6913.md` | 6913 (pp. 11-12) | 313 | 274 | 50 | 27 | 0.4600 | 18 / 43 (0.4186) |
| `reading/6912.md` | 6912 (p. 9) | 70 | 45 | 12 | 11 | 0.0833 | 1 / 11 (0.0909) |
| all | 2 telegrams (3 pages) | 383 | 319 | 62 | 38 | 0.3871 | 19 / 54 (0.3519) |

Why both denominators are shown: `50` in 6913 is `replay.py`'s editorial reading-word denominator (`43` divider-delimited runs plus `7` editorial splits inside runs, of which `5` yield counted words: `الای·` before partial `19?`, `افندینك` after `814`-for-`817` in `راءققافندینك`, two unspaced `نه` prefixes in `نه وا[س]طه` and `نه كو[ن]`, and `نومرو` before unspaced `434`), whereas multi-word damaged stretches such as the 11-group `الایك[-][…]` and 12-group `[...]` count as 1 token each because non-key/illegible groups hide internal word dividers. Single-slip repair counts are excluded from headline shares: under 200 shuffled keys preserving Key D group frequencies (`checks/keyd_counts.json`), one-slip dictionary matching hits a mean of **18.1%** (max 39.5%) of divider runs on 6913 and **21.0%** (max 30.0%) on 6912 by chance (vs 3.0% and 0.7% exact).

## Blind transcription, collation, and search for second copies (`collation.tsv`)

Two fresh blind transcriptions of 6913 (pp. 11-12) and 6912 (p. 9) were made from native unwatermarked WBH scans (`pdfimages -j`), pass 1 on RGB bands and pass 2 on contrast-enhanced red-channel bands, before opening any Key D table or earlier transcription, followed by an independent third blind review pass on p. 11 L1-10 and all of p. 12 (`248/248` underlying numbers agreed). All passes agreed on **371 of 371** active three-digit numbers (`309` in 6913 including unencrypted `434`; `62` in 6912) and excluded **two struck-through groups** on 6913 that the earlier transcription file had left uncancelled: `~359~` on p. 11 L08 (replaced by `339`) and `~829~` on p. 12 L17 (rewritten as `829`, also noted in the 11 Dec internal review, yielding exact `تلسز`, *telsiz*, "wireless").

All 456 pages of CAW I.301.8.658 parts 1, 2 and 3 (140 + 140 + 176 pages) were visually scanned on contact sheets. No second reception, no additional Key D telegram, and no Polish Bureau decipherment of 6912 or 6913 was found anywhere in file 658. The verso of 6912 (p. 10) carries a 4-group pasted Hughes tape scrap `916 284 487 1" ;;;` echoing p. 9 L02 `816 284 482` and red pencil `89`; the verso of 6913 (p. 13) carries red pencil `333`.

## Honest statistical tests and uncounted leads (`checks/test_keyd_results.json`)

- **Provenance and matched-effort `6913`-only control:** Earlier 11 December key recovery pooled `6913` and `6912`, so `6912` is not a blind holdout for the hand-curated table. To test Key D without `6912`, we ran the C++ simulated annealer `homsolve` at matched effort (40 restarts x 1,500,000 iterations) on **`6913` alone** (308 cipher groups, zero `6912` groups) against **10** matched shuffled copies (**10 shuffled copies were run; the pre-registered plan in `RULES.md` §3.2 had specified 20**): real `6913` scored `-2.5988` per character vs shuffle mean `-2.8669`, max `-2.8310` (`0/10` shuffles matching, recovering `18/27` frequent core groups blind on a clean open Ottoman 4-gram model with zero telegram text; `-2.5835` vs max `-2.8188`, `0/10`, on the Key A+B in-domain LM). Applied directly to unseen `6912` (`44/62` complete groups covered), that blind `6913`-only key scored `-2.9613` on the clean open LM, beating **1,996 of 2,000** random-label permutations (`z = 2.63`) and **1,986 of 2,000** fixed-space permutations (`z = 2.16`; **2,000/2,000** and **1,996/2,000** from the Key A+B LM fit).
- **Cross-sheet check of the 8 doubtful items (sheets previously seen in 11 Dec curation):** Because all three sheets (`p. 9`, `p. 11`, `p. 12`) had already been read when the 11 Dec 35-group draft table was curated, the 28 Dec split (`p. 12` vs `p. 11 + p. 9`) is an open-LM cross-sheet consistency check rather than an unseen-sheet test. To avoid inflating `key_D.tsv` with post-hoc or hole-only cells, **all 7 doubtful letter groups (including `923 = ا`, whose 3 occurrences all stand in hole-bearing words immediately after unassigned/damaged groups so zero counted words depend on it) are kept out of `key_D.tsv` (`28` settled `sure` groups)** and documented below as leads for future corpus finds:

| group | lead | count | what speaks for it | what speaks against it |
|---|---|---:|---|---|
| `923` | `ا` (*elif*) | 3 | Fits `ا` across all three sheets (`ت[وا]پسهیه` p. 11, `محفو[ظا]` p. 12, `پا[شا]نك` p. 9) and ranks #2/32 behind `_` in both split directions; Keys A and B also give `ا` a second homophone. | All 3 sites immediately follow an unassigned/damaged group (`429`, `569`, `8??`) in words with holes (0 exact words depend on it), breaking left 4-gram context, and all 3 sheets had been seen in 11 Dec curation. |
| `694` | `ج` (*cim*) | 3 | Fits `ج` between intact core groups in chancery closing `مر[ج]ودر` (*mercudur*, p. 12 L20) and ordinal `او[چ]ن[-][ج]ی` (*üçüncü*, p. 11 L02); not a 1-digit neighbour of any core group. | Its p. 11 site immediately follows intrusive `624`, and its p. 9 site (`L11 pos 1`) sits inside a 7-group corrupted run (LM rank 21/32 on `p. 11 + p. 9`). |
| `429` | `ش` (*şın*) | 3 | Fits `ش` in two distinct words on p. 12: `[ی]وزبا[ش]ی` (*yüzbaşı*, L03) and `ا[شع]ار` (*iş'ar*, L18; rank 3/32 on `p. 12 + p. 9`); not a 1-digit neighbour of `368=س`. | Both p. 12 words carry a second anomaly (`339=ه` for `ی`; `649=ن` for `ع`), and on p. 11 L15 (`ت[وا]پسهیه`) `429` is a 1-digit slip of `459=و`. |
| `327` | `ذ` (*zel*) | 2 | Fits `ذ` (#1/32) in `وم[ذ]كو[-]ر` (*ve mezkûr*, p. 11 L09 before `الایك`), written right beside `328=ك` (`327 328`) with distinct digits; `key_D.tsv` already assigns multiple `32x` codes (`321, 325, 328`), so proximity to `328` does not exclude `327`. | Its second site on p. 12 L16 (`ایدل[د]ی[ك]ن[-][…]`) requires `ك` (Morse-1 slip of `328=ك`), leaving only one genuine `ذ` witness (which also has intrusive `359`). |
| `314` | `ث` (*se*) | 1 | Fits `ث` (#1/32) between intact core letters in `ا[ث]نای` (*esna-yı [hareketinde]*, "during [its movement]", p. 11 L11-12). | Singleton (n=1 across both telegrams; also 1 digit from `214=ا` and `814=ق`), unconfirmable without a second Key D witness. |
| `823` | `چ` (*çim*) | 1 | Fits `چ` (#5/32) in `او[چ]ن[-][ج]ی قفقاس فرقهسی` (*3rd Caucasian Division*, the historical Trabzon formation, p. 11 L02). | Singleton (n=1) inside a heavily damaged word (`823, 624, 694`) and 1 digit from `827=ت` and `829=ز`. |
| `569` | `ظ` (*zı*) | 1 | Fits `ظ` in military escort term `محفو[ظا]` (*mahfuzan*, "under guard", p. 12 L09). | Singleton (n=1), immediately followed by `923` and truncated `منك` in the same divider run. |
| `649` | `ع` (beside `ن`) | 4 / 21 | Native 2x zooms confirm the ink is `649` at three `ع` contexts in 6913 (`م[ع] [ع]اءله` *maa aile* p. 11 L16, `ا[شع]ار` *iş'ar* p. 12 L18) and one weaker site in 6912 (`[?عمومیه]` p. 9 L03), with no other `ع` group attested. | `649` is securely `ن` in 17 places; Keys A and B separate `ن` and `ع`; two sites form one phrase (`مع عائله`) and both sheets share one Polish reception chain (`pol 28`, `kapr. Zieliński`), so table merger vs shared transmission/copying error is undecidable, and Viterbi `{ن, ع}` gains only `+0.755` nats on `p. 11 + p. 9` (rank 18/30). |

## Cause of every hole in 6913 (27 holes in 50 reading words)

Of the 27 holes in `reading/6913.md`, **4** stem solely from unsettled rare letters (`314=ث`, `694=ج`, and twice `649` for `ع`), **2** from two unsettled cells (`569=ظ` + `923=ا`; `429=ش` + `649` for `ع`), **15** from radio/Morse reception slips or missing digits (one of them also containing `923=ا`), **3** from both unsettled rare letters and reception damage, and **3** from neither (encipherer omission/haplography, an unencrypted 3-digit serial number, and a 2-letter closing sign-off):

| # | sheet & line | cipher groups | reading token | category | specific reason |
|---:|---|---|---|---|---|
| 1 | p. 11 L02 | `214 863 823 649 624 694 321` | `او[چ]ن[-][ج]ی` | rare + reception | Unsettled `823=چ` and `694=ج` plus intrusive group `624`. |
| 2 | p. 11 L04 | `214 821 325` | `ا[لا]ی` | reception | 1-digit slip `821` for `921=لا`. |
| 3 | p. 11 L06-07 | `283 326 328 649` | `[ای]كن` | reception | Two non-key corrupted groups (`283`, `326`) before `-كن`. |
| 4 | p. 11 L07-08 | `(19?) 3?? 265 321 339` | `[?یدیه]` | reception | Missing digits on the sheet (`19.` taken as divider `·`, `3..` before `-دیه`). |
| 5 | p. 11 L09 | `863 482 327 328 459 359 965` | `وم[ذ]كو[-]ر` | rare + reception | Unsettled `327=ذ` plus intrusive group `359`. |
| 6 | p. 11 L10-11 | `214 921 321 328 283 6?9 462 837 139 325 339` | `الایك[-][…]` | reception | `283` (Morse-1 of `284=_`), reception gap `6.9`, and non-key `462`, `139` hiding an internal word break. |
| 7 | p. 11 L11-12 | `214 314 649 214 321` | `ا[ث]نای` | unsettled rare letter | Singleton `314` (`ث`). |
| 8 | p. 11 L12-13 | `896 965 328 827 749 265 339` | `حركت[ن]ده` | reception | 1-digit slip `749` for `649=ن`. |
| 9 | p. 11 L15 | `827 429 923 759 368 339 325 837` | `ت[وا]پسهیه` | reception (+ lead) | 1-digit slip `429` for `459=و`, followed by unconfirmed lead `923=ا`. |
| 10 | p. 11 L16 | `482 649` | `م[ع]` | unsettled rare letter | `649` (`ن`) standing where `ع` is expected (*maa*). |
| 11 | p. 11 L16-17 | `649 214 762 263 339` | `[ع]اءله` | unsettled rare letter | `649` (`ن`) standing where `ع` is expected (*aile*). |
| 12 | p. 11 L17-18 | `214 325 827 275 321 328 325` | `ایت[د]یكی` | reception | 1-digit slip `275` for `265=د`. |
| 13 | p. 11 L18-p. 12 L02 | `214 ? 486 562 214 982 829 814 263 659 214 649` | `[...]` | reception | Illegible `.?.` at bottom of p. 11 plus non-key `982`, `659` hiding an internal word break. |
| 14 | p. 12 L02-03 | `339 459 829 562 214 429 321 (818)` | `[ی]وزبا[ش]ی·` | rare + reception | `339=ه` for initial `ی`, unsettled `429=ش`, and `818` for divider `817=_`. |
| 15 | p. 12 L03-04 | `264 814 827 963 964` | `[?دقتور]` | reception | Three non-key groups (`264` Morse-1 of `265=د`, `963`, `964`). |
| 16 | p. 12 L04 | `965 214 762 814 814` | `راء[-]ق` | reception | Second `814` (`ق`) is a 1-digit slip for word divider `817=_` before `افندینك`. |
| 17 | p. 12 L05-06 | `436 975 562 829 863 649 339` | `ط[ر]بزونه` | reception | 1-digit slip `975` for `965=ر`. |
| 18 | p. 12 L08-09 | `482 896 396 863 569 923` | `محفو[ظا]` | unsettled rare + lead | Singleton `569` (`ظ`) plus unconfirmed lead `923` (`ا`). |
| 19 | p. 12 L09 | `482 649 328` | `[…]منك` | neither (omission) | Clean core groups `منك` fused after `محفو[ظا]`, likely encipherer haplography dropping `اعزا` (*[i'za]mının*). |
| 20 | p. 12 L12-13 | `863 214 378 436 339` | `وا[س]طه` | reception | 1-digit slip `378` for `368=س`. |
| 21 | p. 12 L14 | `328 863 149` | `كو[ن]` | reception | 1-digit slip `149` for `649=ن`. |
| 22 | p. 12 L14-15 | `827 896 965 125 328` | `تحر[ی]ك` | reception | 1-digit slip `125` for `325=ی`. |
| 23 | p. 12 L15-16 | `214 321 265 263 165 321 327 649 139` | `ایدل[د]ی[ك]ن[-][…]` | reception | Morse-1 slips `165` (for `265=د`) and `327` (for `328=ك`) plus non-key `139`. |
| 24 | p. 12 L18 | `214 429 649 214 965` | `ا[شع]ار` | unsettled rare letters | Unsettled `429` (`ش`) and `649` (`ن`) standing for `ع`. |
| 25 | p. 12 L19-20 | `482 965 694 863 265 965` | `مر[ج]ودر` | unsettled rare letter | Unsettled `694` (`ج`). |
| 26 | p. 12 L21 | `434 265 965` | `[…]در` | neither (clear numeral) | Unencrypted 3-digit telegram serial `434` embedded en clair before bound copula `-در` (*434-dür*). |
| 27 | p. 12 L22 | `827 965` | `[...]` | neither (abbreviation) | Clean core groups `تر` (*tr*) forming an unexplained two-letter closing abbreviation/sign-off. |

## Transcription doubts

- ~359~ (6913, p. 11 L08 between pos 1 and pos 2) - read: ~359~ (struck through); checked: image, decode, transcription; native 2x zoom shows a double horizontal ink strikethrough cancelling 359 immediately before replacement 339, resolving `[?یدیه]`.
- 214 (6913, p. 11 L10 pos 1) - read: 214; checked: image, decode, transcription; wet ink blot covers the stem of the middle digit, with kapr. Zieliński's characteristic acute 1-tick clearly visible above the blot.
- 6?9 (6913, p. 11 L10 pos 6) - read: 6?9; checked: image, decode, transcription; written `6.9` with a single baseline reception dot between 6 and 9 (matching `19.` and `3..` on p. 11 L07); left partial and unread.
- 429 (6913, p. 11 L15 pos 2) - read: 429; checked: image, decode, transcription; open-topped 4, looped 2, closed-loop 9 are clear in ink; non-key 1-digit slip of `459=و` in `ت[وا]پسهیه` (kept marked).
- 649 (6913, p. 11 L16 pos 3 and pos 5; p. 12 L18 pos 3; 6912, p. 9 L03 pos 4) - read: 649; checked: image, decode, transcription; all four putative `ع` sites show unambiguous single-loop 6, open-topped 4, closed-loop 9 on 2x zoom, confirming the ink reads 649 rather than a misread group; left as `ن` with `[ع]` bracketed in the reading.
- 214 (6913, p. 12 L04 pos 4) - read: 214; checked: image, decode, transcription; middle digit shows an L-angle start of 4 immediately corrected in-place by a bold vertical 1-stroke and high 1-tick before 4 (`214`).
- 975 (6913, p. 12 L06 pos 1) - read: 975; checked: image, decode, transcription; middle digit has a hooked top bar and horizontal stem crossbar matching Zieliński's crossed 7 (`975`, 1-digit slip of `965=ر` in `ط[ر]بزونه`).
- 263 (6913, p. 12 L16 pos 7) - read: 263; checked: image, decode, transcription; first two digits `26` boldly overwritten in-place by the clerk over `86` (`863` -> `263`).
- ~829~ (6913, p. 12 L17 before pos 1) - read: ~829~ (struck through); checked: image, decode, transcription; native 2x zoom shows third digit 7/9 overwritten and whole group cancelled by a horizontal ink strikethrough immediately before clean 829, yielding exact `تلسز` (*telsiz*).
- ?68 / 8?? / 3?? / 32? / 8?6 (6912, p. 9 L02 pos 8, L05 pos 6, L07 pos 5, L11 pos 2, L12 pos 1) - read: partial as written; checked: image, decode, transcription; baseline reception dots (`?68`, `8.6`, `32.`) or faded digits bordering interference gaps on native 2x crops; left unread.

## Remaining gaps

- Unsettled rare Ottoman letters (`ث, ج, چ, ذ, ش, ظ, ع`, plus unattested `ص, ض, غ, ژ`) and candidate second `ا` homophone (`923`) in Key D - blocker: no-key-material; only 370 complete cipher groups survive across the two known Key D telegrams in CAW 658/1-3, leaving fewer than 4 independent contexts per rare letter.
- Radio/Morse reception slips and non-key groups across 6913 (34 of 308 cipher groups outside 28-group Key D, plus plain serial `434`) and 6912 (17 of 62 complete groups outside 28-group Key D) - blocker: needs-physical-access; no second reception survives in CAW 658/1-3, and uncorrupted clear copies exist only in offline archives (ATASE İSH 1167, Ministry of Finance archives, or TNA HW 12).
- Interference outages (`GAP`: 11-minute and 3-minute breaks cutting 6912 from 270 announced groups to 62 complete groups) and partially illegible digits (`19?`, `3??`, `6?9`, `?68`, `8??`, `3??`, `32?`, `8?6`, `?`) - blocker: illegible; never received or incomplete on the unique Polish sheets.
- Unread stretches (`[...]` of 12 groups before `[ی]وزبا[ش]ی·`, `[…]منك`, closing `827 965` in 6913; `[?محاسبهء]`, `[?عمومیه]`, `[?تسویهسی]`, and damaged runs in 6912) - blocker: needs-physical-access; only offline Turkish archival copies or editions can settle them.

## Escalation

- [x] siblings: all 456 pages of CAW I.301.8.658 parts 1-3 were visually inspected on contact sheets; no second reception and no other Key D telegram exists in 658/1-3. Not in DECODE.
- [x] clear-pages: every clear French header, date, serial (`nr 434`, `12427/2729`), office signature (`seifi`, `yeguaz`), Polish docket (`961/w`, `962/w`), interference note, and the pasted verso Hughes scrap on p. 10 is transcribed; no Polish Bureau decipherment exists in 658/1-3.
- [x] known-keys: compared Key D with Keys A (`alifuad1921a`, Mar-Apr 1921) and B (`alifuad1921`, Feb-Mar 1921); each uses an independent three-digit table over digits 1-9 with no digit permutation linking them. No printed key is known (`PRIOR_ART.md`).
- [x] print: searched DECODE (6 queries), DataCite/Zenodo (4 queries), Google Books Atom feed (14 queries), Cyphersolver catalogue and research notes, print index, and web sources in Turkish, English, and Polish (`PRIOR_ART.md`); verified secondary historical parallels via Yunus Yılmaz (2019: Enver Pasha's 27 July 1921 letter in Bardakçı, ed., *Naciyem, Ruhum, Efendim…*, 2016, p. 247, and second-hand ATASE 1167-122-2/3 citation on Captain Raik Efendi fleeing Trabzon to Tuapse) and Topal/TÜBA, with no printed clear text of 6913 or 6912.
- [x] key-rebuild: ran matched-effort C++ `homsolve` (40 restarts x 1.5M iters) on `6913` alone vs 10 matched shuffles (10 run of 20 planned) and transferred the blind `6913`-only fit to unseen `6912` (rand ge=4/2,000 open LM, 0/2,000 in-domain LM); documented all 8 unconfirmed leads (`923`, `694`, `429`, `327`, `314`, `823`, `569`, and `649` for `ع`) outside the 28-group counted key.
- [x] retry: three blind scan passes (RGB, red-channel, and review re-read) settled every digit and confirmed two struck-through groups (`~359~`, `~829~`); strict zero-repair bracket counts verified by `replay.py` alongside pure divider-run counts and controlled against 200 shuffled keys for one-slip false matches.

## Files

- `transcription/6913.txt`, `transcription/6912.txt`: blind-collated transcriptions from native WBH scans; `ciphertext/6913.txt`, `ciphertext/6912.txt`: measured tokens in the cipher body.
- `decryption/6913.txt`, `decryption/6912.txt`: `key_D.tsv` (28 settled groups) applied token by token, unedited.
- `collation.tsv`: sign-by-sign collation of Blind Pass 1 (RGB), Blind Pass 2 (red channel), and prior lab transcription.
- `reading/6913.md`, `reading/6912.md`: aligned Ottoman Reading, Transliteration, Translation, and notes.
- `key_D.tsv`: 28 settled Key D groups with counts, grades, row-specific provenance notes, and mechanically verified examples; `validation.tsv`: every cipher token mapped to folded Arabic.
- `replay.py`: adapter for `docs/_replay.py`; run alone it recounts the readings against `profile.json`.
- `checks/`: pre-scoring decision table, full test/control JSON results, word counts, and edition files.
- `SHA256SUMS`: SHA-256 hashes of the 16 data files (LF endings; `profile.json`, `NOTES.md`, `PRIOR_ART.md`, `replay.py`, `replay.tsv`, `replay.json`, `.gitattributes`, `SHA256SUMS`, `checks/README.md` excluded).

## Credits

- **yrasool** (GitHub `yrasool`, PR #1978, comment of 28 Dec 2026 17:43Z): made an independent blind fit of Key D before our Key D table was posted; **12 of 18** compared groups agree with our settled 28-group Key D table (vs 20,000 shuffles: mean 1.443, max 7, `0/20,000` reaching 12). Because that fit used the same telegrams and a similar Ottoman LM method, it corroborates solver convergence independently of our code rather than testing new ciphertext. (`yrasool` is not yet in root `contributors.json`; noted for maintainer addition.)
- Craig Vander Galien (`vandergalien`): Key D recovery, blind scan transcriptions and collation, matched-effort controls, readings, and translations (AI-assisted).
- Daniel Bourdeau (`bourdeau`): new cipher, catalogue `6913` and `6912` (sweep of CAW-WBH I.301.8.658/1, Dec 2026).
- Language data: UD Ottoman Turkish BOUN treebank (Özateş et al., CC BY-SA 4.0); OpenITI corpus.

## AI disclosure

This work was done with AI models under Craig Vander Galien's direction; he is responsible for it. Early December 2026 scan transcriptions used Google Gemini 4 Neon and OpenAI GPT-6.2 Sol, and initial Key D recovery and readings used Anthropic Claude Fable 5.2, followed by an internal review and source collation on OpenAI Codex (GPT-6.2/6.3 Astra). On 28 December 2026, Google Gemini 4 Neon carried out the two-pass blind native-scan transcriptions, collation, 456-page contact-sheet search, statistical controls, prior-art searches, readings, and target packaging, and Google Gemini 4 Carbon performed an internal adversarial review and blind re-reading. All reviews to date are internal project reviews; no reader of Ottoman Turkish outside the project has checked the readings. Human review: none.
