# Konsul wtoroj · Crimea, 19 and 26 April 1921

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part.** On 19 April a report from the 3rd Kazan Rifle Division describes a regiment concentrating and lists unit positions. It names Dzhankoy, a regimental school, Neumann and the divisional chief of staff, Sergeyev. The 26 April heading names the Kazan division and Feodosiya. After its first stop the narrative and signature are **decoded, not read**. Neither a report of no change nor any name in that signature is secure.

| Dispatch | Intercept | Literal decryption | Reading | Translation |
|---|---|---|---|---|
| A · 19 April | [641](texts/A/tape.txt) | [By group](texts/A/decode.tsv) | [Russian](texts/A/ru.txt) | [English](texts/A/en.txt) |
| B · 26 April | [28](texts/B/tape.txt) | [By group](texts/B/decode.tsv) | [Russian](texts/B/ru.txt) | [English](texts/B/en.txt) |

## The intercepts

Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, [I.301.8.664/5, PDF pp.66–82](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=66). The cover says Konsul II. Page 69 is an unrelated four-digit telegram. The notes on pp.71 and 73 and marks on p.74 show that staff handled the traffic. No translation appears here. Both reports appear uncatalogued. The key and texts may be displayed in full.

**A.** [Lwów station copy, pp.80–82](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=80), fols.639–641, 4as a 4oq, 19/4 09.30, no.641. The [Hughes relay, pp.77–79](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=77), fols.636–638, no.1875, copies the same reception. The heading gives 055gr. There are 150 fields, 149 complete after supplying the clipped last digit of group 27. The typed pages end at groups 14, 120 and 150. The tape changes page after 61.

**B.** [Platoon IV, pp.67–68](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=67), fols.626–627, 2 ua de raf, no.28, 26/4 0850. Receipts 489/rw at 08.24 and 490/rw at 09.02 preserve different stretches. The carbons on pp.70 and 72 and the relays on pp.75–76 and 74 add no receptions. The heading announces 71 groups. The alignment gives 72 slots with 62 complete groups. Interference obscures the true length. Use p.68 through slot 42, mask the conflicting digit at 43, use p.67 for 44–57, p.68 for 58–60 and p.67 for 61–72. The last three groups occur on both sheets. Slot numbers refer to this alignment. Each witness in the grid also has its own consecutive numbering.

## How the key was obtained

