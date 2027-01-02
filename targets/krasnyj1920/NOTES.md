# Krasnyj · a radio communications report, 11 November 1920

**Read in part.** The report names radio communications, gives a time and lists numbers in pairs, followed by the signature `начрадио Замков`, radio chief Zamkov. The address appears to refer to the Sixteenth Army. The numbers might identify stations, but the surviving words do not establish their function. The dispatch comes from the armistice period of the Polish–Soviet war.

[Manuscript and relay](texts/790/tape.txt) · [Unedited decryption](texts/790/decode.tsv) · [Russian](texts/790/ru.txt) · [English](texts/790/en.txt) · [Word ledger](words.tsv) · [Key](key.json)

## One reception

New cipher with solution. I found no catalogue number. The text and key may be displayed in full. Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, [I.301.8.664/4, PDF pp.127–128](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=127), pencil folios 546–547 (old 477–478 crossed out), L. dz. 790. Platoon 8, Corporal Grajkowski, 11/11 22:50, atmospheric interference. The radio heading reads 5ak a 5ad [?], 01–14, 57 gr, 1111 2300, Krasnyj. I leave the difference between the two times unresolved.

The [Hughes copy on 665/1 p.8](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=8), folio 7, purple 4408, went via Dow. 15 DP, nr 310. The date of forwarding is later. The repeated opening, short groups at the same positions, last three groups, platoon, interference and operator identify the reception. The two impressions supply only one message.

## How to read it

**Read after matching with key from external sources.** The Polish Cipher Bureau's [631/1 p.47](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=47) gives the keyword pattern. Fold й to и in Красный, then enter красныи and the remaining letters in alphabet order. Use column starts 01, 10, 18, 26, 25, 17, 09. The first four columns rise and the last three fall. The [generated row](key.json) is inferred (I). No sheet headed Krasnyj was located in the solved books. The Bureau knew the rule and the two additive numbers, also recorded for another system on [631/1 p.59](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=59). No first break is claimed.

Subtract 164320 on odd groups and 023461 on even ones, modulo one million. Split the result into three pairs. Group 2 gives 125288 − 023461 = 101827, hence рад. The intact fields here give the same pairs with separate subtraction modulo 100. Digitwise subtraction fails. The edition assigns 164 of 171 slots. Two damaged fields cost six slots, and one pair in group 37 falls outside 01–29. Keep the phase across both damaged fields.

The strict count is **30 of 38 estimated words**, with eight holes (78.9%). Nineteen words are numerals and two are тире. Five are радиосвязь, состоянию, ноября, начрадио and Замков, and four are the intact forms час, нр and both conjunctions и, each produced letter for letter by the key and attested in contemporary Polish Cipher Bureau worksheets in CAW I.301.8.655/4: PDF p. 52 (2 December 1920, Pluton nr 8) writes `десять час.` and `нр` before the same serials `три семь ноль` (370), `четыре четыре девять` (449) and `четыре ноль восемь` (408), and PDF p. 87 (21 November 1920) writes `и` joining spelled three-digit serials. The opening `[?Скарадарм]` (`ска рад арм` on 655/4 p. 52; compare `скарадарм` in 657/4 pp. 55–62) stays bracketed because no source expands the prefix `ска-`. Because three of the four sentences still contain holes and nineteen of the thirty words are single digits, the dispatch remains partial. The sequence around the date includes `одрн один ноября две`. The apparent first один needs repair. I leave the final две as written and do not supply missing year digits. The first three-digit number might be 449. The following 470, 370 and 408 appear as spelled digits. No inference about the operational significance of a dash or the following в is counted.

## What supports the reading

The initial transcription of the Hughes relay supplied groups 1–37 for comparing arithmetic, starting phase and packing. The ending was set aside locally. The entire handwritten version was transcribed later. Of the 30 strict words in the manuscript, 18 precede the cut and twelve fall in groups 38–57, namely девять, семь, три, семь, ноль, и, четыре, ноль, восемь, тире, начрадио and замков. A different set of twelve matches the initial relay transcription at identical positions. The reader can reproduce both lists. The ending 435240 105273 176331 reads дио зам ков on both impressions.

The Bureau's Polish translation of an earlier exchange, [655/2 p.51](https://web.archive.org/web/20200703145351id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_2.pdf#page=51), names Zamkow, commander of radio station 39, writing to the Sixteenth Army radio chief. Compare Nowik, p.1171, discussed in [PRIOR_ART.md](PRIOR_ART.md). This corroborates the name, role and network. It leaves personal identity and the November list open.

[compare.py](compare.py) uses fixed settings. The actual head ranks first of 5,104 on the relay prefix and fourth on its damaged ending. It ranks first on the manuscript prefix, ending and whole body. It beats 10,000 random alphabets on each. An internal review also repeated the arithmetic and phase choice for each alternative keyword. The original head remained first on the relay prefix and full manuscript. The manuscript ending is a later check on the same message. No public freeze or registered holdout is claimed.

