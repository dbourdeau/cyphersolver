# aleksandrovskij1922: Fort Aleksandrovskij to Orenburg, radio no. 303, 1 March 1922 (CAW-WBH I.301.8.664 part 4, PDF pp. 123 and 124)

Status: in progress. Decoded, not read: about 29 of 122 words by the strict count (23.8%). The opening and some phrases can be read.
Method: key recovered based on adjacent plaintext (twelve letters pencilled by the Polish bureau over the first row, then extended word by word).

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.664, part 4, [PDF pp. 123 and 124](https://web.archive.org/web/20200703144208id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=123), folios 542 and 543: a Polish intercept, written by hand, signed Starkiewicz, 17 March. The heading is in clear: Fort Aleksandrovskij to Orenburg, 1 March 1922; "powtoräetsä radtelegramma chtaöon Kirresp...", a repeat of a radiotelegram of 3 February 1922, no. 364; then the word "krasnyj", ringed in blue. штачон is probably the staff of the special-purpose units (ЧОН), Kirresp the Kirghiz Republic. The scan is linked, not copied.

[Transcription](transcription.txt) · [key](key.tsv) · [output](decryption.txt) · [reading](reading.md) · [translation](translation.md) · [words](words.tsv)

## Key

Groups of six figures, three pairs each; one pair is one letter, and common letters have several pairs. There is no additive. [key.tsv](key.tsv) has 43 values in three grades:

- B, 12 values: letters the bureau pencilled over the first row.
- C, 15 values: added by the contributor, each fits in two or more places.
- D, 16 values: added by the contributor from one clear word each. They are the weakest.

The 43 values cover 444 of the 537 pairs in whole groups; the bureau's twelve alone cover 277. Pair 00 (14 times) stands where ы, ь, ю or я is wanted and also as a filler. It is another system than the Krasnyj of 1920 (`targets/krasnyj1920`), although the word is the same.

## Test

- The clear heading has штачон Кирресп; the output has чон Кирресп in rows 123.03 and 123.04. The heading was not used for the bureau's letters.
- `python decode.py`: pairs with the same letter stand side by side in the ten by ten square 15 times; with the letters dealt anew 1.7 times on average and at most 8 times in 20,000 trials. The contributor saw this pattern while working and used it for some choices, so it is not a blind test.
- Long words rest mostly on the bureau's letters, for example nine of the twelve in предпочтение.

## Transcription doubts

An AI agent compared the transcription with the scan at 1,500 pixels across. Two groups are changed.

- 873861 (123.14, group 2) - read: 873861; checked: image; the contributor had 843861 and gave 873861 as the other choice.
- 978613 (124.13, group 2) - read: 978613; checked: image; the contributor had 928613 and gave 978613 as the other choice.
- 872836, 135974, 986777, 367587, 734800, 799198 - read: as given; checked: image. 4 and 7 look alike in this hand; the 7 has a stroke below.
- 25 groups with dots or a wrong number of figures - read: as written; checked: image. They are not decoded.

## Prior art

The bureau read the first row. `research/hunt_2026-12-23/wbh_x2/held.json` lists the sheet as held and solvable. The contributor found no reading in this repository or its issues on 27 December 2026. Print was not searched.

## Remaining gaps

- 38 pairs with no value (67, 37, 39, 96 and others) and the words around them - blocker: workable; most occur once or twice, 67 eight times.
- Rows 123.12 to 123.16 and 124.06 to 124.07 - blocker: workable; many rare pairs, perhaps figures.
- 25 damaged groups and the two gaps the operator marks - blocker: needs-physical-access; the telegram of 3 February, no. 364, or another copy is needed.

## Escalation

- [ ] siblings - no second message in this key is known; the other sheets of 1922 were not searched.
- [x] clear-pages - the pencil over the first row is the only one on the two sheets.
- [x] known-keys - the Krasnyj table of 1920 does not fit (hunt of 23 December 2026).
- [ ] print - not searched.
- [x] key-rebuild - 31 values added to the bureau's twelve.
- [ ] retry - not done.

## Credit

Tarruck Wheeler (Tarrucks), with Claude (Anthropic), issue #4481, CC BY 4.0: transcription, key and reading. Polish cipher bureau: the first twelve letters. No person has checked the figures or the reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.664/4, p. 123, 1 March 1922](https://www.ww1ciphers.com/m/15204) (his count: 175 of 224 (partially deciphered)). 74% of his words stand without brackets; our key on our transcription gives 53% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
