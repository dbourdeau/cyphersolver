# srslips1907: slips of the Socialist Revolutionary Party, December 1907

Status: read in part, open avenues (254 of 375 cipher words, 67.7 %, counted word by word on 1 January 2027; write-up docs/srslips1907.html)

The class "read" (294 of 380 words), set by the relabelling of 1 January 2027, did not hold: 30 of the 294 are words that our own reading marks as probable, and README Conventions count a probable word as not read. See "Count of 1 January 2027".

IISG Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, inv. 743, images 92-97, 99-110, 130-139 (catalogue 11849). Scans: https://hdl.handle.net/10622/ARCH01038.743. No image is included here.

## Count of 1 January 2027
`words.py` applies `key.tsv` to every cipher word and compares it with `decryption.txt` (list: `words.tsv`). A word is read when our reading is sure of it and the key gives every letter. Two-way values of the key table are allowed (capital Р = ф or п, у = ы or ю, ц/ч, я for а, and a comma at the end of a word = ь or punctuation, which gives пароль on images 95 and 106). Abbreviations count as words: 26 of the words read are single letters.

| Words | |
|---|---|
| Read | 254 |
| Probable, mostly surnames | 55 |
| A letter supplied, left out or changed | 61 |
| Not read | 5 |
| All cipher words | 375 |

Changed in `decryption.txt` for this count: six words that the second reader read otherwise, without being sure, are now marked probable, as the other disputed forms were ({извоз}, {дем}, {ш-к}, {александров}, {пар} on image 99, {кронбергская} on image 92). {саханен} (93) follows the key; the form {сахаронн} had no stated reason.

The letter О. (ответ, answer), in clear, stands five times and is not counted. George Lasry's record counts 380 words. His transcription is ours, line for line but for one [?], so his agreement is a second opinion on the sense and not a second look at the slips. The earlier figure, 294 of 380, was the number of his words that stand in `decryption.txt`, our probable words among them.

## The same people on another slip of the folder
The strip of images 111-113 (`../psrfinland1907`, 15 December 1907) is in another cipher, a keyword with fractions, deciphered by Lance Skarada. Compared here on 1 January 2027:

| This group | The strip |
|---|---|
| 108: "{тюскю}", {савожник} (керава) {маннике} | "Тюсбю": сапожник Мянике |
| 108: poste-restante, нейти а. {бранд} | Poste restante: Веити; Брандт |
| 131: regiment 9 (= 2), {копысов}, {багенский} | orderlies of regiment II: Ник. Копюсов, Ив. Богенский |
| 131: regiment 9 (= 2), company 9 (= 2), богданов | company VI, regiment not repeated: Богданов |

Two ciphers and two solvers give what seem to be the same shoemaker, the same poste restante contact and two men of the same regiment. This bears out the letter key, and 9 = 2 in the figure key, from outside the slips. The names on our side were only probable readings. They are spelled differently on the strip. Богданов is a common name and stands in another company there, so he may be another man. No word was raised for the match: a parallel text with other wording does not count (ruling of 28 December 2026). It suggests Копюсов for {копысов} (у = ю) and Тюсбю for {тюскю}.

## Result up to 31 December 2026
**Decoded, not read** was the class then. The key is recovered, but no share of the text was claimed as read. Strict agreement of two readings on a sample: 52.0 % (64 of 123 tokens). The first reader's own count, not confirmed: 85.6 % of the words sure (327 sure, 49 probable, 6 places not read, all slips). The slips list contacts by regiment, company and ship (Gaidamak, Vsadnik, Avrora, Rossiya, the yacht Shtandart), lodgings, and passwords with their answers.

## Cipher
Letters are swapped in pairs: а-я, б-в, г-х, д-т, е-о, ж-з, к-с, л-м, н-п, р-ф, ц-ч, ш-щ, ю-у. ы stands for и, і for ы. Greek letters γ, β, ζ, ω are nulls; β may also mark a final ъ. An apostrophe stands for й, a comma inside a word for ь. Full table: `key.tsv`.

