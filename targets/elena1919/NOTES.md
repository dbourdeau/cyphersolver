# Telegram 370 to Moscow, 10 November [1919]

**Decoded, not read · catalogue 9613.** The surviving Елена key gives two exact words, штабом and фронт, and two exact numbers, 9 and 12. That is **4 of 13 cipher units (30.77%), with 9 holes**. Five words in the proposed main clause each need a digit changed. Without those changes the cipher yields fragments. There is no exact word on the two strips set aside for testing.

The proposed sense is that headquarters of [Division] 9 received instructions from the [Revolutionary Military Council] of the 12th [Army] not to [allow passage] [across] the front. The receipt of instructions and the negation are in clear. The people affected and the final qualification remain uncertain. A nearby [mandate of 13 November](https://e.tsdahou.archives.gov.ua/static/files/106/1064010.jpg) concerns Alekseev and passage through the region. It does not identify the sender of 370.

[TsDAHOU, Kyiv, f. 1, op. 18, spr. 31](https://e.tsdahou.archives.gov.ua/file-viewer/23780), fol. 14, also numbered 15. The [face](https://e.tsdahou.archives.gov.ua/static/files/106/1064008.jpg) has six strips of mixed text below the address. The year follows the surrounding papers. Above the first strip a clerk wrote **Исправление последует** (“Correction will follow”). The note does not identify the errors. The [reverse](https://e.tsdahou.archives.gov.ua/static/files/106/1064009.jpg) has faint administrative writing.

[First pass](TRANSCRIPTION.txt) · [Collated tape](tape.txt) · [Strip by strip](strips.tsv) · [Key](KEY.tsv) · [Word alignment](raw.tsv) · [Russian](ru.md) · [English](en.md)

## Read after matching with key from external sources

Daniel Bourdeau pointed out that [telegram 974](https://e.tsdahou.archives.gov.ua/static/files/106/1064003.jpg) has a [separate handwritten reading](https://e.tsdahou.archives.gov.ua/static/files/106/1064002.jpg). After the clear НА, the tape gives 180 901 223 407. Joining across the printed triples gives 18 09 01 22 34 07 for Короп and a comma. The next 27 05 31 21 09 19 07 gives Глухов and a comma. This identifies two different groups for о. The handwriting also supports документ, евреев, инженеров and later денег. The [comparison](crosscheck.txt) records the literal tape spellings. The handwriting varies in punctuation and spelling. Much of the rest of the first pass on 974 is corrupt. It is a comparison document only.

The matches identify **Елена** in [file 48](https://e.tsdahou.archives.gov.ua/file-viewer/23797). I started with an earlier transcription and compared [23](https://e.tsdahou.archives.gov.ua/static/files/106/1064576.jpg), [29](https://e.tsdahou.archives.gov.ua/static/files/106/1064582.jpg) and [35](https://e.tsdahou.archives.gov.ua/static/files/106/1064588.jpg). Read pairs across the triples. The inverse gives 08 for a word end, 07 for a comma and 92 for a stop. At 95 the earlier transcription used a phrase about a crossing. I chose е on the training text from the letter row on 29. [Sheet 33, fol. 22, centre column](https://e.tsdahou.archives.gov.ua/static/files/106/1064586.jpg) gives direct inverse support for **95 = е** beside a faint phrase. [Sheet 38](https://e.tsdahou.archives.gov.ua/static/files/106/1064591.jpg) also gives 95 on the е row. These later checks changed no value. An internal review checked all 100 pairs and all ten digit values against the manuscript copies. The [published lookup](KEY.tsv) adds the inverse citation and numeral register. Replay checks both against the original test values.

The [numeral row](https://e.tsdahou.archives.gov.ua/static/files/106/1064592.jpg) gives И Ф Ю А З О С Ш Б Н for 1 2 3 4 5 6 7 8 9 0. Hence Б after the division gives 9 and ИФ after the army gives 12. The first agrees with a faint numeral in the heading. A [16 June order](https://www.docs.historyrussia.org/ru/nodes/454397-prikaz-voyskam-12-y-armii-o-sformirovanii-44-y-45-y-46-y-strelkovyh-i-9-y-kavaleriyskoy-diviziy-16-iyunya-1919-g) links the 12th Army and the formation of the 9th Cavalry Division. It cannot verify this November instruction.

## Other uses of Елена

The two sheets addressed to Mokhovaya 7, formerly catalogue 9614, use this key too. On [image 3](https://e.tsdahou.archives.gov.ua/static/files/106/1064556.jpg) the last three pairs give про. [Image 5](https://e.tsdahou.archives.gov.ua/static/files/106/1064558.jpg) continues шу, then давать. Later runs give коростень_вагон_ and карпенко. The [complete comparison](korosten.tsv) follows the earlier collation of both forms. It joins нуль at the top to 8 on the next line as 08, excludes a cancellation and marginal strokes and leaves the notation after вагон open. The numeral readings of ф. с. н. and а а. are tentative. In particular, 09 in 3.08 could be 00, and 74 and 31 in 5.03 are uncertain. No instance of 95 decides between its two uses here.

This telegram failed to beat a shuffled refit on its own. It stays here as evidence of the same key, with no separate reading claim. Neither that telegram nor 974 contributes a word to the count or a token to the validation of 370.

## What the internal test showed

The first transcription used the catalogue's suggested opening. I separated strips 5–6 before key trials and fixed the lookup, 95, the carry from strip 4 and the scoring program before testing. [Checksums](frozen/FROZEN.sha256) preserve these inputs. There was no public registration. The unpadded run uses every visible digit and returns a boundary followed by **реяоенсояет_анть,с?**. No complete word of three or more letters matched the reference vocabulary. No complete cipher word on the reserve is claimed as an exact prediction.

The first-pass within-word trigram score was equalled or exceeded in 170 of 10,000 permutations of single-letter cells and 58 of 10,000 when preserving the vowel pattern as well. Both controls keep the homophone counts, repeats, non-letter cells and boundaries. These scores are descriptive. The reserve contains few words. The second occurrence resembles the first council stem at nine of eleven positions, with eight pairs different between occurrences. Only 72 and 87 were unseen pairs in the first four strips. That comparison came after looking at the output. The two wrong letters are both 46. This is evidence for the key, with little independent leverage on the exact wording.

A second internal check shuffled the pairs of the unpadded tape with the lengths of the ten letter runs fixed. The eight intact runs give four dictionary words of at least five letters when allowing one digit change per word, at most five repairs overall. Only фронт is exact in that vocabulary. The other three are дивизии, армии and через. Of 10,000 shuffles, 0 matched four such words with repairs and 7 matched the one exact word. The shuffles could score even on the two tail fragments. This retrospective test supports the key match. It does not establish the restorations.

The stock validator lacks a Russian model. With the existing Russian adapter the whole unrepaired text and control are both too short. No statistical validation pass is claimed.

## What counts as read

Only units 2, 4, 7 and 10 count. The period key supplies every sign of штабом and фронт and the two numeral groups. Neither of the ordinary words depends on 95. The neighbouring telegram and the June order support the system and context only. Clear words, however helpful, stay outside the count. The prefix and final И each count as one unresolved unit of unknown extent. The five proposed repairs below and the next two damaged words all count as holes. Square brackets mark supplied letters or uncertain text. The English brackets the corresponding words. Clear spelling uses modern И for І.

| Word | Pair on tape | Possible intended pair | Reason |
|---|---|---|---|
| 3 | 33 across 193 300 | 63 or 39 | дивщзии gives дивизии with и |
| 5 | 13 in 132 | 16 | ревоенаовета gives ревоенсовета with с |
| 6 | 33 across 743 379 | 63 or 39 | армщи gives армии with the same change as word 3 |
| 8 | 80 in 808 | 86 | пропустать gives пропускать. Alternatively 89 to 79 in 808 980 gives пропустить |
| 9 | 23 in 230 | 26 | череч gives через before фронт |

The tape clearly prints the disputed digits. None of these five proposals corrects a scan reading. In the proposed direction **intended → printed**, 63 → 33 twice, 16 → 13 and 26 → 23 lose a 6 to a 3, and 86 → 80 loses a 6 to a 0. The second council form would need 45 → 46 twice. Thus all seven differences can involve 6. The first 74 printed digits on strips 1–3 contain no 6. Together with the clerk’s note, the pattern suggests copying or transmission damage. It depends on choosing 63 over 39 twice and пропускать over пропустить. It cannot decide those choices or identify the cause. The second council form supplies 90 = с at the position of the proposed с in the first.

The spelling ревоенсовет with a single в between е and о is retained in the conjecture. The more usual реввоенсовет requires another letter. The single form occurs in a [printed heading for February 1920](https://bolshevick.org/teoriya-i-praktika-bolshevizma/lenin/51.pdf#page=147). That editorial heading is weak evidence for a particular clerk's spelling.

## Transcription doubts

A second internal transcription, made before seeing this reading, agrees on all 149 visible digits. The five changes from first pass to collated tape are image corrections. They are separate from the proposed changes to what was transmitted.

- ЦЯКА, 9, 12 .5 (heading) - read: tentative throughout. Checked: image, decode, transcription. The archive survey also doubts the division number. Б supports 9. No service time is inferred.
- Prefix (strip 1) - read: КАПЯЦ-. Checked: image, decode, transcription. The third letter has the faint right leg of П in ПОЛУЧЕНО. Compare the central stem of Т in ШТАБА. Pencil Капец may repeat it. Its function is unknown.
- 613 and 1[5]0 (strip 1) - read: 513 and 150. Checked: image, decode, transcription. Both tops have the flat bar of 5 as in 502. The first pass agreed with the catalogue on 613.
- 246, 086 and 760 (strips 3 and 4) - read: 245, 085 and 750. Checked: image, decode. The same flat bar contrasts with the rounded 6 in 768.
- 268 and [96]8 (strip 4) - read: 266 and 968. Checked: image, decode. The last digit of 266 has the disconnected upper arc of 6 in 246 on strip 5. A pencil stroke crosses 968. The blind comparison confirms the shapes in 968, 490 and 980.
- 046, 246 and ПРОШЕДШИ[И] (strip 5) - read: retain both sixes and apparent final И. Checked: image, decode. Both tops curve. Changing both sixes to fives would conveniently supply в twice.
- [cut]74 and И (strip 6) - read: [?]74 and И. Checked: image, decode. The 7 touches the edge. The edge mark [?] denotes possible loss. The strip output takes the digits as seen and leaves a final 8 unpaired. Only the word alignment and its validation input assume one lost position. It restores the last 08 separator without supplying a letter.

## Remaining gaps

- 370.1 - blocker: too-short. The opening letters have no secure function. Extent unknown.
- 370.3 - blocker: too-short. The printed 33 gives щ. Two one-digit changes can give и and no correction survives here.
- 370.5 - blocker: too-short. The repeat suggests с in place of а, without confirming the transmitted word.
- 370.6 - blocker: too-short. The second 33 also gives щ. No parallel supplies the intended group.
- 370.8 - blocker: too-short. The two verb forms cost one digit each. There is no parallel to distinguish them.
- 370.9 - blocker: too-short. Context suggests з for the second ч. No corrected copy confirms it.
- 370.11 - blocker: too-short. Both 46 pairs give я. Two proposed changes in a single word stay a hole. No parallel confirms them.
- 370.12 - blocker: illegible. With one lost figure, 13 8? 74 20 79 gives а·мии. Pair 82 would supply р. No trace fixes the lost figure or the extent of the loss.
- 370.13 - blocker: too-short. И gives 1 on the numeral row and could instead be a clear conjunction. There is no continuation. Extent unknown.

## Escalation

- [x] siblings — Compared the handwriting for 974 and both Korosten forms. The messages differ from 370.
- [x] clear-pages — Screened all 42 images of file 31 including the reverse and the retyping list. No corrected copy identified.
- [x] known-keys — Compared the Kharkiv alphabet, Дуб, Час and the Izium substitution. Only Елена reproduced the place names and boundaries.
- [x] print — Checked the collections and indexes in [the search record](PRIOR_ART.md). A Moscow receipt and unindexed copies remain unchecked.
- [x] key-rebuild — Recovered place-name pairs, checked the spelling and number registers and examined the variant sheets on images 30–34 and 38–39. Changing 46 throughout lacks support from the table.
- [x] retry — Compared all digit impressions by shape on the original image. Examined one-digit alternatives in context and tried the final strip with and without an unknown position.

## Reproduction

Run from this folder with Python 3.10 or later. The generic replay omits the prefix without a key value from its denominator. The word alignment includes it. Escapes in the replay preserve Cyrillic letters and figures for the ASCII comparison. The local checks also compare the Russian text directly.

~~~sh
python replay.py
python ../../docs/_replay.py elena1919 --check
python control.py --check
python control.py --974 --check
python crosscheck.py
python matched.py
python validate_ru.py --json
python validate_ru.py --control
shasum -a 256 -c SHA256SUMS.txt
~~~

## Credit

Craig Vander Galien, key match and proposed reading. Daniel Bourdeau located the document and the parallel to 974. Credit to TsDAHOU for the scans, to the compilers of Елена and the unidentified contemporary decipherer of 974, to the previous Kyiv transcribers, and to tttzqw, Gemini 4 Carbon and Wikipedia contributors for the Russian sample in stomoniakov1921. The adapter and Cyrillic escapes follow kravtsov1919, kwadrat1921, kubaniec1920 and trud1920.

AI disclosure. OpenAI Codex transcribed the images, compared keys, interpreted the texts, translated the reading and ran the tests. Google Gemini supplied a blind transcription, the archival lookup audit and matched controls. All model reviews were internal.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Cavalry division headquarters to Organizational Bureau of the Central Committee, Moscow, 10 November 1919](https://www.ww1ciphers.com/m/4022) (his count: deciphered). 44% of his words stand without brackets; our key on our transcription gives 44% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