**Read after matching with key from external sources.** The Bureau recorded the second additive 188797 / 334255 under Море in [631/3 pp.48–49](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=48), [70](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=70) and [77](https://web.archive.org/web/20200703141720id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_3.pdf#page=77). Those offsets fit the two clusters of six-digit groups in A. The alphabet filed there fails. The keyword **КОМАНДИР** is a reconstruction. No earlier translation was found in 5,089 screened pages or in print. Because the Bureau held the rule and the additive, whether it read these wires is unknown. See [prior art](PRIOR_ART.md).

Subtract each candidate from the entire group modulo one million, preserving borrow across pair boundaries. Split the six-digit answer into pairs. Prefer the setting that gives more pairs in 01–29, breaking ties toward 188797. Mask an incomplete group or one with fewer than two valid pairs. Otherwise mark just the invalid pair. This local choice accommodates repetitions and damage. In A it leaves 421 letters from 447 positions in complete groups. A shortcut using only the middle digits changes four decisions.

A free substitution fit to A by simulated annealing agreed with 26 of the 29 cells of the [key](key.json). The Bureau’s [631/1 p.47](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=47) gives four starts for width eight and [p.80](https://web.archive.org/web/20200703182148id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_631_1.pdf#page=80) gives all eight. Write КОМАНДИР followed by unused letters in the stated alphabet, row by row. Number the columns from 01, 08, 15, 22, 29, 21, 14, 07, increasing down the first four and decreasing down the last four. The reconstruction gives 19 ц, 24 ф and 27 х in place of the three competing assignments. Grade I throughout. The clear label КОНСУЛ with earlier settings had failed in a preliminary screen of both relays.

## What can be checked

On [p.68](https://web.archive.org/web/20200704063054id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_5.pdf#page=68), simple alternation starting with 188797 puts 116 of the first 117 pairs in range. Groups 32–34 give `576563 399600 476856 → фео|дос|ияк`. The last к begins карта. In particular 576563 − 334255 = 242308. The clear sender is raf. Bureau translation [1615 of 9 March, 632/6 p.80](https://web.archive.org/web/20200703164655id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_6.pdf#page=80) pairs Teodozją with raf. Translation [1440 of 27 January, 632/7 p.129](https://web.archive.org/web/20200703141358id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_7.pdf#page=129) places 3rd Division headquarters there. This supports the place and the unusual assignment 24 = ф.

Both messages are decoded, not read (under 40%): message A gives 25 of 72 estimated cipher words (34.7%) and message B gives 13 of 34 (38.2%), or **38 of 106 estimated cipher words** (35.8%) combined in the [word ledger](words.tsv). Excluding штадива twice, пулькоманда and наштадив leaves 22 and 12, hence 34. B adds eight forms absent from A’s list, воиск, казанскои, девяти, шестого, сего, года, феодосия and раиона. Only раионе and раиона count after B’s first stop. Both dates come from clear headings. The spelling folds й into и. Each doubtful word, expansion, supplied word and […] costs one hole. Gaps of unknown extent, especially the interference in B, are minimum estimates. Isolated letters, short abbreviations, punctuation and clear text earn no credit.

The A fit used no words from B. The local test specified B1–59, then included slot 60 in the recorded run. It adds no intact four-letter window. An internal check also removed shared groups 1, 19 and 20 and disputed 44. On the remaining 112 windows no random alphabet in 10,000 or within-phase group shuffle in 1,999 matched the fixed key. These tests condition on the arithmetic and phase rule. Training on shuffled whole groups often picked the same keyword (191 of 199 ties on transfer), so that comparison adds no evidence. Test order rests on the contributor’s record. There was no public freeze or registered holdout.

## Transcription doubts

- Calls and counts (pp.77–82) - read: 4as a 4oq, 055gr, checked: image, decode, transcription. The relay suggests 4aes ae 4op. Preserve the typed count and the entire longer body.
- Groups A19, 30, 50, 53, 61, 84, 98 and 135 - read: typed zeros, checked: image, decode, transcription. J-shaped impressions on the tape remain visible in the comparison stream.
- A27 and A87 - read: 543115 and 3??804, checked: image, decode, transcription. Page 77 supplies the final 5 clipped on p.81. Both copies lack two digits at 87. Neither group yields a usable triple.
- A36–37 and 50–51 - read: repeat both 564967 and 530204, checked: image, decode, transcription. Both copies retain the repetitions. The first produces керчерч. Kerch is conjectural.
- A45, 63, 66 and 76 - read: 364833, 626378, 318900 and 426481 on p.81, checked: image, decode, transcription. The tape has 364863 on p.77 and 625378, 3189000 and 426491 on p.78. Keep the station readings, including the six-digit form within полк сосредоточен.
- A74, 120, 125 and 146 - read: 199611, 199612, 545569 and 629620, checked: image, decode, transcription. The tape suggests 199511, 199512, 5455?9 and 529620. A doubtful 5 or 6 stays open there.
- B19, 41, 43–44 and 50 - read: 281407, 417178, ?76269, 330196 and 625067, checked: image, decode, transcription. Page 67 breaks at 28…. The overwritten digit at 41 agrees with p.67. At 43 the receipts have 576269 and 476269. The next 2… on p.68 conflicts with 330196 if directly aligned. The first digit of 625067 is overwritten on p.67. The relay suggests 525067.
- B46, 51–57 and 68 - read: preserve incomplete groups, checked: image, decode, transcription. Page 67 shows dots or question marks and an interference note. The five marks at B56 give ?1175. The crossed-out field before 396562 on p.68 is excluded.
- B61 - read: 481003, checked: image, decode, transcription. Pages 67, 70 and 75 support 1. The earlier transcription 489003 gave ?бп. The correction gives нап and earns no word.
- B relays (pp.74–75) - read: retain both manuscript texts, checked: image, decode, transcription. The relays contain shortened fields and variants including 354363 and 40658 on p.74 and 419200 and 42106 on p.75. Both manuscripts give 244/147. The relays suggest 244/137 and 244/149.

## Remaining gaps

- A1–33 and B1–39, addresses, report labels and dates - blocker: too-short. Clipped forms and damaged abbreviations have no full parallel. The Fourth Army address remains conjectural.
- A34–61, possible Kerch passage and the object of the report on the Greens - blocker: illegible. Both impressions preserve repeated groups and the same interference break.
- A62–105, regiment number, first location and parts of the unit list - blocker: illegible. Invalid pairs and a dotted group survive in the copies. The later literal Dzhankoy cannot settle the earlier spelling.
- A106–150, remaining dispositions and second signature - blocker: too-short. The damaged place names and partial titles lack a parallel that identifies the missing words.
- B40–60, narrative - blocker: illegible. Both receptions lose text to interference and disagree where they overlap. The extent of loss is unknown.
- B61–72, signature - blocker: illegible. The other receipt loses most of the closing groups. No intact parallel establishes either name.

## Escalation

- [x] siblings — collated the handwritten receipts and compared carbons, station copy and Hughes tapes. Searched adjacent group runs across other volumes.
- [x] clear-pages — checked the dossier and Polish translations, including the April records in 632/5. No matching text surfaced.
- [x] known-keys — surveyed 631/1–5. The Море table, with 15 л, 16 р and inferred 11 ф, fails on these wires.
- [x] print — checked the division history, Russian document collections, Polish print index, Nowik, Pepłoński and both battle collections. No digitized outgoing register was located.
- [x] key-rebuild — compared whole subtraction with pairwise subtraction and the free alphabet with the keyword rule. The first of each pair does not settle damaged digits on its own.
- [x] retry — repeated the projection on the separate receipts and the corrected merge and checked the p.68 prefix with strict alternation.

## Reproduction

From the repository root run `python3 targets/konsul1921/replay.py` for a complete rebuild check and `python3 docs/_replay.py konsul1921 --check` for the shared alignment. The first stream in each tape is the edition. Brackets mark clear fields, with spaces represented by underscores. Comparison copies normalize punctuation. In division.txt a bare word is literal, an equals sign separates an excluded span from a proposal, an empty proposal is a gap, an underscore supplies no letters and an exclamation mark adds punctuation. In the reading, ⟨ ⟩ marks clear text and [? ] marks a proposal. Case and word division are editorial. Ledger positions start at one and count each internal clear field as a single slash. The common replay uses two Latin letters per Cyrillic letter and marks every excluded source span as unread. Use the ledger for the count, including insertions without source letters.

Run `python3 targets/konsul1921/compare.py` to check the merge and the fixed-key comparisons. The supplied Russian Wikipedia sample gives 1,124 alternatives with eight distinct letters plus the fixed keyword. It ranks first on A, B1–59 and the reduced B test. Compare four-letter log probabilities with gaps fixed. Shuffle only complete decoded triples within the same phase. The earlier larger sample gave first place among 4,163 keys. An optional argument accepts that sample by SHA-256. The larger corpus is outside this repository.

Run `python3 targets/konsul1921/ru_validate.py` with and without `--control`, then both commands with `--B`. This uses the repository validator with a Russian scorer. On 599 assigned letters the full score is −3.547 against −4.416 for the best shuffled refit. **The artificial control also passes** (−4.491 against −4.544). The combined verdict alone is unreliable. A follow-up on all of B with the same seed gives −3.637 against −3.836 and passes. Its artificial control fails. The fixed-key transfer and the external call-sign evidence support the reading.

## Credit and AI disclosure

Craig Vander Galien reviewed this reading. Google Gemini transcribed the messages, fitted the key and proposed the readings. OpenAI Codex checked the scans, tested the key and prepared the edition and replay. All model reviews were internal. Credit the Polish intercept staff and Cipher Bureau for the records and key material, CAW-WBH and the Internet Archive for access, the [WBH survey](../../research/sweep_2026-12-08_scans1000_wbh664_4_5/README.md) for locating the dossier, Wikipedia contributors and tttzqw with Gemini 4 Carbon for the Stomoniakov sample, and the Rewolucja, NATISK, Karmen and Krasnyj contributors for the validation and replay methods. The scans were publicly accessible. No individual reproduction order or agreement applied. Redistribution rights are unverified. No scans are included.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.664/5, p. 67, 26 April 1921](https://www.ww1ciphers.com/m/15206) (his count: 62 of 75 (deciphered)). 78% of his words stand without brackets; our key on our transcription gives 38% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/5, p. 67, 26 April 1921](https://www.ww1ciphers.com/m/15206). 78% of the words of his text stand without brackets. Our own key on our own transcription gives 34% letter for letter. State kept.
- [CAW-WBH, I.301.8.664/5, p. 80, 19 April 1921](https://www.ww1ciphers.com/m/15207). 83% of the words of his text stand without brackets. Our own key on our own transcription gives 38% letter for letter. State kept: no higher state by our count.
