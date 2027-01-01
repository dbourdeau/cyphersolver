# RAK to 6HG, 14 December 1921: bands near Uman and Chigirin (catalogue 12236)

Status: read in part. 59 of 71 words (83.1%) stand in the output of the key without a repaired letter; the sense is clear.
Key state: recovered from this message alone.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Transcription, key, reading and translation: Tarruck Wheeler with Claude (Anthropic), [issue #4516](https://github.com/dbourdeau/cyphersolver/issues/4516), CC BY 4.0. These notes, `decode.py` and `profile.json` were written by the review with Claude. No person has checked the figures or the reading.

[Transcription](transcription.txt) · [key](key.json) · [repairs](repairs.tsv) · [script](decode.py) · [output](decryption.txt) · [Russian](reading.md) · [English](translation_en.md)

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.664, part 3, PDF [p. 114](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=114) and [p. 115](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=115): one relay from Brest on two sheets, "I. 98" and "II. 98", 161 groups. Station RAK to 6HG, taken down at Brest on 14 December 1921 at 08:30. The heading says that this is part 2; the text begins and ends inside a sentence. The bureau wrote "Kwadrat" beside the heading and left no gloss. The scan is linked, not copied.

## What it says

A report on bands in Soviet Ukraine. A regiment searched a district and found no band. Fifteen men on foot raided the guard of the 2nd cavalry regiment at Geryasanovka, six versts east of Uman, took five machine guns and got away; a squadron went after them on 12 December at seven o'clock. Near Chigirin two dozen people or so were held on suspicion of banditry in the Tsvetna forest.

- The night of the raid stands as 21/12. That is later than the reception, and the pursuit is dated 12/12; the night to 12/12 is likely. The text is left as it stands.
- *Герясановка* is what the key gives. The contributor compares the village Гереженовка (Herezhenivka), about 8 km east of Uman.
- *два [пять]*: 25th regiment, or another number; the figure there is repaired. *двб два*: probably 22.
- *Цветнянского* is compared with Цветна (Tsvitne) near Chigirin.

## Key

Each group is three two-figure numbers. Ten numbers are markers, 83 58 52 93 55 21 08 47 38 28, always in this order; one stands after every 8 to 12 letters. The other 29 form a strip:

    59 85 53 78 56 11 02 99 23 69 36 81 37 06 27 95 63 88 07 48 77 10 98 24 75 89 26 03 44

The strip lies under an alphabet of 29 places (а б в г д е ж з и к л м н о п р с т у ф х ц ч ш, two open places, я ы ь). In the run closed by 93, 59 is а; at each marker the strip moves on by one letter. So one order of 29 numbers and one rule give all 290 values.

This is not the Kwadrat rule of `targets/kwadrat1921` (subtraction inside the group), and that table does not read it.

How it was found: ten numbers come back only once in about 110 numbers and always in the same order; numbers from runs of the same row repeat like plain Russian; a search over table layouts with a four-letter model gave the first words, and the strip followed from them.

## Tests

- The review decoded the message with its own script: 44 runs, the same letters as in the issue.
- 428 of 441 letter numbers give a letter without a repair, and 59 of 71 words stand whole. Two markers (83 and 55) are restored from their fixed order; without that, three more words break (*караул*, *Кременчугскии*, *губучасток*).
- Review, letter trigrams counted on the SWET texts of `targets/swet1921/texts`, score per letter: the key without repairs gives -2.82; 1,000 random orders of the strip give -4.71 on average and -4.39 at best; a hill climb on the same figures with the letter numbers shuffled reaches -3.98 to -4.12 (four runs). So a wrong key does not give this result.
- About 15 letters stand on each place of the strip (441 on 29), and each place is used in several rows. The key is well supported.
- Uman, Kremenchug and Chigirin were not put in; they come out of the figures.
- `ru_validate.py` (docs/_validate.py with a Russian model; `validation.tsv` has every number put back to the row closed by 93, repaired numbers left out): the key -2.99 a letter, the best of 200 random keys -5.17, the best key fitted to shuffled numbers -4.35. Verdict: pass; the negative control fails, as it should.

## Repairs

`repairs.tsv` has 14 groups with 15 changed or restored numbers, and one dotted number. All changes are the contributor's, made from the sense of the word or from the row of the markers. The contributor looked at each place three times: the sheet has the figures as copied. In the count the words that hang on them are holes.

## Prior work

None found: the catalogue entry (checked on 23 December 2026) and the contributor's search.

## Transcription doubts

- .02875, .87763, 0656006 and 9503.. - read: 03 28 75, 78 77 63, 06 56 06 and 95 03; checked: decode, and by the contributor on the image.
- the figures of the other repaired groups - read: as on the sheet; checked: image (by the contributor), decode. The review did not compare the figures with the scan.

## Remaining gaps

- 12 of 71 words with a wrong, missing or doubtful letter, among them the first and the last - blocker: illegible (slips in sending or reception; one copy known, and part 1 of the message is not known)

## Escalation

- [x] siblings: no other message in this system is known; `targets/kwadrat1921part4` and `targets/seriesg1922` use other systems
- [x] clear-pages: no gloss on the two sheets or on pp. 112-117 (catalogue entry)
- [x] known-keys: the Kwadrat and Series G keys do not read it
- [x] key-rebuild: done from the message
- [x] print: one web search for the raid (28 December 2026) found no printed account; no edition of these intercepts is known
- [x] retry: the contributor looked at each repaired place three times and the figures stand so on the sheet. Part 1 of the message or a second reception, in I.301.8.664 or 665, was not searched for
