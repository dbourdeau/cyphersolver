# Russian Legation, Peking 1900: figure code 1, tests with four printed or known texts (26 December 2026)

**Not read. No codegroup value is proposed.** Lead: "Russian Legation Peking, May-June 1900, figure code" (PAAA RZ 201/18497). A record of what was tried, so that it is not repeated.

## Credit

George Lasry, [The WWI Cipher Repository](https://www.ww1ciphers.com/code/russian-legation-1900): the transcriptions, the cut into units of three figures, the finding that one code with homophones served for the whole period, and the identification of two telegrams with texts printed in *Krasny Arkhiv* 14 (1926). His transcriptions are linked, not copied.

| Page | Units | Text used |
|---|---|---|
| [image 686](https://www.ww1ciphers.com/message/paaa-rz201-18497-img686), 7 June | 193 | *Krasny Arkhiv* 14, no. 6, p. 12 (his identification) |
| [image 705](https://www.ww1ciphers.com/message/paaa-rz201-18497-img705), 9 June | 48 | *Krasny Arkhiv* 14, no. 9, p. 14 (his identification) |
| [image 663](https://www.ww1ciphers.com/message/paaa-rz201-18497-img663), 4 June | 120 | the joint telegram of the ministers, as read in the letter cipher (`targets/giers1900`): a guess, which he calls possible, not proven |

## Method

Each unit covers one to eleven signs of the text, in order, with nothing skipped. The score rewards a unit that covers the same letters everywhere it occurs (`align.c`). Controls: the units of a telegram in shuffled order, with the same search effort.

## Results

| Test | Result |
|---|---|
| 686 and 705 with their printed texts | passed: -2366.5 against -2387.0 for the best of 200 shuffles, p = 0.005 |
| 663 with the joint telegram | **failed**: p = 0.18 against 200 shuffles, 0.049 against 60 other Russian texts (threshold 0.005) |
| the same without its opening words | **failed**: p = 0.15 |
| [673](https://www.ww1ciphers.com/message/paaa-rz201-18497-img673) with the joint telegram (second round) | **failed**: p = 0.46 |
| key from 686 alone, tried on 705 | **failed**: 5 of 16 shared units agree; best of 200 shuffled keys 7; p = 0.20 |

- The first line supports George Lasry's identification of the two texts by a separate route: the order of the units.
- It does not give a key. Over 40 searches only 12 of 193 units get the same letters at least half the time. On simulated codes of the same size the program finds 22 to 39% of the values.
- **A warning:** single alignments look convincing (*ение*, *что*, *не*), because the method prefers word limits. They change from one search to the next.
- For 663 the length fits (3.0 letters a unit, as in the other two), and nothing else does. In simulations the test found the right text in 18 to 20 cases of 20, with up to 10% of the words replaced. The telegram to St Petersburg may still carry the request in other words.

## Second round: a fourth text and three more telegrams

*Krasny Arkhiv* 14 also prints, as no. 5 (p. 12), a telegram of Giers of 14 (27) May: 897 letters, so about 300 units at the rate of the two matched telegrams. The rule was fixed before the pages were opened: a telegram is kept only if its length is within 20% of the forecast.

| Telegram | Units | Tried for | Outcome |
|---|---|---|---|
| [image 620](https://www.ww1ciphers.com/message/paaa-rz201-18497-img620), 28 May | 35 | no. 5, about 300 expected | ruled out by length |
| [image 621](https://www.ww1ciphers.com/message/paaa-rz201-18497-img621), 28 May | not opened | no. 5 | addressed to the Consul in Tientsin: figure code 2, by George Lasry's division |
| [image 656](https://www.ww1ciphers.com/message/paaa-rz201-18497-img656), 4 June | 270 | joint telegram, about 122 expected | ruled out by length |
| [image 673](https://www.ww1ciphers.com/message/paaa-rz201-18497-img673), 4 June | 123 | joint telegram, about 122 expected | length fits, alignment failed: p = 0.46 |

No telegram was found for no. 5. The volume begins on 28 May, the day after its date.

## What would help

The exact text of one more telegram in this code that is in the volume. *Krasny Arkhiv* mentions a telegram of Giers of 23 May (5 June) without printing it; the Russian foreign ministry archive was not consulted.

## Notes by Andrew Sabo, 26 December 2026

Posted on PR #4266, CC BY 4.0. Work on the same two telegrams and [image 663](https://www.ww1ciphers.com/message/paaa-rz201-18497-img663), done separately. The match of the texts is George Lasry's. Nothing here is a reading, and nothing was run again by us. The post calls the telegram of 9 June image 706; the table above has it under image 705.

- **Stops.** Three units fall at the end of sentences in the printed text: 390 at four places, 881 at two and 384 at one.
- **Not alphabetical.** For 268 groups paired with a Russian value, the number of the group and the alphabetical order of the value have a rank correlation of 0.05 (p 0.44). So it does not look like a one-part code, and neighbours do not help.
- **A lead.** 916 or 842, followed by 278 or 655, stands three times at "въ Пекинѣ". That could be *Пеки* + *нѣ*. The places were chosen after looking.
- **Weak proposals, not a key.** From a segmentation model: 324 = и, 232 = и, 271 = что, 903 = но. By hand: 278 and 655 = нѣ, 577 = ное, 061 = желѣзно. The warning above on single alignments holds for these too.
- **Why it stopped.** The right printed text fits worse (z about 3 to 6 against shuffles) than a planted code with homophones of the same shape (8 to 12). The code is probably larger, with phrases, nulls or variant spellings. The clear copies in the Russian foreign ministry archive (AVPRI, Китайский стол, 1900) or the code book would open it.

## The Russo-Chinese Bank's commercial code

George Lasry's [page](https://www.ww1ciphers.com/code/russo-chinese-bank-1900) says the code book is not identified, and is neither ABC nor Western Union. We looked for 15 of its code words in uncorrected Internet Archive text of other books. None reaches our threshold of 8:

| Book | Words found |
|---|---|
| `telegramcodecon00unkngoog` | 4 |
| Moreing & Neal 1891, `newgeneralmining00morerich` | 2 |
| Anglo-American 1891, `angloamericante00yorkgoog` | 1 |
| Telegraphic Code, Calcutta 1896, `dli.ministry.06642` | 0 |
| for comparison: Western Union 1901; ABC, 5th edition | 2; 1 |

## Limits

- Protocols and thresholds were fixed before each test and hashed locally, not published. A trial with 8 shuffles was run before the tools were frozen; those 8 are among the 200.
- The images were not seen. The work was done by an AI agent; no person has checked it.

## Rerun

`cc -O3 -o align align.c -lm`, then `python joint.py ./align units.txt`, where `units.txt` has two lines, `686 <figures>` and `705 <figures>`, copied from the pages above. In 686 leave out the block repeated on sheet 3 (George Lasry's note 1) and the small note numbers. Expected: 193 and 48 units, score -2366.478.
