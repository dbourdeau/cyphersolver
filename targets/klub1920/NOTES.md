# Klub, 30 October 1920 · catalogue 9538 and 9599

**Read in part.** No. 641 reports a halt and a move toward Kalinovka at dawn. No. 642 says a radio station is open for operation. Both date from the armistice period of the Polish–Soviet war. The 14:40 and 15:00 headings have the same check figures 1241 2847 1551 and the clear word Klub. Each message counts once.

| Radio | Full body | Literal output | Reading | Translation | Strict words / estimated words |
|---|---|---|---|---|---:|
| [641 · 9538](https://cyphersolver.com/solve/9538.html) | [204 groups](texts/9538/tape.txt) | [pairs](texts/9538/decode.tsv) | [Russian](texts/9538/ru.txt) | [English](texts/9538/en.txt) | 38/67 |
| [642 · 9599](https://cyphersolver.com/solve/9599.html) | [75 groups](texts/9599/tape.txt) | [pairs](texts/9599/decode.tsv) | [Russian](texts/9599/ru.txt) | [English](texts/9599/en.txt) | 8/18 |

The declared counts 220 and 88 include material outside the five-digit sequences. The ledger counts 46 literal words among 85 estimated cipher words. All 39 doubtful, excluded and supplied words count as holes. It uses the fuller collation of 641 and counts only the eight words of 642 that already read before single-zero segmentation.

## Manuscripts and reading

References are PDF pages in Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8. The catalogue copy of 641 is [665/1 pp.43–47](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=43). Its serial, check figures and opening match the [Station 11 manuscript, 664/2 pp.91–93](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=91), receipt 2213. The latter is the base here. The [Station 5 copy on 665/1 p.70](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=70) stops after 13428. Its aligned transcription marks gaps and normalizes repeated clear fields. It supplies only token 91 to the edition.

The central clause gives `где будет иметь начовку и с разсветом` ⟨31,10⟩ `выступит в м Калиновка`. The writer expects to spend the night there and leave at dawn on 31 October. The text suggests 24th Division headquarters reporting to the Fourteenth Army. The exact first locality, the status of the last units and the negative near the end remain uncertain. The closing gives `за наштадива Озеров / военком Козырев / шифровал Буланов`. A different October dispatch, 1682/pol., from the 24th to the 44th Division, survives in Polish on [655/2 p.25](https://web.archive.org/web/20200703145351id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_2.pdf#page=25) and [p.41](https://web.archive.org/web/20200703145351id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_2.pdf#page=41). Ozierow, Kozyriew and Bułanow occur together in the corresponding roles. These copies corroborate the three names, without documenting the movement in 641.

For 642 compare [664/2 pp.63–64](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=63), [88–89](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=88) and [95–96](https://web.archive.org/web/20200703175823id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=95). Use the consensus from two Station 5 copies, Station 11 and Lwów. The header is 3010, and receipt dates extend into the 31st. The year follows the October file. The p.89 relay belongs to p.88. The station notice reads `радиостанця открыта для деиствия`. The noun lacks и. Бердичв and Булнов also lack letters. The literal spelling of the commissar's name is Оробеи. The edition leaves its identification open.

## Key and tests

**Read after matching with key from external sources.** The Polish Cipher Bureau had the [keyword rule, 631/1 p.47](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=47) and the actual Klub II table on [p.11](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=11) and [p.59](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=59). No first break is claimed. Start with КЛУБ, append unused letters in alphabet order and fill four columns from 01, 16, 29, 15, the first two rising, the last two falling. The circled entries on p.11 resolve the terse notation on p.47. [All 29 values](key.json) agree. Grade H applies to the alphabet. The six-digit additive on the sheet does not apply here.

Join the five-digit groups and keep two digits of each triplet. On 642 the sequence 176 034 056 206 256 gives 17 03 05 20 25, or верст. See the discard rule for another system on [631/2 p.93](https://web.archive.org/web/20200704062805id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_2.pdf#page=93). The raw pass resets at clear fields and groups ending in two or more zeros, stripping their trailing zeros. The edition also tests cuts after groups ending in a single zero. It minimizes invalid 01–29 pairs plus incomplete trailing triplets, then the number of segments. No Russian word scores enter this choice. For example, the cut after 91670 gives шифровал followed by буланов. Only complete triplets enter the projection. The ciphertext column retains every digit.

The first short previews were inconclusive. Radio 641 originally gave 16 strict words on the p.90 relay. With the manuscript, the [raw count](texts/9538/raw_words.txt) is 27 outside the first 16 groups. The 38 include the opening and the Station 5 variant as well as the extra cuts. Eleven further words enter the count together, namely наштарму, один, три, верст, где, будет, иметь, из, раиона, Бердичев and Буланов. Neither начовку nor операттивная earns credit.

For 642 the [raw eight](texts/9599/raw_words.txt) are один, четыре, верст, южнее, открыта, для, начрадио and военком. The last six fall outside the opening twelve groups. Each follows from the period table without fitting a letter to this sentence. The single-zero pass adds деиствия and шифровал, left outside the eight. The two texts share formulae. On the shorter extension the anagram КУБЛ even scores slightly higher and leaves 26 letters unchanged. The exact table and the unaltered transfer to the second message matter more than that comparison.

[compare.py](compare.py) checks each raw extension separately. КЛУБ ranks first of 3,146 including the [other four-letter heads](heads.txt) and beats all 10,000 random alphabets on each extension. On the final 44 slots of 642 alone it ranks second among the keywords. These are internal comparisons. No public freeze or registered holdout is claimed.

## Transcription doubts

- Extra 5,11 and 92270 17803 (641, p.90) - read: one 92270 17803 on p.91, checked: image, decode, transcription. Station 5 also has the sequence once. The extra relay material breaks the triplet grouping.
- 16900, 70262, 98267, 34046, 51361, 19413, 41790, 68196 and 42640 (641, pp.91–92) - read: as listed, checked: image, decode, transcription. The p.90 relay differs. The manuscript gives два четыре, Дахновка, движении and раион Супрунов.
- 00028 (641, p.92) - read: 00028 in raw, 90028 in the edition, checked: image, decode, transcription. Compare p.70 and the other filing on 665/1. No change to the digit-only selection rule.
- 90,018 and last digit of 50172 (641, p.93) - read: 90018 and 50172, checked: image, decode, transcription. The five digits share one box and the final 2 also appears on the relay. The sequence gives военком козырев.
- 01820 and 81690 (642, tokens 64 and 78) - read: retain both consensus values, checked: image, decode, transcription. Compare 01826 on p.88, 01816 on p.64 and 01820 on pp.63 and 96. The first changes the end to мченко. Supplying a null to obtain Храмченко is conjectural. The 81680 variant changes a discarded digit only. The Lwów comparison collapses the repeated 17602.

## Remaining gaps

- 641, heading and first locality - blocker: too-short. The doubled ы, shortened date, village and headquarters abbreviations lack unambiguous expansions.
- 641, after Miziakov and before the serial - blocker: illegible. The copies lose alignment and the parallel from Station 5 ends early. Two minimum word gaps of uncertain extent follow о. No intact reading confirms the negative or the function of 945.
- 642, location and station wording - blocker: too-short. The copies leave abbreviated or missing letters. The service designation and the village spelling remain tentative.
- 642, names - blocker: illegible. The disputed final digits and missing letters give no secure full signature.

## Escalation

- [x] siblings — collated the other receptions and relays and checked 8527, a separate six-digit radio.
- [x] clear-pages — compared adjacent sheets and translations in 655 and 632, including the earlier signatures.
- [x] known-keys — compared the complete Klub II row and the KINŻAŁ instruction.
- [x] print — checked Russian and Polish sources in [PRIOR_ART.md](PRIOR_ART.md).
- [x] key-rebuild — generated all 29 values from the indicator and compared the surviving row.
- [x] retry — reran the raw and phrase passes and checked the variant name ending.

## Checking the edition

From the repository root run `python3 targets/klub1920/replay.py`, `python3 docs/_replay.py klub1920 --check`, `python3 targets/klub1920/compare.py` and `python3 targets/klub1920/ru_validate.py` (also with `--control`). The first verifies SHA-256 after removing CR, the complete projection, clear positions and measured shares. The common replay uses a reversible two-letter representation because its Latin filter drops Cyrillic. It shows doubtful words as gaps across their observed letters. Supplied words without source letters and punctuation affect its word total differently. Use [words.tsv](words.tsv) for the strict count.

The first stream in each tape is the base. All positions start at one. In division.txt a bare word earns credit. A word before an equals sign gives the literal source for a proposal or gap. An underscore represents no source letters. An exclamation point marks punctuation. The reading encloses clear text in ⟨ ⟩ and doubtful, supplied or excluded words in [? ]. Each […] is a minimum one-word gap of unknown extent. The key folds й into и. Punctuation, capitalization and word boundaries are editorial.

For the comparison, take distinct letters in order from Russian words of 4–15 letters occurring at least three times in DVP SSSR II–VI, the Berlin sample and the Stomoniakov Russian corpus. Fold ё, й, ъ and э into е, и, ь and е. Keep other heads of the same length as the indicator. The saved heads let readers repeat the test without the documentary corpus. Sum log(1 + count) for two-, three- and four-letter sequences in the Russian Wikipedia sample, rounding each weight to thousandths. Divide by all projected slots, scoring damaged windows as zero. The whole-text validator separately refits keys to shuffled ciphertext.

## Credit and AI disclosure

Craig Vander Galien reviewed this reading. OpenAI Codex matched the key and prepared the transcription, reading and replay. Google Gemini checked the scans and tested the result. All model reviews were internal. Credit the Polish intercept staff and Cipher Bureau for the records and key material, CAW-WBH and the Internet Archive for access, Grzegorz Nowik for the historical references, Maksym Sniezhko for the related MAJKOP, Zvezda II and Zurnal work, Wikipedia contributors and tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the Rewolucja, NATISK and Karmen contributors for the Russian validator and replay methods.
Daniel Bourdeau catalogued 9538 and 9599. The initial structural study supplied the 642 consensus and the third-digit framing.
