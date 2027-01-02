# moroz1922: three radiograms of the Black Sea intelligence line, Sevastopol, January and February 1922 (catalogue 12174 and 12175)

Status: read in part. No. 283 is read (25 of 26 words exact); no. 300 is read in part (3 of 10 exact, the rest on corrected letters); no. 227 is decoded, not read (7 of 17). Together 35 of 53 words (66.0%).
Method: key recovered from ciphertext-only (Vincent Johansson with Google Gemini, issue #4181, 26 December 2026).

## The documents

Polish intercepts, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.665, parts 2 and 3. The scans are linked, not copied.

| No. | Date | From and to | Copies | Groups |
|---|---|---|---|---:|
| 283 | 12 February 1922 | Moroz, Sevastopol (REG), to the intelligence directorate, Kharkiv (HRK) | part 2 [p. 21](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=21), [p. 22](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=22); part 3 [p. 77](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=77) | 50 |
| 300 (cat. 12174) | 15 February 1922 | the same | part 3 [p. 74](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=74), [p. 75](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=75), [p. 76](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=76); part 2 [p. 23](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=23), [p. 24](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=24), [p. 25](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=25) | 20 |
| 227 (cat. 12175) | 18 January 1922 | Guskov, commissar of the communications service (FIV), to Novorossiysk, for Moroz (FIK) | part 3 [p. 78](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=78) | 38 |

[Transcription](transcription.txt) · [key](key.tsv) · [output](decryption.txt) · [words](reading.txt) · [reading](reading.md) · [English](translation.md)

## Key

A group of six figures is three pairs. 01 to 27 are the 27 letters а б в г д е ж з и к л м н о п р с т у ф х ч ш щ ы ю я in alphabetical order; 28 to 54 are the same letters again (n + 27). All other pairs are nulls and may stand inside a word: 00, 63, 75, 79, 84, 89, 92 and 95 occur. ё, й, ц, ъ, ь and э are not written (нашеи for нашей, ест for есть). `python decode.py` writes the output for every copy.

ф does not occur; its place follows from the order. No other folder of this repository has this table. `targets/karmen1922` (the same archive file, February to May 1922) also uses pairs and nulls, but its alphabet is mixed.

## Control

`python targets/moroz1922/control.py` (review, 26 December 2026): 5,000 random orders of the 27 letters, scored by three-letter runs from the Russian readings of other folders. None is as good as the alphabetical order, for each telegram apart: z 11.9 (no. 283), 5.5 (no. 300), 10.0 (no. 227). Of the 27 shifts of the alphabet, this one is the best in all three. The contributor's own test (10,000 orders) gives the same result.

The groups of nos. 300 and 227 are the same as in the catalogue's own transcription of 22 December 2026, made before the key was known.

## Reading

`python count_reading.py` counts whole words, and checks that each stands in the output of the key.

- **No. 283**: Moroz has two motor sailing vessels that can enter all foreign ports of the Black Sea. If there are people to be taken across, and errands, he asks to be told; he will delay the departure. One letter is corrected (за[д]ержу: 92 for 32). `gromowoj` stands in clear inside the text and is not explained. The contributor looked at the three sheets again: it is written in Latin letters in the same place on all three (185200 gromowoj 220643; `gromow.j` on part 2 p. 21), in the same way as the stop word `toek`.
- **No. 300**: on this day a person was sent through Sinop to Constantinople. The sense is clear, but the cipher clerk made many slips, and the same slips stand in all or most of the six copies: 23 for 33, 32 for 42, 30 for 38, 03 for 08, 40175 for 401745. щ (24, 51) stands twice for ч. The name Зевров and the letters тщв before it are doubtful: "тщ В. Зевров" (comrade V. Zevrov) or "тчк" (stop) and a name.
- **No. 227**: "Let me know how to deal with our unit" can be read near the end. Before it stand "safely" and two numbers, probably 260 and 280, with letters lost in the reception.

## Transcription doubts

- 270733 (no. 283, group 6) - read: 270733; checked: image (contributor), decode; part 3 p. 77 has it, part 2 p. 22 has 270723.
- 011241 and 054001 (no. 283, groups 9 and 15) - read: 011241, 054001; checked: image (contributor), decode; p. 22 has 012241 and 051001.
- 461341 (no. 300, group 19) - read: 461341; checked: image (contributor), decode; part 3 p. 75 has 361341, which gives the right letter и. The reading marks it as corrected.
- 04415, 24041, 41809 (twice), 01849 (no. 227) - read: five figures; checked: image (contributor), decode, catalogue transcription; one figure is lost in each.

## Prior art

None found. The catalogue search of 22 December 2026 found no reading; a web search on 26 December 2026 found nothing on these telegrams. The Polish bureau's pencil notes on the sheets are trials with other tables (Series G and Kwadrat) and give no words (contributor; the examples were not checked in the review). The printed documents on Soviet intelligence were not searched.

## Remaining gaps

- No. 300, the doubtful name (three words) and the four words with corrected letters - blocker: too-short; the slips stand in all six copies, so they are the sender's, and there is no second message with the name.
- No. 227, five groups that lost a figure and the words around them - blocker: illegible; only one reception is known.
- `gromowoj` in no. 283 - blocker: no-key-material; a clear word without explanation.

## Escalation

- [x] siblings - nos. 283, 300 and 227 read with one key; parts 2 and 3 of the file were paged for further copies (contributor, and the hunt of 23 December 2026).
- [x] clear-pages - pencil trials only.
- [x] known-keys - the Karmen table gives no words (hunt of 23 December 2026).
- [x] print - web search, nothing found; printed document collections not searched.
- [x] key-rebuild - complete but for ф.
- [x] retry - all copies compared.

## Credit

Vincent Johansson (OrjanLax345), with Google Gemini, issue #4181 (MIT licence): transcription, key and reading. Daniel Bourdeau: catalogue entries 12174 and 12175. Johansson chose the target and looked over the results; Gemini did the transcription, the key and the scripts. Edition, count and control in this folder: review with Claude. CAW-WBH: the scans, not licensed with this folder. No person has checked the reading, and the review did not compare the figures with the scans.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station reg to Kharkov, 17 February 1922](https://www.ww1ciphers.com/m/2975). 60% of the words of his text stand without brackets. Our own key on our own transcription gives 60% letter for letter. State kept: the document has no text of its own in our profile.

## Date of no. 300 (2 January 2027)

George Lasry (R0493) asks for 17 February 1922: the heading reads "17/2 1525", sent 17 February at 15.25. The catalogue entry (12174) has the text dated Sevastopol 15 February and sent on 17-18 February. Both are given now; the scan was not looked at again.