## Transcription doubts

- 5ad, 98 (pp.127–128) - read: 5ad uncertain and terminal 98, checked: image, decode, transcription. The relay suggests 5al and 88. These fields stay outside the 57 groups.
- Groups 1–3, 15–16, 29 and 46 (pp.127–128) - read: 424438 125288 345332, 346438 285488, 395729 and 115585, checked: image, decode, transcription. All digits match the manuscript cleanly.
- 415341 and 305148 (p.127, groups 23 and 41) - read: 415341 and 305148, checked: image, decode, transcription. The enlarged row supports a 5 in the first and an unbarred 1 in the second. They give нрч and ьзп. The initial readings 413341 and 305748 gave е?ч and ььп.
- 265?78 and 18?971 (p.127, groups 24 and 36) - read: preserve both dots as unknown digits, checked: image, decode, transcription. The second damaged group ends in 1. The relay prints 26578 and 18971. Both fields remain masked.
- 394329 (p.127, group 37) - read: 394329, checked: image, decode, transcription. Both impressions give т?и. The middle pair 00 has no assigned letter.
- Groups 8, 18, 23, 43, 46, 50 and 52 (p.8) - read: both relay passes in the grid, checked: image, decode, transcription. Weak digits and a long group on the tape remain visible. The station text alone supplies the edition.

## Remaining gaps

- Opening address, omitted prepositions and date slip - blocker: too-short. The prefix `ска-` in `[?Скарадарм]` lacks an expansion, and supplied `[?по]`, `[?на]` and `одрн` (`[?один]`) have no second reception.
- Groups 24 and 36–37 - blocker: illegible. The holes occur on the original as well as the shortened relay, and 00 leaves the next word incomplete.
- Final dash and isolated в - blocker: too-short. No continuation or explanatory text fixes the meaning.

## Escalation

- [x] siblings - compared the complete reception and relay, group by group, and searched adjacent volumes for another copy.
- [x] clear-pages - checked the next worksheet and translations in 655 and 632. The worksheet concerns five-digit traffic.
- [x] known-keys - checked 631/1–5 for a named key and compared the Bureau's additive conventions.
- [x] print - searched Russian and Polish literature, including the October Zamkow references.
- [x] key-rebuild - generated every value from the clear word and compared whole, pair and digit subtraction.
- [x] retry - repeated the projection on the enlarged manuscript and both tape readings. The missing digits remain open.

## Checking the edition

From the repository root run `python3 targets/krasnyj1920/replay.py`, `python3 docs/_replay.py krasnyj1920 --check`, `python3 targets/krasnyj1920/compare.py` and `python3 targets/krasnyj1920/ru_validate.py` (also with `--control`). The first verifies SHA-256 after removing CR, the complete projection, clear positions and measured shares. The common replay uses a reversible two-letter representation because its Latin filter drops Cyrillic. It shows doubtful words as gaps across their observed letters. Supplied words without source letters and punctuation affect its word total differently. Use [words.tsv](words.tsv) for the strict count.

The first stream in each tape is the base. All positions start at one. In division.txt a bare word earns credit. A word before an equals sign gives the literal source for a proposal or gap. An underscore represents no source letters. An exclamation point marks punctuation. The reading encloses clear text in ⟨ ⟩ and doubtful, supplied or excluded words in [? ]. Each […] is a minimum one-word gap of unknown extent. The key folds й into и. Punctuation, capitalization and word boundaries are editorial.

For the comparison, take distinct letters in order from Russian words of 4–15 letters occurring at least three times in DVP SSSR II–VI, the Berlin sample and the Stomoniakov Russian corpus. Fold ё, й, ъ and э into е, и, ь and е. Keep other heads of the same length as the indicator. The saved heads let readers repeat the test without the documentary corpus. Sum log(1 + count) for two-, three- and four-letter sequences in the Russian Wikipedia sample, rounding each weight to thousandths. Divide by all projected slots, scoring damaged windows as zero. The whole-text validator separately refits keys to shuffled ciphertext.

## Credit and AI disclosure

OpenAI Codex matched the key and prepared the initial transcription, reading and replay. Two Google Gemini models re-checked the scans, compared the 655/4 worksheets and reviewed this revision. No person has checked the reading. Credit the Polish intercept staff and Cipher Bureau for the records and key material, CAW-WBH and the Internet Archive for access, Grzegorz Nowik for the historical references, Maksym Sniezhko for the related MAJKOP, Zvezda II and Zurnal work, Wikipedia contributors and tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the Rewolucja, NATISK and Karmen contributors for the Russian validator and replay methods.
