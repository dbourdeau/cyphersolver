# Karakhan to Sheinman in Tiflis, 25 November 1920: who may enter Russia (catalogue 6821)

Status: read in part. 19 of 36 words (52.8%) stand exactly in the output of the key; every sentence can be followed.
Key state: recovered from this message alone.

Transcription, key, reading and translation: Vincent Johansson with Google Gemini, [issue #4566](https://github.com/dbourdeau/cyphersolver/issues/4566), MIT licence. These notes, `decode.py`, `profile.json` and five corrected groups are by the review, with Claude. No person has checked the letters or the reading.

[Transcription](transcription.txt) · [key](key.json) · [script](decode.py) · [output](decryption.txt) · [Russian](reading.md) · [English](translation_en.md)

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, [PDF p. 93](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=93): a radio telegram taken down at Toruń by Faustmann. Heading: no. 1944, 62 words, 26/11, 5h30, to Sheinman in Tiflis, "number one hundred and forty", code word SLEZA (ringed on the sheet), 11217. Close: 11217, 25 November 1920, no. 9500, Karakhan, and a remark that all this is in Russian letters. The operator wrote the Russian Morse letters in Latin form. The sheet has no gloss. The scan is linked, not copied.

## What it says

Karakhan approves that Sheinman refuses entry into Russia to representatives and couriers of the Italian, Austrian and other missions. Latvians and Lithuanians may be let in after an inquiry. Finns are to be refused, because they have not yet ratified the treaty.

The contributor gives these dates, not checked here: the peace with Latvia was ratified in October 1920, that with Lithuania in the same month, and that with Finland, signed at Tartu on 14 October 1920, on 31 December 1920. So on 25 November the last sentence was true.

## Key

The text stands in rows of 16 letters. The columns were sent in this order (counted from 0):

    0 11 15 6 12 5 8 2 4 7 10 14 3 9 1 13

11217 is taken as order 11 and 217 letters. The sheet has 216; one group, *wsni*, has four letters, and the missing one falls on the last place of the text. The order is not in any key file on main (searched on 28 December 2026). Found by a search over widths 7 to 34 with a model of Russian four-letter groups.

## Tests

- The review decoded the message with its own script and got the output printed in the issue, letter for letter.
- **A second reading of the sheet.** Before it looked at the effect, the review noted seven groups that it read otherwise than the issue. Put into the same key, they changed 16 letters, and several words became right that had been wrong: *так*, *и*, *ратификовали*, and nearly *предварительного*. The key was not fitted to these letters, so this speaks for it.
- Letter trigrams of the SWET texts (`targets/swet1921/texts`), score per letter: the key -3.24 with the issue's letters and -3.17 with the corrected ones; 3,000 random orders -4.40 on average and -3.97 at best; the best order one step away -3.35.
- A short climb of the review from random starts did not find the key (best -3.65); on shuffled letters it came to -3.70 at best. So a short search with trigrams is not enough here. The contributor's longer one found it.
- 217 letters stand on 16 columns, about 14 to a column.

## Transcription doubts

- *ükmie* (row 3, group 3) - read: ükmie, issue: äskmi; checked: image, decode.
- *dkset*, *chasnf* (row 7, groups 5 and 6) - read: so on the sheet, issue: akset, chosnp; checked: image, decode. The fifth letter of *chasnf* can be w.
- *brdrk*, *araai* (row 6, groups 1 and 4) - read: so on the sheet, issue: brark, aroai; checked: image, decode.
- *tcxtt* (row 3, group 4) - read: as in the issue; checked: image, decode. The sheet looks more like *dextt*; ц is wanted in *литовцам*.
- *saneo* (row 8, group 5) - read: as in the issue; checked: image, decode. It can be *sanco*; е is wanted in *предварительного*.
- 11217 at the close - read: 11217; checked: image, decode (217 letters fill the 16 columns). The last figure looks like 4; the heading spells *sem* (7).

## Prior work

None found by the contributor or in the catalogue entry. British intercepts (HW 12) were not searched. The entry had misread the opening of the sheet: *TERA* is *sleza*, *WOMIN* is *wwnri*.

## Remaining gaps

- 17 of 36 words with a wrong or missing letter - blocker: illegible (slips in sending or reception; one copy known)

## Escalation

- [x] siblings: one other SLEZA message to the same man is known, no. 157 of 30 November 1920 (catalogue 12141, PDF pp. 91-92, indicator 70412). The order of this message, tried on both transcriptions in `research/hunt_2026-12-22/wbh_a/transcripts/`, gives no text; by the indicator it has another order (70) and 412 letters
- [x] clear-pages: no gloss on p. 93
- [x] known-keys: the order is not among the key files on main
- [x] key-rebuild: done from the message
- [x] print: the Soviet diplomatic editions were compared by date, sender and volume for the catalogue entry (8 December 2026): no text of this telegram
- [x] retry: seven doubtful groups read again on the sheet and five taken over, 19 words instead of 16. A second reception of no. 1944, in the other parts of I.301.8.660, was not searched for
