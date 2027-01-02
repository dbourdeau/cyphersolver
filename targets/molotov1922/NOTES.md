# Molotov to Tashkent, No. 1071/CH, 1922: Party members for the trade unions (NARA 861.727/4, M316 roll 141)

Status: read (2 Jan 2027). 58 of 68 words (85.3%), ten holes, strict count. Key state: 66 of the 67 codes that occur have a value; code 23 is open.

Contributed by prinz / GPT-6.3 Astra: [issue #6195](https://github.com/dbourdeau/cyphersolver/issues/6195), 2 January 2027; [original edition](https://github.com/prinz-ai/historical-ciphers/blob/fd6f7376941da8c37c16b729ce303d33dc287d25/molotov-tashkent-1922/README.md). The transcription, the table, the reading and the English are used here under the MIT licence of this repository with the contributor's permission (issue #6195, 2 January 2027). Not a catalogue entry, and no lead of ours named it.

## The telegram

- NARA, RG 59, decimal file 861.727/4, microfilm M316 roll 141, [frame 106](https://catalog.archives.gov/id/604832431?objectPage=106), upper message. Typed heading: from Moscow to Tashkent, to the
  Turkbureau of the Russian Communist Party. Number 1071/CH, with the words NARIM DVA (the word TWO is typed above DVA; what it does is open).
- The sheet names Molotov as secretary, in clear and in English; it says that the signature was translated from Russian.
- The date on the American sheet is 4 April 1922. It is not the date of writing. Dispatch 183 of 19 April from Constantinople, which covers it, has radio messages received
  from 31 March to 17 April, and another sheet headed 4 April has messages of 22 and 24 February.
- The message below it on the frame (INTERNATIONAL THREE) has another address and number and is not part of this target.

All of this is from the contributor's edition. We did not open the frame.

## The key

`key.tsv`. Two figures stand for a letter, a unit of two letters, or a stop. The groups of five are only for sending: join all 770 figures and cut them in pairs.
Sixty-seven of the 100 possible codes occur.

- **The codes follow the alphabet.** Read from 53 to 99 and on from 00 to 52, the first letters run А Б В Г Д Е Ж З И К Л М Н О П Р С Т У Ф Х Ц Ч Ш Щ Ь Ы Ю Я, in alphabetical order except that Ь (49) stands before Ы (50)
  (`apply_key.py` prints them); the comma (83, before И) and the full stop (31, after Т) stand in their places as ЗПТ and ТЧК. The contributor used the order to settle the last values, so it is not an independent proof, but it is strong support for the table.
  Inside one letter the order is looser (ЛО before ЛИ, МО before МИ).
- **The raised figures.** Above group 153 (28382) the typist put 9, 9 and 8, which makes 29398. The end of the text is then СООБЩИТЕ ЦЕКА; without them it is СООБЩИ ТА Ц ТЕ. ЦЕКА stands a
  second time in the text with the same codes, 39 89.
- **Code 23** stands twice, in one word: ?ОТВЕТСТВУ?ЩИХ. The word needs СО at the first place and Ю at the second. One code cannot be both, and both have their own codes (24, 51), so 23 has no value here.
  The contributor looked at groups 99 (23062) and 103 (23478) again on 2 January 2027: both begin with 23, with no mark above the line.

How it was found, by the contributor's account: a search with Russian letter statistics and units of one and two letters taken from tables of the time, then the repeated numbers, the order of the first letters
and the raised figures. We did not repeat the search.

## The count

`words.tsv`; `python apply_key.py` counts. 68 words, stops not counted. Ten holes: СЕ[З]ДЫ, В[С]ЕРОССИИСКИИ, ПРОФСОЮЗ[О]В, НЕОБХОД[И]МЫМ, НЕ[ПА], ОБР[А]ЩАЕТ, ПРОФСЕЗД[О]В, [СО]ОТВЕТСТВУ[Ю]ЩИХ,
[ДО]КАЗАВШИМИ, ПОЛИТ[И]ЧЕСКУЮ. The same words or stems stand elsewhere in the text without the slip for СЕЗД, ВСЕРОССИИСКИИ, ПРОФСОЮЗОВ and НЕОБХОДИМО.

Ten codes occur once (10, 42, 44, 64, 66, 72, 80, 90, 92, 97), so their values rest on one word each and on their place in the order of the alphabet. Eight of the 58 sure words use one of them. Without these eight, 50 of 68
words (73.5%) would be sure, just under the bar. We count them as read, because each word is complete and common and the value fits the order.

## What it says

The unions are about to hold their congresses, and the All-Russian congress is due in April. The Central Committee wants them strengthened with firm Party members, above all under the New Economic Policy. The Party
organisations are to prepare the provincial and the All-Russian congresses with care and to put old members of proven loyalty on the governing bodies and in the delegations. They are to report what they have done.

## Earlier work and context

- No earlier decipherment was found by the contributor, who does not claim to be the first. We found no other copy or reading in this repository. HW 12, RG 457 and the Moscow file copy were not checked.
- The contributor points to two documents that we did not open. Politburo, 23 February 1922, item 4 (RGASPI, f. 17, op. 3, d. 271): a secret telegram is to go to the provincial committees about the delegations to the trade
  union congress. It is close in matter and may be the order behind this telegram; that is not proved. S. Radimova's bibliography (Moscow 1926, p. 68): the fifth congress was planned for April 1922 and moved to September.

## Transcription doubts

No image was opened in the review or for this write-up.

- 23 (pairs 246 and 256, groups 99 and 103) - read: 23; checked: image (contributor, twice), decode; the figures are clear, the value is not. Hole.
- 9, 9, 8 above group 153 - read: corrections of the 2nd, 4th and 5th figure; checked: image (contributor), decode; the same word ЦЕКА stands at pairs 130-131.
- 20 (pair 36, В?ЕРОССИИСКИИ) - read: 20, РО; checked: image (contributor), decode; 21 (С) is needed. Hole.
- 14 (pair 92, НЕ?) - read: 14, ПО; checked: image (contributor), decode; 13 (ПА) is needed. Hole.
- 72 (pair 320, ?КАЗАВШИМИ) - read: 72; checked: image (contributor), decode; ДО by its place beside Д, but it stands once. Hole.

## Remaining gaps
- code 23, twice in one word - blocker: open-codes; the two places need two different values
- code 72, the first syllable of ДОКАЗАВШИМИ - blocker: too-short; it stands once
- eight words with a letter left out or wrong - blocker: illegible; slips of the sender, the radio or the typist, on the only copy known
- the date of writing - blocker: needs-physical-access; the Moscow file copy was not seen

## Escalation
- [x] siblings: the message below it has another address and number; 511/CH is a separate military message and nothing shows that it is in this key (contributor). Our folders' notes name no other message of this file
- [x] clear-pages: the contributor saw the covering dispatch and the following sheet (frames 103 and 107) and reports no decipherment
- [n/a] known-keys: the table was recovered from the text itself; our other Soviet tables of 1921 are of other kinds and were not tried
- [x] print: the contributor found a Politburo minute on the same matter and no print of the telegram
- [x] key-rebuild: the order of the first letters was used to settle the values
- [x] retry: groups 99 and 103 were looked at again on the image by the contributor; 23 stays
