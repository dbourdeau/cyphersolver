# Oreol, Red Army radio traffic in May 1920

**Status.** Key recovered based on adjacent plaintext. Three dispatches read in part, with 41 of 88 cipher words secure by the count below. The source is the Polish Central Military Archive, Division II of the Supreme Command, I.301.8.666, [part 1](https://web.archive.org/web/20200703142658id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_666_1.pdf#page=103) and [part 2](https://web.archive.org/web/20200704051310id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_666_2.pdf#page=37). A and B refer to those PDF parts. Times are those in the service headings.

| Dispatch | Call signs and date | Cipher groups | Sure | Holes | Share |
|---|---|---:|---:|---:|---:|
| [B37](B37/reading.txt), no. 15 | 3GN → 4GK, 30 May 14:00 | 62 | 21/37 | 16 | 56.8% |
| [No. 1](no1/reading.txt), B129–130 and B139–140 | 0QU → 4OÜ, 29 May 18:30 | 68 | 11/31 | 20 | 35.5% |
| [A103b](A103b/reading.txt), no. 18, lower message | 9ZT → 8UC, 20 May 01:00 | 39 | 9/20 | 11 | 45.0% |

The messages belong to the Western Front radio network during the Polish–Soviet War. B37 places the radio in Sebezh. The service number 0284 is clear. The figures after the remark about contact have no secure interpretation. No. 1 reports the arrival of units in Studenitsa. Its damaged middle leaves the relation between wire and marshes unclear. The third message orders five hand trolleys sent immediately. The date inside is 19 May. The reading stops at the preposition before the destination.

## The Polish decipherers’ evidence

Polish operators wrote Russian Morse in Latin equivalents. Each of ä, ö, ü and ch is one sign. Two signs form a syllable, one syllable represents one Russian letter, and normally three syllables make a group. Different syllables can give the same letter. The pair oo fills a group. B37 begins with the clear word Oreol. The office wrote Ореол on [B39](https://web.archive.org/web/20200704051310id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_666_2.pdf#page=39).

The table comes from **the Polish Cipher Bureau’s 1920 interlinear decipherments**. For example, the gloss above the group `webibu` on B39 is ход, giving we → х, bi → о and bu → д. On A103b the group `ämwebu` then gives ыхд across the word boundary in ру[ч]ных дрезин. In B37, `divuna` gives беж at the end of Себеж.

[Glosses](glosses.tsv) records the evidence in page order within each source set. The first set comes from A44–45 and B1–2, 5–6, 13, 16–17, 22, 26 and 49. The second comes from the typed B39, with dots restored from A134–135. On the noisy B97 relay only units already attested elsewhere vote. The [notes on B97](B97.md) separate the expanded numeral and the last two strips from the letter counts. These are extracts of key evidence. No reading of a source message is claimed.

[Key](key.tsv) gives the most frequent pencil value for each of 55 units, including dissenting votes. There are 53 primary values (C, known plaintext). Six rest on a single gloss, bo, ga, mi, na, ta and we. **la** (е/и/л) and **vo** (к/н/т) remain three-way ties (M). The mechanical text gives ? for both. The base value of **üv** is ш. The alternate ц fits the dates and numerals and is bracketed. No contextual guess enters the base table.

## Two earlier readings used only as checks

Grzegorz Nowik (2004) identifies 2ÖF with the 53rd Rifle Division and 4OÜ with XV Army field headquarters. He summarizes both reports and credits Lt. Suryn with deciphering 02923 in 1920. See [prior art](PRIOR_ART.md) for the print witnesses and the limits of the search. These texts are modern applications of the table to messages already read by Polish staff. They are excluded from the three-text count.

| Evidence | Reception | Cipher groups | Sure | Holes | Share |
|---|---|---:|---:|---:|---:|
| [No. 15](no15/reading.txt), report 02923 of 29 May | B102–103 and B115–117, 30 May 00:30 | 105 | 29/52 | 23 | 55.8% |
| [No. 17](no17/reading.txt), report 02946 of 30 May | B59–60, 30 May 23:30 | 49 | 13/23 | 10 | 56.5% |

The first names the 157th Brigade and the towns of Postawy and Miadzioł. Its signatures read Демяшкевич and Ломоносов. Koziany and Swiły depend on Nowik’s summary. The second reports no change on the division’s sector. Both names in its closing remain open. No. 15 here and the shorter B37 share a service serial but have different stations, times and contents.

## Reading the files

Each transcription and mechanical decryption has the same lines and group breaks. A trailing ? marks a doubtful group. In the output, ? means no assigned letter and _ means fill. Asterisks enclose cipher passages in the Russian readings and English translations. Clear service matter stays in place. Word breaks, capitals and punctuation are editorial. Brackets mark departures from the table, doubtful readings and supplies. The accompanying `words.tsv` files locate every span by one-based non-fill position. The two `copies.tsv` files align both receptions by group. The edition uses whole groups from one witness or the other, preferring legible units that fit their neighbours. The other service lines are in `services.txt`.

Count a word only when the entire word is secure. A supplied letter, a doubtful group, a contextual choice or a fragment makes a hole. Spelled-out stops and commas count as punctuation. Spelled-out digits count separately. Clear words and oo are excluded. Boundaries inside damaged text are estimates. A bare […] has unknown extent and counts once. Sized gaps give the estimated minimum from the surviving fragments, including three words each in B37 at positions 60–75 and 135–147, four in no. 1 at 65–96 and six in A103b at 76–116. Each entire run remains in the ledger. The percentages measure this edition’s word divisions, with no credit for conjectures.

## Transcription doubts

- Calls and count (B37) - read: 3GN → 4GK, checked: image, decode, transcription. The header can look like 4ak. The closing 4gk and Nowik’s station list support the normalization. The 64 announced groups include clear Oreol and the number block.
- Opening and second row (B37) - read: sähore, bimybi, bipibi, checked: image, decode. The last two groups end with the same loop as initial b. The first group gives ска, still uninterpreted.
- Fourth and fifth rows (B37) - read: himaau?, goruhi, vuhima baoooo garuhi, checked: image, decode. The first remains doubtful. Use the overwriting above the cancellations. The three later garuhi spell пят with ga.
- B37, subsequent numbers and closing - read: kusavu, vusavu, kusavu, wobike and bevuke, checked: image, decode. Each sa gives п where the number calls for ч. The proposed с for ke remains contextual. No value is assigned to vo in livobi.
- Stations 3 and 20 (no. 1) - read: siüvre, hisuvi, sabyne, zadysa, wobade, demoza and sähimu, checked: image, decode, transcription. Compare nihuvi in the second copy. The second copy helps with siüvmo, hibuvu and final daüvmo. The variants orcori/ttrej?, sivaka/siñaka?, bemoru/boworu? and oravih?/oravuh do not supply the missing hour or names.
- Repetition (no. 1) - read: orhika in both copies, checked: image, decode, transcription. Positions 97–118 give несоответстветстствует. In несоответств[етст]вует the bracket contracts the repeated етстст. The ledger keeps all six letters. The stage at which they were repeated is unknown.
- Lower message (A103b) - read: pipapi, wovuty, ämwebu, öibago, üvvusä, checked: image, decode. The first three give гог, нем and ыхд. The last two belong to the unclaimed second half. Initial lümychu? and late öiüöa? remain doubtful. The address carries over from the upper message.
- Stations 3 and 22 (no. 15) - read: sivyty?, öhopa?, vichusa?, länisä?, orzari?, checked: image, decode, transcription. Faint strokes and differing copies leave the corresponding words marked. The alternatives at groups 24, 38, 46, 48, 55–56, 66, 68, 76, 84 and 89 are in the collation. The second station repeats groups 86–89 at the top of B117. They count once.
- Closing (no. 15) - read: savipa, orzare, fazare, tynefa, checked: image, decode, transcription. The resulting про, ста, шта and мяш support the report and the spelling Демяшкевич. The table gives артегонь, hence арт[о]гонь.
- Station 22 (no. 17) - read: urkomo, koposa, sumapo, faposä, dabuwo, checked: image, decode. The number still needs че[ты]ре because koposa gives чеп and su lies outside the table. The short hiku ends девять. The readings typoca, mykusi, moüvza and mobuda fit the visible letters. The groups vudeda? and puzaäm? remain uncertain. There are 49 cipher groups before the clear 267, while the receipt says 50.
- Interlinear work (B39 and B97) - read: preserve uncertainty in overwritten places, checked: image, decode, transcription. The handwritten copy helps recover B39 diacritics. B97 has several shifted and corrected glosses, recorded separately.

## Remaining gaps

- B37, address and damaged passage after но, letter positions 1–3 and 59–75 - blocker: illegible. The single copy has an uncertain group himaau? and an unsupported ke. No parallel text resolves the address or the qualification.
- B37, numbers, words with supplied consonants, and positions 135–175 - blocker: needs-physical-access. The sheet gives п in three number words where the sense calls for ч. The purpose of the numbers, the clause around без and the signature require another copy or a contemporary decipherment.
- No. 1, the copy line, place names, middle and signatures, especially 38–47, 56–118 and 135–162 - blocker: no-key-material. The two copies differ in the middle and share a repeated sequence. Neither supplies secure values for by or dy or a clear completion of the names.
- No. 1, date and hour, 163–204 - blocker: too-short. The first part of the hour varies between copies. The final mu has too little evidence. The service time cannot supply the missing cipher letters.
- A103b, opening and bracketed letters through position 75 - blocker: illegible. The first group is uncertain. The only witness leaves pu without a secure value and has three unexpected letters in the order.
- A103b, positions 76–116 - blocker: no-key-material. No second reception or aligned gloss identifies the destination or supplies the missing units in the short, irregular closing groups.
- Table, la and vo, and the choice of ш or ц for üv - blocker: no-key-material. The three-way splits and dual value need a contemporary table or a better aligned gloss.
- Historical evidence only, reports 02923 and 02946 - blocker: needs-physical-access. The gaps around Swiły and the second report’s signatures need another copy. Nowik gives summaries, without a complete Russian text.

## Escalation

- [x] siblings. Compared the two receptions where available and the other May messages in both parts. The matching upper message on A60 gives no second copy of the lower A103 message.
- [x] clear-pages. Checked the adjacent headings, receipts, annotations and glossed relays. None supplied an aligned clear copy of the three dispatches.
- [x] known-keys. The [worksheet at I.301.8.646/2 p. 40](https://web.archive.org/web/20200703141359id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_646_2.pdf#page=40) lists groups of three signs. It lacks an Oreol pair-to-letter mapping. Sampled pages of I.301.8.631 show other systems. The complete key books and part 3 of 666 were unavailable for comparison.
- [x] print. Compared the Polish and Russian material listed in PRIOR_ART.md. The related May reports are credited above.
- [x] key-rebuild. Recounted the glosses after checking B97. Tested the extra relay values and contextual readings. They leave competing interpretations of the damaged groups.
- [x] retry. Reapplied the table throughout after correcting the copies. The middle of no. 1, the addressee and figures of B37, and the destination and closing of A103b still lack a continuous reading.

## Replay and validation

Run from the repository root with Python 3.12 and NumPy.

```
python targets/oreol1920/replay.py
python docs/_replay.py oreol1920 --check
python targets/oreol1920/validate_ru.py
python targets/oreol1920/validate_ru.py --three
python targets/oreol1920/validate_ru.py --control
```

The first command checks the hashes, derives the table from the glosses, decrypts the complete texts, checks every marked span in Cyrillic and recounts the words. The second uses a prefix code for Cyrillic adapted from the PEREKOP replay because the shared checker folds ASCII. Its alignment counts include both comparison reports and punctuation, and treat a continuous gap as one span.

The shared validator has no Russian language model in its registry. The adapter uses its DenseLM with the Russian Wikipedia corpus from `stomoniakov1921` by tttzqw with Gemini 4 Carbon (Wikipedia contributors, CC BY-SA 4.0), folding ё to е. It runs the original scoring, key permutations and shuffled refits on the unedited table output. No guesses enter. The five complete bodies pass. The three dispatches alone also pass, scoring −3.214 per letter against a best shuffled refit of −3.879. A shuffled negative control is underdetermined. These tests check the table’s fit. They cannot settle a particular correction.

## Credits and AI use

Craig Vander Galien directed the work. Claude reconstructed the table and proposed readings. Gemini checked the scans, the table and the printed parallels. OpenAI Codex collated the corrections, prepared the texts and ran the checks. All model reviews were internal. The contribution includes transcriptions and links to WBH scans preserved by the Internet Archive. No images are reproduced.
