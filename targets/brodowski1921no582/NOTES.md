# Brodowski to Chicherin, Berlin to Moscow, nos. 582 and 586, 29 June 1921 (catalogue 9019 and 9016)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part: no. 582, 104 of 116 words (89.7%); no. 586, 29 of 37 words (78.4%).
Key state: known. Letter table of Craig Vander Galien, unchanged; column order 028, the same for both messages.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Polish intercepts, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, [part 3](https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf): no. 582 on PDF pp. 73-75 (handwritten) and p. 45 (typed, the whole message); no. 586 on p. 66 (handwritten) and p. 44 (typed). The scans are linked, not copied.

No. 582: [transcription](transcription-582.txt) · [typed copy](transcription-582-typed.txt) · [output](decryption-582.txt) · [Russian](reading-582.md) · [English](translation-582.md)
No. 586: [transcription](transcription-586.txt) · [typed copy](transcription-586-typed.txt) · [output](decryption-586.txt) · [Russian](reading-586.md) · [English](translation-586.md)
Both: [letter table](key.tsv) · [order and frame](key.json) · [figures taken from the typed copies](collation.tsv) · [script](decode.py)

## What they say

No. 582 continues no. 581 (`targets/brodowski1921no581`) on the crisis of the Polish government: the National Democrats go into open opposition, and Witos, not Piłsudski, has led the events.

No. 586 passes on a message of Krasin about the insurance of cargoes. Lezhava wants the order against insurance cancelled; Krasin thinks that insurance is no longer needed. The word *azapol* after "no. 176" is probably *а. Зарх*: the letter *а* of the trade mission's numbers and the signature Zarkh (proposal of the contributor, 27 December 2026). No. 604 has the same formula letter for letter (*185 а. Зарх*, `targets/swet1921/texts/604`), and no. 598, signed Zarkh, refers to "our no. 176 of 29 June" (`targets/swet1921no598`). *А* and *за* stand in the output; *р* and *х* need 03 and 09, where the copies have 93 or 33 and 08 or 07. Each is one figure away, but neither copy has the right figure, so the word stays a hole.

## Key

Pairs of figures stand for letters and syllables (`targets/swet1921/key.tsv`, not changed). Then the figures are written in 29 columns and sent column by column. The frame is the usual one: an opener, a counter after every 25 groups, five indicator pairs in the third figures of the first ten groups, and two groups before the last one that repeat the length and the key number (998, 346; 028).

In each message one group was lost on the air; the counters show between which 25 groups. The exact place inside that stretch is the choice of the contributor.

The contributor found the order from no. 582 alone and then used it on no. 586 without a change, where it gives Russian: a fair test.

## What was checked

- The review built both messages again with its own script. The output is the contributor's, letter for letter, with and without the typed copies.
- 104 of 116 words of no. 582 and 29 of 37 of no. 586 are exact by a script (with *девятаго*, an old spelling that the key gives; it was counted as a hole until 27 December 2026) (the issue says 72 of 84 and 26 of 34; it counts in another way). *azapol* counts as a hole. Without the typed copies there are fewer exact words: they correct 11 and 8 figures.
- David Oranchak copied the handwritten no. 582 separately. That copy differs from this one in five groups only (87789, 03910, 01720, 01324, 25540 here), and the typed copy supports this one where it can be compared.
- The contributor compared the figures under the words in brackets with both copies on the scans (27 December 2026) and reports no error of transcription.
- The review did not compare the figures with the scans.

## Prior work

[David Oranchak](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) published order 028 on 21 December 2026, found on another wire (no. 593, catalogue 9173), and a partial reading of no. 586. No. 582 is listed there as not read. The two orders agree except for the last two columns, which stand the other way round there (2 5; here 5 2). With 2 5 these two messages lose sense in many places, so 5 2 is right. The order is therefore not new, but the contributor did not know that page (stated on 27 December 2026), and the reading of no. 582 is new.

## Transcription doubts

- the 19 figures in collation.tsv - read: as in the typed copy; checked: decode; chosen where the handwritten and typed copies differ, and in favour of the typed copy each time.
- lost group of no. 582 before body group 110, and of no. 586 before body group 10 - read: ?????; checked: decode.

## Remaining gaps

- no. 582: 12 words with a wrong or missing letter, five of them in the lost group - blocker: illegible (the wrong figures are clear in both copies, by the contributor's check: errors on the air or in the copy)
- no. 586: 7 words with a wrong or missing letter, four of them in the lost group, and *azapol* - blocker: illegible (as above)
- the lost group in each message - blocker: illegible (not received)

## Escalation

- [x] siblings: no. 581, no. 583, no. 585 and wire 593
- [x] clear-pages: only the headings are in clear
- [x] known-keys: letter table of swet1921
- [ ] print: *Dokumenty vneshnei politiki SSSR* IV, said by the contributor to have neither text; not checked in the review
- [x] key-rebuild: order 028
- [x] retry: the words in brackets on enlarged images (contributor, 27 December 2026)

## Provenance and licence

Transcriptions, order, readings and translations: Vincent Johansson (OrjanLax345) with Google Gemini, issue #4385, MIT licence. Letter table: Craig Vander Galien, `targets/swet1921`. Earlier publication of the order: David Oranchak. Catalogue entries: Daniel Bourdeau. Edition and count: review with Claude. No person has checked the reading.