## Figures (added 29 December 2026, issue #5175)
The figures are swapped in pairs like the letters: 1 = 7, 2 = 9, 3 = 5, 0 = 6, and 4 and 8 stay. Tarruck Wheeler found it. On image 131 the companies of one regiment stand as 7, 9, 5, 4, 3. If they simply run 1, 2, 3, 4, 5, the key follows. The contributor sees 0, 1, 8 on image 132, which go on with 6, 7, 8. Of all ways to write 1 to 8 with eight different figures, 1 in 208 is reciprocal (8,732 of 1,814,400; counted again in the review). 2 and 6 do not stand in the list; their values come from the pairs.

Two places were not used for the key. Image 135 has companies 5, 4, 0, 1, which become 3, 4, 6, 7. Image 108 has three days, 93 (Thursday), 57 (Wednesday), 7 (Thursday), which become 25, 31 and 1. That is right for October and November 1907, Old Style, and for a few other months. In the review 30 of the 9,496 reciprocal keys gave a possible calendar there; the contributor counts 58 by a rule that is not given in full.

So "7th regiment" on the slips is the 1st and "9th regiment" the 2nd. The figures, except list numbers and those of image 138 (blurred by the writing on the back, by the contributor), are in `figures.tsv`, as written and with the key. `decryption.txt` keeps them as written. The key was run on our transcription. The scans were not compared, because the IISG image server did not answer. **One place does not fit:** image 104, see Remaining gaps. The words do not change.

## Test
The key was built on images 92, 93, 94 and 96 and frozen before the other slips were opened (`verification/`). On the 237 held-out words of four letters or more the mean trigram score is -2.916. The best of 2000 permuted keys gives -5.095.

## Second reading
The second reader is the same model as the first, working from the scans and `key.tsv` only (its notes quote about 15 plain words). The rule, with a random draw of images (seed 20261222), was hashed before any scan was opened. Images read: 107, 104, 131, 133, 101 (the repeat of 99), 92, 135.

| Second reading, sample | Value |
|---|---|
| Words sure and identical in both readings | 64 |
| Strict agreement, all 123 tokens (14 listed by reader 1 only) | 52.0 % |
| Same, on the 109 words both readers list | 58.7 % |
| Same, on the 72 words both call sure | 88.9 % |

This is far under the 95 % line, and the two readings support no share of the text as read: the slips were filed as *decoded, not read* then (bar of 95 %). Single names should not be quoted without a look at the scan. The 14 tokens are 13 one-letter labels, which reader 2 skipped, and one unread sign group.

Eight words are sure in both readings but differ (reader 1 / reader 2): печорин / печерин, шоссенной / шоссейной, чернышевск / чернишевск, гуревич / гурович (second place on image 131), команд / коман, бейков / бойков, активист / активисты, скатуден / скатудон. These were arbitrated after the comparison, by the second reader, on the scans. `decryption.txt` now gives the second form for these eight words and пятн. for a gap on image 104. (Чернышевский is the name meant; печерин may be Pecherin or Pechorin.) Forms still in dispute stay marked as doubtful, and count as gaps: {нет-ли} (first read петели, 104), {копысов} (копыков, 131), {заручевский} (скаручевский, 133), {тикумяки} (тискумеки) and {вержбицкий} (бержбицкий, 99). No rate or count was raised for any of this. `transcription.txt` is left as the first reader froze it. Word by word: `verification/second-reading-comparison.tsv`.

## Limits
- The freeze is local: a SHA-256 and a time on this machine, no outside time stamp.
- One reader (a model) made the full transcription and reading; the second reader, the same model, covered a sample. The transcription was made with the key known, so doubtful letters may lean towards the reading. No person has checked it.
- A first run of `decode.py` stopped on a missing corpus path before giving a score. One word on image 92, which is not held out, was then corrected in the transcription, and the measure was run once.
- After the measure: і = ы (frozen as и), comma = ь, N = null. у stands for ы in some words and for ю in others.
- The language model was trained on Wikisource texts that are not in the repository; `decode.py` takes their paths as arguments.
- The protocol's second count was not made as a separate held-out figure; the word counts above cover all slips.
- Surnames have no outside check, but for the few that the strip of images 111-113 seems to share. Ship names, streets and ordinary words carry the reading.

