# Five ROSSIA telegrams from Chicherin to Litvinov, Moscow to Copenhagen, 1920

Status: read in part.

Five Polish intercepts of the Moscow–Copenhagen link read as Russian under single columnar transposition. On 13 February Chicherin asks how much to give the *Daily Herald* and whether paper bought in Sweden would cost less than money; three clauses of this passage were printed in English from an Admiralty release in August 1920. On 17 and 18 February he describes General Niessel's recruiting in Germany, the Bermondt affair and the Kleinmichel faction of the German Foreign Ministry. Kopp's Berlin telegrams under other indicators are in [kopp1920](../kopp1920/NOTES.md) (SALAMBO) and [violet1920](../violet1920/NOTES.md) (VIOLET).

| Catalogue | Date (1920) | Dispatch · indicator | Correspondents | Cipher words read |
|---|---|---|---|---:|
| [6243](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=28) | 02-13 | 279 · ROSSIA 7805 | Georgy Chicherin → Maxim Litvinov | 100 of 125 |
| [6245](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=127) | 02-17 | 325 · 41750 | Georgy Chicherin → Maxim Litvinov | 70 of 113 |
| [6217](https://web.archive.org/web/20200703161835id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_1.pdf#page=47) | 02-18 | 326 · ROSSIA 25605 | Georgy Chicherin → Maxim Litvinov | 61 of 95 |
| [6284](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=97) | 03-10 | 607 · ROSSIAN 71920 | Georgy Chicherin → Maxim Litvinov (sections signed Sereda and Sheinman, postscript for Milanova signed Jochel) | 34 of 144 |
| [6604](https://web.archive.org/web/20200703194832id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_6.pdf#page=119) | 05-02 | 1272 · ROSSIA 81975 | Georgy Chicherin → Maxim Litvinov | 47 of 176 |

In all, 312 of 653 cipher words are read (47.8%). A word counts as read only when the received letters give it with nothing supplied or corrected; a word with any bracketed letter is a hole. Unread stretches, and letters outside the word alignment of 6284 and 6604, count as one hole per L letters, rounded, where L is the mean length of the telegram's read words. `replay.py` measures these figures and checks them against profile.json. Brackets mark supplied or corrected letters and words in both languages; an ellipsis marks unread text.

## Documents

- **6243** · [Russian](6243/reading_ru.md) · [English](6243/translation_en.md) · [witness](6243/witness.md) · [press parallel](6243/parallel.tsv). The secret department has sent a radio message to the *Herald*. Lansbury wants to meet Kropotkin; a meeting with Patriarch Tikhon is being arranged. Barry, an American with no connection to English socialism, is to stay as correspondent. Chicherin asks how much to give the *Herald*, says Lansbury presses for paper, and asks whether paper bought in Sweden would be cheaper than a gift of money. The Danish vice-consul in Krasnoyarsk, Petersen, reports on Danish citizens in Siberia; Moscow is not forwarding his message.
- **6245** · [Russian](6245/reading_ru.md) · [English](6245/translation_en.md) · [witness](6245/witness.md). A Guchkov German-Russian monarchist army is said to be forming in Germany. Radek links counter-revolutionary recruiting in Germany to Niessel, head of the Allied Baltic mission. Britain feared that Bermondt would seize Latvia; the French backed Denikin's followers and Bermondt but feared his links with Germany, so Niessel removed German officers from Bermondt's command while hoping to use German soldiers against Bolshevism and to press Latvia.
- **6217** · [Russian](6217/reading_ru.md) · [English](6217/translation_en.md) · [witness](6217/witness.md). Niessel set up a recruiting apparatus in Germany in secret from the British and Americans; Moscow is now announcing this by radio. The policy is run by the Kleinmichel faction of German diplomacy: former members of the Borussia, linked to heavy industry (Lersner, Haniel, Maltzan, the last married into a "Grusonwerk" family), meeting at Countess Kleinmichel's salon. These are Chicherin's allegations.
- **6284** · [Russian](6284/reading_ru.md) · [English](6284/translation_en.md) · [witness](6284/witness.md). A ship from Murmansk, safe conduct, paying the crew of the *Vladimir* through Reval, and seed for Russia before sowing; a postscript asks Milanova about salaries abroad.
- **6604** · [Russian](6604/reading_ru.md) · [English](6604/translation_en.md) · [witness](6604/witness.md). Chicherin asks whether Reed could be exchanged and whether he faces extradition to America, and fears that Soviet intercession could harm him. He also discusses Copenhagen debts, the League of Nations and the Polish advance into Ukraine. The surname Reed is legible; John Reed is the historical identification.

## Keys and verification

Transliterated Russian was written across a grid and transmitted by columns. [keys.json](keys.json) gives the zero-based column readout orders (widths 23 to 25). 6245 and 6604 use the same order eleven weeks apart; the other orders differ. The indicator endings agree with the number of slots. Each order was fitted on the first transcription with the Stomoniakov solver, without plaintext cribs.

Run `python3 targets/rossia1920/replay.py` from the repository root with NumPy installed. For each telegram it rebuilds the fitted stream from the first transcription and the edits of the key search, checks every difference between the first transcription and the scan-collated page files against `collation.tsv`, decrypts and re-encrypts both streams, replays the saved controls, audits the word alignment and measures cipher words and holes.

| Catalogue | Width | Slots | z, 2,000 keys | z, 200 keys | Edition z, 200 keys | Shuffled fit z | Blind sample, first transcription | Blind sample, collated |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 6243 | 23 | 805 | 17.90 | 21.19 | 23.52 | — | 22/27 groups | 26/27 groups |
| 6245 | 25 | 750 | 18.98 | 19.99 | 22.99 | 6.15 | 22/32 | 29/32 |
| 6217 | 25 | 605 | 15.63 | 15.94 | 18.14 | 7.01 | 19/30 | 26/30 |
| 6284 | 23 | 920 | 17.30 | 18.03 | 18.03 | 5.30 | 18/27 | (not collated) |
| 6604 | 25 | 975 | 18.68 | 18.53 | 18.53 | 6.12 | 16/24 | (not collated) |

The evaluation model uses the last 40% of the frozen Russian Wikipedia corpus of the Stomoniakov target. Each observed text beats all 2,000 random keys and the optimised shuffle. Every saved matched-length plant recovers its generating order. 6243 has no plant or shuffle run; its order is checked instead by the three clauses of the 1920 press release, which lie in order in its Russian. The blind samples are independent transcriptions of part of each sheet, made before the collation; they agree better with the collated groups than with the first transcription. The saved results have no external timestamp.

## Collation against the scans

The handwritten copies of 6243, 6245 and 6217 were compared with the scans group by group (6245 and 6217 in full; 6243 at every letter the reading had repaired). 46 of 150 groups of 6245, 24 of 122 of 6217 and 25 of 162 of 6243 were misread in the first transcription, mostly letter shapes of the clerk's hand: n and u (u carries a breve), c and e, r and z, h and k, v and o. Each change is listed in the telegram's `collation.tsv`; the first transcription is kept in `first/` and is the one the key and the controls were fitted on. Where a letter on the scan could be read two ways at full resolution, the first transcription was kept.

The collation also settles three damaged groups. In 6243 the clerk wrote ATL?:? for a group of which he heard three letters; under the key ATL are the third to fifth letters (устраивается, патриархом, больной), so the edition uses ??ATL. AMVO reads ASNVO on the scan and ONSUIT reads ONSŬT; both are five-letter groups, and the key gives послал, «стоп. На днях», «поедут в», западной, сотни, голландские, добиваются and следует from them. In 6217 the group first read ILHSUP is IHSUP (h with a tall loop), and gives министерстве иностранных. The 6243 page carries the clerk's own corrections, c over e in NCSKR (Швеции) and v over r in EYVNX (свидание); the transcription follows them.

The 6284 and 6604 sheets are typed and were not collated again in this round.

## Transcription doubts

- ATL?:? (6243, p. 28, line 6, group 4) - read: ??atl in the edition; checked: image, decode, transcription; the clerk marked the two missing letters himself; under the key the three received letters fall in the third to fifth places.
- AMVO (6243, p. 28, line 10, group 1) - read: asnvo; checked: image, decode, transcription; the scan shows a tall s and a two-stroke n where the first reading saw m; the key gives five sensible letters.
- ONSUIT (6243, p. 29, line 21, group 2) - read: onsut; checked: image, decode; the breve over u was read as an i dot; the five letters fall in five words.
- NESKR and EYRNX (6243, p. 29, lines 10 and 18) - read: ncskr, eyvnx; checked: image, decode; the clerk wrote c and v above the letters.
- SECUE, VICOK, LOOTO, JIIAA, PZAHX (6245, pp. 127–128) - read: as the scan shows; checked: image, decode, transcription; at full resolution the letters are c, c, o, j and p, so каче[с]тв[е], г[е]рманских, больше[в]изма, боял[и]сь and [пр]отив keep a bracketed letter.
- TSIEO (6245, p. 127, line 4, group 5) - read: tsieo; checked: image, decode; the fourth letter could be c or e on the scan; the first transcription is kept.
- ILHSUP (6217, p. 48, line 4, group 7) - read: ihsup; checked: image, decode, transcription; the h has a tall loop that was read as lh.
- SYNTLI (6217, p. 48, line 5, group 9) - read: masked; checked: image, decode; six letters on the scan, so one is extra and the group stays masked.
- ntorc / rtorc (6217, end of p. 47 and start of p. 48) - read: omit the first; checked: image, decode, transcription; the near-repeat crosses the sheet boundary.
- trne? and the overtyped groups at the foot of p. 97 (6284) - read: trne? and the corrected upper line; checked: image, decode, transcription; several e/o differences persist between readers.
- Five malformed groups on p. 119 (6604) - read: the replacements in 6604/edits.tsv, six masks kept; checked: image, decode, transcription; p. 120 is a separate reception with interference.

## Prior readings

Searches of *Dokumenty vneshnei politiki SSSR* II–III, *Sovetsko-germanskie otnosheniia*, Google Books, Zenodo and Cyphersolver located no earlier reading of these five telegrams ([searches by document](PRIOR_ART.md)). For 6243, an English summary of three clauses (how much to give the *Herald*; Lansbury wants paper; Swedish paper or money) was printed in August 1920 from an Admiralty release; *The Press* (Christchurch) dates it 29 February, the intercept 13 February. It was found after the Russian had been read and is used only as a check. The newspaper page itself was not re-opened in the 11 December 2026 review round: Papers Past sits behind a CAPTCHA that Daniel must clear. The Daily Herald parallel is therefore as shipped in 6243/parallel.tsv and unchecked against the newspaper here. British decrypts in GC&CS HW 12 at The National Archives may hold fuller English texts of all five telegrams and remain unchecked.

## Remaining gaps

- 6243, 6245 and 6217, single letters wrong in the received text (for example стоп written stsp, stot, stog; Ш[в]еции, к[о]торое, д[а]тскому, [Ф]р[а]нцузы, Лерс[не]р) - blocker: needs-physical-access; every repaired letter was checked on the scan and the clerk's letter is clear; the transmitted letter can come only from another witness, the Soviet file copy or a British intercept (TNA HW 12).
- 6245, two unread stretches (ezllgidago after Латвию; iponoshaet … antamosestsia around англичан) - blocker: needs-physical-access; the letters are checked on the scan and no Russian reading fits them without changing several letters; only a second witness can restore them.
- 6217, six unread stretches (rliuoius, exvzom, enpckoi, holoistoiptp?redniessele minadertsua, ranciia, hevehiev) and the six-letter group SYNTLI - blocker: needs-physical-access; checked on the scan as above.
- 6243, the opening (vcs; volojnostiklevatikverstvah), inavsha after американский, one letter r before Красноярске, and the two letters the clerk did not hear (??ATL) - blocker: needs-physical-access; checked on the scan; the clerk marked the lost letters himself.
- 6284 and 6604, the unread stretches of the typed copies (ship and personnel passages, delegation, border reference, political conclusion) - blocker: needs-physical-access; the typed letters do not form Russian there; the second reception of 6604 (p. 120) has radio interference; another witness is needed.

## Escalation

- [x] siblings — Compared the five telegrams of the link and the second reception of 6604 (p. 120); 6245 and 6604 share one order. The Kopp telegrams under SALAMBO and VIOLET were read separately (kopp1920, violet1920).
- [x] clear-pages — Checked the clear headings, indicators, closings and the clerks' notes on every sheet (for 6243: "february thirteen", N 279, and the note that apart from normal reception errors the telegram was received in full).
- [x] known-keys — Compared the recovered 1921 orders of the Stomoniakov, Voikov and Lejava targets; none reads these telegrams.
- [x] print — Searched the diplomatic editions and indexes in PRIOR_ART.md; for 6243 the 1920 Admiralty release as printed in New Zealand papers (*The Press*, 23 August 1920, and others found on Papers Past; not re-read on 11 December, see Prior readings). The London printings (Nesta Webster cites *The Times*, 19 August 1920) and the GC&CS decrypts (HW 12, The National Archives) were not consulted: HW 12 needs an archive order.
- [x] key-rebuild — Fitted the orders, ran plants of the same geometry, and checked the 6243 order against the press clauses.
- [x] retry — Collated 6245 and 6217 in full and every repaired letter of 6243 against the scans (11 December 2026); the independent sample transcriptions agree better with the collated groups, and the edition scores rise.

## Sources and credit

The Polish intercepts are held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, in the records of Division II of the Polish Supreme Command, I.301.8.653. The links lead to public archived WBH PDFs. This edition contains transcriptions and links; no scan reproductions are included. [Scan references](sources.tsv).

Daniel Bourdeau and the Cyphersolver project catalogued the intercepts. Marek Grajek described the archival collection. The columnar solver, Russian corpus and evaluation functions come from the 1921 Stomoniakov study by tttzqw with Gemini 4 Carbon; the orders for these telegrams were fitted separately. The English summary of the 6243 financing clauses is the Admiralty's 1920 release, as printed in *The Press*. [Stomoniakov study](../stomoniakov1921/NOTES.md) · [Grajek, archival survey](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57) · [*The Press*, 23 August 1920, p. 7](https://paperspast.natlib.govt.nz/newspapers/CHP19200823.2.51).

AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien's direction: Codex transcribed and fitted the telegrams, Gemini transcribed the independent samples and checked the translations, and Claude collated the transcriptions with the scans and read 6243, 6245 and 6217 again. Responsibility for this submission rests with Craig Vander Galien. Please credit him for the five readings.
