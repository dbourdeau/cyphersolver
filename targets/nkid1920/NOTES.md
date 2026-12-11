# Seven Soviet foreign commissariat telegrams, 1920

Seven handwritten or typed Polish intercepts yield partial Russian readings. On 2 May, Chicherin asks Litvinov about exchanging Reed and the danger of extradition to America. On 7 December, Kopp quotes a Le Havre supplier’s prices for tanning and dyeing extracts in Danzig.

| Catalogue | Date (1920) | Dispatch · indicator | Correspondents | Strict units |
|---|---|---|---|---|
| [6245](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=127) | 02-17 | 325 · 41750 | Georgy Chicherin → Maxim Litvinov | 35/91 (excerpts) |
| [6217](https://web.archive.org/web/20200703161835id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_1.pdf#page=47) | 02-18 | 326 · ROSSIA 25605 | Georgy Chicherin → Maxim Litvinov | 38/79 (excerpts) |
| [6284](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=97) | 03-10 | 607 · ROSSIAN 71920 | Georgy Chicherin → Maxim Litvinov (sections signed Sereda and Sheinman, postscript for Milanova signed Jochel) | 34/103 (revised excerpts, initially 35/104) |
| [6604](https://web.archive.org/web/20200703194832id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_6.pdf#page=119) | 05-02 | 1272 · ROSSIA 81975 | Georgy Chicherin → Maxim Litvinov | 47/95 (excerpts) |
| [6208](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=24) | 11-30 | 608 · SALAMBO 58404 | Viktor Kopp → Georgy Chicherin, for Lezhava | 27/60 (full partition) |
| [6644](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=120) | 12-07 | 669 · SALAMBO 48463 | Viktor Kopp → Moscow, for Lezhava | 41/71 (revised full partition, initially 18/44 in excerpts) |
| [6714](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=7) | 12-21 | 812 (repeat) · VIOLET 70679 | Viktor Kopp → Georgy Chicherin (body apparently signed Brodowski, for the Polish Bureau) | 29/92 (excerpts) |

Brackets mark supplied or damaged wording in both languages. An ellipsis marks text whose extent in words is unknown. The strict numerator counts unedited aligned words or word groups (including a literal STOP). A bracketed unit counts zero. Only 6208 and the revised 6644 have full partitions. Excerpt denominators cover only the aligned units. In 6284, the originally counted две (“two”) belongs to a damaged двоеточие (“colon”) before “radishes”. The other newly identified passages receive no additional strict credit.

## Documents

- **6245** · [Russian](6245/reading_ru.md) · [English](6245/translation_en.md) · [witness](6245/witness.md). Chicherin reports a possible Guchkov monarchist army. He discusses British fears about Bermondt in Latvia and the role of General Niessel. The description of recruiting is damaged.
- **6217** · [Russian](6217/reading_ru.md) · [English](6217/translation_en.md) · [witness](6217/witness.md). Chicherin alleges that Niessel recruited in Germany behind Britain’s back. He links a group of diplomats to heavy industry and Countess Kleinmichel’s salon. The readings Lersner, Haniel, Maltzan and Grusonwerk require repairs.
- **6284** · [Russian](6284/reading_ru.md) · [English](6284/translation_en.md) · [witness](6284/witness.md). The message discusses a ship from Murmansk, safe conduct, paying the crew of the Vladimir through Reval, and getting seed to Russia before sowing. A postscript asks Milanova about salaries abroad.
- **6604** · [Russian](6604/reading_ru.md) · [English](6604/translation_en.md) · [witness](6604/witness.md). Chicherin asks whether Reed could be exchanged and whether he faces extradition to America. Chicherin also fears that Soviet intercession could harm him. The surname is legible. John Reed is the historical identification. Chicherin also discusses Copenhagen debts, the League of Nations and Poland’s advance in Ukraine.
- **6208** · [Russian](6208/reading_ru.md) · [English](6208/translation_en.md) · [witness](6208/witness.md). Berlin’s municipal council offers peas and beans at five marks per kilogram. The proposed quantity of fifteen million kilograms needs repairs. Kopp asks for a decision and suggests payment in installments.
- **6644** · [Russian](6644/reading_ru.md) · [English](6644/translation_en.md) · [witness](6644/witness.md). Kopp relays an offer of tanning and dyeing extracts in Danzig from a Le Havre factory read as Dubosc. The first quantity and some brand names and prices are uncertain.
- **6714** · [Russian](6714/reading_ru.md) · [English](6714/translation_en.md) · [witness](6714/witness.md). The Berlin Comintern bureau reports it cannot pay a million. The sender gives Babinskaya’s proposed route via Reval and asks that whole telegrams, including signatures, be enciphered. The currency and some of the routing remain unclear.

## Keys and verification

Transliterated Russian was written across a grid and transmitted by columns. [Keys](keys.json) gives the zero-based column readout orders. The widths range from 18 to 31. The key sequence of 6245 is identical to that of 6604. The other five keys differ. Indicator endings agree with the length of the trial streams, sometimes after a length repair. The key agreement does not establish a general key schedule.

Run `python3 targets/nkid1920/verify.py` from the repository root with NumPy installed. It reconstructs the fitted input from the primary page groups and documented edits, compares decryption and re-encryption, checks the word offsets and replays the saved control keys on regenerated plant and shuffle inputs. The full literal output is wrapped at the grid width. The file alignment.tsv in each document gives zero-based, end-exclusive offsets in the unwrapped initial decryption. The revised alignments cover the corrected excerpts of 6284 and the full revised decryption of 6644. The second receiving copy of 6604 is a separate witness.

| Catalogue | Width | Slots | Initial z (2,000 keys) | Edition z (200 keys) | Shuffled fit z | Blind agreement, groups |
|---|---:|---:|---:|---:|---:|---:|
| 6245 | 25 | 750 | 18.98 | 19.99 | 6.15 | 22/32 |
| 6217 | 25 | 605 | 15.63 | 15.94 | 7.01 | 19/30 |
| 6284 | 23 | 920 | 17.30 | 18.03 | 5.30 | 18/27 |
| 6604 | 25 | 975 | 18.68 | 18.53 | 6.12 | 16/24 |
| 6208 | 27 | 404 | 14.25 | 14.37 | 8.20 | 77/83 |
| 6644 | 31 | 463 | 15.52 | 15.27 | 7.55 | 91/93 |
| 6714 | 18 | 679 | 16.84 | 16.58 | 5.76 | 22/31 |

The evaluation model uses the last 40% of the frozen Russian Wikipedia corpus. The held-out material is language-model text. Each message was used in fitting its own key. The two z columns use independently seeded random permutations of the original fitted width. The shuffled fit uses one optimized shuffle per document, scored against the same 200-key baseline. Each observed text exceeds all 2,000 original random-key scores and the optimized shuffle. In 6644 the initial 200-key z was 14.57. Revision raises it to 15.27 against the same baseline. Every saved matched-length plant fit recovers its generating order and every unmasked letter. Blind agreement compares a second transcription to the original groups before regularization. These controls assess the key and transcription. They do not establish a historical allegation or the exact spelling of a name.

The matched plant uses the evaluation corpus for its known plaintext and tests whether the solver recovers the imposed geometry. The controls preserve the question-mark mask. The saved results have no externally timestamped pre-measurement freeze.

## Transcription doubts

- 6245, cursive letters and five unread positions. Read: retain the question marks in the fitted stream. Checked: image, decode, transcription. The independent sample supports several repairs in the Bermondt and Niessel clauses.
- 6217, last cell of p. 47 and first of p. 48. Read: omit the first of the near-repeat ntorc / rtorc at the turn. Checked: image, decode, transcription. Both page transcriptions preserve the two forms. Two long groups are masked.
- 6284, last group of the first full row and overtyped groups on p. 97. Read: trne? and the three visible corrected groups. Checked: image, decode, transcription. Several e/o disagreements persist between readers. The sense of экипаж is crew.
- 6604, five malformed groups on p. 119. Read: use the five replacements listed in edits.tsv and retain six masks. Checked: image, decode, transcription. Page 120 is a separate reception with interference. The two copies disagree elsewhere.
- 6208, repeated ipoho, overstruck kax, short booe and uory, and damaged letters. Read: omit one repeat and kax, mask the malformed internal groups and retain the short final group. Checked: image, decode, transcription. The Berlin council and quantity need editorial repair.
- 6644, joined aeaio / ksgbt and short yyr. Read: split the joined groups and retain the three-letter ending. Checked: image, decode, transcription. The copy on p. 122 is a carbon duplicate. In the revised grid, gvesti before piatqdesiat tysiach allows [двести?] пятьдесят тысяч. Neither 50,000 nor 250,000 kg is secure.
- 6714, btsa, yoesbi, ixudos and final hlvr. Read: preserve the short final group and mask the malformed internal groups. Checked: image, decode, transcription. The independent sample on p. 8 corrects several q/g shapes.

The page transcriptions identify uncertain letters in place. The marker `<omit>` denotes a group omitted from the fitted input. All edits to the trial streams are indexed by one-based primary group number. The original and blind sample readings are supplied for comparison.

## Prior readings

Searches of *Dokumenty vneshnei politiki SSSR* II–III, *Sovetsko-germanskie otnosheniia*, Google Books, Zenodo and Cyphersolver located no matching earlier reading of these seven telegrams. Chicherin’s 7 October 1923 letter discusses people named in the February reports. It is a different dispatch. Possible contemporary British decrypts in the Government Code and Cypher School series HW 12 at The National Archives remain unchecked. [Searches by document](PRIOR_ART.md).

## Remaining gaps

- 6217 and 6245, recruiting and diplomatic affiliations — blocker: workable. Several surnames, the subjects of clauses and parts of both accounts depend on damaged letters. The dispatches report Chicherin’s allegations.
- 6284 and 6604, names, payment and diplomatic language — blocker: illegible. Faint or conflicting letters affect the ship and personnel passages, the delegation, the border reference and the political conclusion. The other copy of 6604 has radio interference.
- 6208 and 6644, commercial quantities and terms — blocker: workable. The first quantity in 6644 has a damaged possible hundreds component. The quantity in 6208 and some price and product words need repairs. The second 6644 sheet is a carbon copy.
- 6714, Berlin mission — blocker: illegible. The preceding wire number, several connecting words and the signature are damaged. The currency is unspecified.

## Escalation

- [x] siblings — compared the related NARA traffic and the available copies of 6604 and 6644.
- [x] clear-pages — checked the clear routing, indicator and closing material on the CAW witnesses.
- [x] known-keys — compared the historical family and recovered message keys. No applicable 1921 key was needed.
- [x] print — searched the diplomatic editions and indexed prior work listed in PRIOR_ART.md. The HW 12 archival check is open.
- [x] key-rebuild — fitted column orders, tested same-geometry plants, and examined alternate orders for 6644.
- [x] retry — replayed the independent W31 correction, compared two readings of the source groups, and retained unresolved letters and figures.

## Sources and credit

The Polish intercepts are held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, in the records of Division II of the Polish Supreme Command, I.301.8.653 and I.301.8.660. The links lead to public archived WBH PDFs. This edition contains transcriptions and links. No scan reproductions are included. No separate image order or individually agreed reproduction terms are recorded, and an image-reuse licence has not been established. [Scan references](sources.tsv).

Daniel Bourdeau and the Cyphersolver project catalogued the intercepts. Marek Grajek described the archival collection. The columnar solver, Russian corpus and evaluation functions come from the 1921 Stomoniakov study credited to tttzqw with Gemini 4 Carbon, with adversarial review by OpenAI Codex. That study and the Voikov and Lejava targets concern different witnesses. AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien’s direction. Codex transcribed and fitted the telegrams, and Gemini independently transcribed samples, checked the permutations and reviewed the translations. Responsibility for this submission rests with Craig Vander Galien. Please credit him for the seven readings. [Stomoniakov study](../stomoniakov1921/NOTES.md) · [Grajek, archival survey](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57).
