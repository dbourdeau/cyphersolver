# Soviet radiogram no. 876, 9 December 1920: daily report of the 7th Division to the 12th Army, from two copies, key word КРЫМ (CAW-WBH, I.301.8.664)

Status: read in part (1 Jan 2027). 24 of 41 cipher words (58.5%) in 1 radiogram are exactly what the key gives; 213 cipher signs. Key state: recovered: 29 letters, two additives.

Contributed by Tarruck Wheeler, with Claude: [issue #5827](https://github.com/dbourdeau/cyphersolver/issues/5827).

## The radiogram

Warsaw, Centralne Archiwum Wojskowe (CAW-WBH), NDWP Division II, I.301.8.664. Copy A: part 4, folder Krym, [PDF pp. 116-117](https://wbh-wyszukiwarka.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_4.pdf#page=116), typed, station no. 7. Copy B: part 2, [PDF pp. 22-24](https://wbh-wyszukiwarka.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_2.pdf#page=22), by hand, station no. 11, no. 876. Copy B was on a list of this project (`research/hunt_2026-12-23/wbh_rest/held.json`), not assessed. The contributor found that they are the same message.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 664/4 p.116 (`1920-12-09`) | 9 December 1920, 17.00 | 41 | 24 | 17 | read in part | B |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The letters are pairs from 01 to 29. Three pairs make a group of six figures. The sender adds 245013 to the first group, 310542 to the second, and so on in turn; the count starts again at every word or short phrase. A short last group is filled up with 3s. A single last letter is sent without additive.

## The key was known

The table is that of `krym1920`, all 29 letters. The additives there are others. The pair 245013 and 310542 stands in `kosa1920` and `kuzniec1920`, from the work of the Polish cipher bureau.

## The count

The contributor counts 31 of 41 words: 24 with every letter right in one copy or the other, and 7 with one figure wrong in both. By the rule used in `krym1920` the seven are holes, so 24 of 41 (58.5%). The total rests on his guess of three words before the signature; with two it would be 24 of 40, the same state. *нол* (zero) and *шест* (six) are sent without the last letter.

## Transcription doubts

- words in which the two copies differ - read: for each group the copy that gives the letter; checked: image (contributor only), decode, transcription; both copies stand in the comment lines of the transcription.

## Verification

- All groups of both copies were decoded again by script with the table of `krym1920` and the two additives.
- Not checked: the scans; the names Rozhdestvensky and Larichkin, which the contributor did not find on the web.
- `python decode.py --check`: 24 of 41 words, no unmarked difference. `docs/_replay.py krym1920no876 --check` reproduces.

## Remaining gaps

- seven words with one wrong figure in both copies - blocker: illegible; errors of the operators; only a third copy could help
- ten words that are spoiled further or not read, three of them before the signature - blocker: illegible; both copies are spoiled there; most likely the post of Rozhdestvensky

## Escalation

- [x] siblings: two copies of the message were joined; `krym1920` is another message with the same table.
- [x] clear-pages: the contributor saw no letters on the five pages, only the additives in pencil.
- [x] known-keys: table of `krym1920`, additives of `kosa1920` and `kuzniec1920`.
- [x] print: the contributor found nothing in print or on the web.
- [n/a] key-rebuild: the key is complete.
- [x] retry: the groups before the signature give no words by either additive (contributor and review).