## Prior work
Catalogue entry 11849 had read two names. Nothing else found on 22 December 2026 (sources in `profile.json`). HCPortal cryptogram names (1,875) were searched too: nothing.

## Credit
Key of the letters and reading: Brice Dudout (PR #3176). Key of the figures: Tarruck Wheeler, with an AI model (issue #5175). The first two names: catalogue entry 11849.

## Transcription doubts
Only doubts that were settled on the scan by the second reader are listed here. The others are in "Remaining gaps": the archive's server refused every request on 1 January 2027 (403, also in a browser), so no scan could be opened again.

- печорин or печерин (107) - read: печерин; checked: image, decode, transcription; the two readings differed, settled on the scan
- шоссенной or шоссейной (104) - read: шоссейной; checked: image, decode, transcription; as above; `transcription.txt` was left as frozen, so the word counts as not read
- чернышевск or чернишевск (104) - read: чернишевск; checked: image, decode, transcription; as above
- гуревич or гурович (131, second place) - read: гурович; checked: image, decode, transcription; as above; `transcription.txt` was left as frozen, so the word counts as not read
- команд or коман (131) - read: коман; checked: image, decode, transcription; as above
- бейков or бойков (131) - read: бойков; checked: image, decode, transcription; as above; `transcription.txt` was left as frozen, so the word counts as not read
- активист or активисты (92) - read: активисты; checked: image, decode, transcription; as above; `transcription.txt` has no last letter, so the word counts as not read
- скатуден or скатудон (92) - read: скатудон; checked: image, decode, transcription; as above
- петели or нет-ли (104) - read: {нет-ли}; checked: image, decode, transcription; not settled, kept as probable
- копыков or копысов (131) - read: {копысов}; checked: image, decode, transcription; not settled, kept as probable
- скаручевский or заручевский (133) - read: {заручевский}; checked: image, decode, transcription; not settled, kept as probable
- тискумеки or тикумяки (99) - read: {тикумяки}; checked: image, decode, transcription; not settled, kept as probable
- бержбицкий or вержбицкий (99) - read: {вержбицкий}; checked: image, decode, transcription; not settled, kept as probable

## Remaining gaps
- 55 probable words, mostly surnames - blocker: workable; a person who reads Russian hands, on the scans; the clear lists of images 119-127 and 143-179 have not been compared
- 61 words in which the key gives another letter than the sense needs - blocker: workable; most need a look at the scan, to tell a slip of the writer from a misreading here; four were settled on the scan by the second reader (активисты, шоссейной, гурович, бойков), but `transcription.txt` was left as frozen
- 5 words not read (images 96, 99, 105, 134) - blocker: workable; the scans
- image 104, "from 4-5": with the figure key "from 4 to 3" - blocker: workable; plain figures for hours, or a misread place
- boat numbers on images 96, 138 and 139, not matched to known boats - blocker: workable; a list of the Baltic torpedo boats of 1907
- images 132 and 139: three lines and one figure that the contributor of issue #5175 sees on the scans are not in `transcription.txt` - blocker: workable; the scans

## Escalation
- [x] siblings: the other ciphers of inv. 743 have their own keys (psrfinland1907, psrofficers1907, psrarmylist1907, psrnotebook1907); the strip of images 111-113 names some of the same people (above)
- [x] clear-pages: no decipherment on the slips (all 28 images viewed for the catalogue entry, 21 December 2026)
- [n/a] known-keys: the key is recovered; one table reads every slip
- [x] print: nothing found on 22 December 2026 (sources in profile.json); HCPortal names searched, nothing; George Lasry's record of 27 December 2026 rests on this transcription
- [x] key-rebuild: the figures were added on 29 December 2026 (issue #5175); the letters are complete
- [ ] retry: the doubtful words on the scans, when the archive's server answers again

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [IISG, ARCH01038, inventory 743, names and addresses, December 1907](https://www.ww1ciphers.com/m/5305) (his count: 470 of 533 (deciphered)). The state was raised to read in part on this list on 31 December 2026, by the count of 294 of 380 described above.

State on 1 January 2027: read in part. His text stays in `ww1ciphers_lasry_texts/`; the page shows our own reading with its marks and links his record.
