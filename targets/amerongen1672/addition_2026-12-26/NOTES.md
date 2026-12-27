# The same letter rule in three more letters of Amerongen to the Prince of Orange, 1672-1673

Addition of 26 December 2026 by ajbeling, with AI agents. **This is a confirmed transcription and 46 added word codes, not a new solution.** The clear words of the time stand above or below the numbers in all three letters. The letter rule is that of `../../crommon1672`, unchanged; 20 word codes were already known from Brice Dudout's addition of 23 December.

Nationaal Archief, The Hague, 1.01.02 (States General), inv. 8564. Brice Dudout had named scans 191, 670-671 and 687 as untried cipher.

| Letter | Scans | Cipher words | Spelt in letters | Of these whole from the rule | Codes known before | New codes |
|---|---|---:|---:|---:|---:|---:|
| Tresen, 4 October 1672, draft | 191 right | 9 | 4 | 4 | 3 | 2 |
| [Bielefeld], 20 February 1673, wholly in cipher | 670 right to 671 right | 206 | 146 | 141 | 20 | 40 |
| Bielefeld, 23 February 1673 | 686 right, 687 left, 688 right | 85 | 18 | 16 | 21 | 46 |
| Together | | 300 | 168 | 161 (95.8%) | 44 | 88 |

- **From the rule and the codes known before: 205 of 300 words (68.3%)**, with the figures as written. By letter: 7 of 9, 161 of 206 and 37 of 85. The first two are read in part. The third is under 60% and is filed as decoded, not read; its text is known from the clear words. The other 95 are 88 words with a new code, known only from the clear words, and 7 words with a missing or doubtful figure.
- **Test.** 156 of the 168 letter words equal the clear word beside them, with *y/i/j*, *u/v*, *ae/a* and *ff/f* levelled; the best of 1,000 shuffled alphabets under the same rule reaches 5. Of the 12 others, 7 lack a figure and 5 are spelt otherwise (*spreeken* for *spreecken*).
- **The 7 words**: *verkeertelyck*, *gedirigeert*, *gereduiseert* and *heeft* lack a letter; *boven* has 49 where 40 is wanted, or a 0 that was retouched; the last figures of *vertrouwt* and of one *Bornonville* are lost in the binding.
- **The word list is not that of the Maastricht letter.** There *van* is 573, *doen* 371 and *Trouppes* 564; here *van* is 750, *doen* 469 and *trouppes* 738. So the two correspondences share the letter rule and have different word lists. This answers the question left open in `../addition_2026-12-23/NOTES.md`.
- **The list from about 390 up is alphabetical** (391 *armee*, 397 *ageren*, 408 *betaelt*, 450 *dat* ... 777 *vreede*, 784 *was*, 789 *wel*), with small departures. All 46 new codes fit it or stand in the part for persons and places, 102-353.
- **Earlier codes confirmed**: 13 of the 20 occur again with the same sense, among them 143 (the Elector of Brandenburg) and 711 (*syn* or *u Hoocheyt*), which had rested on words hard to read.
- In the letter of 4 October the capital A gives the setting only; in the two others the capital is also the first letter of the word, as in the Maastricht letter.
- Scan 226, the letter of 13 October 1672, is in `../addition_2026-12-23/`.

## What they say

In October 1672 Montecuccoli wants to send some thousand men by water from Coblenz to Cologne; the Elector of Brandenburg thinks it too dangerous and asks for 2,500 men from Maastricht. In February 1673 Amerongen warns the Prince, in a letter wholly in cipher, that the French party has the upper hand at the Elector's court and wants peace even against the States and the Prince, and that the army is melting away. Three days later he reports Schwerin's and Bournonville's talk of a truce and says that he does not trust it.

## How it was copied

Each passage was copied twice by AI agents, the second time from crops, without the key, the first copy or the reading. Of 104 lines, 97 agreed in all figures; the seven others were settled on the scans. The maker of the first copy knew the rule and saw the clear words. No person has checked the images.

`python3 -B decode.py` rebuilds `decryption.txt` and `count_output.txt`. Photographs: Nationaal Archief, public domain; no image is copied here.

## Prior art, 26 December 2026

This repository, its issues and pull requests: nothing on these scans beyond Brice Dudout's two mentions of them. The archive's machine text of all 1,022 pages of inv. 8564 was searched for lines of numbers: no further page in this cipher. Prior-art searches for the volume are in `targets/fagel1673/NOTES.md`.

## Remaining gaps

- 7 words with a missing, doubtful or lost figure - blocker: illegible; the clear words show what was meant.
- 30 of the 46 new codes stand on one place, among them 528, *hy heeft*, whose last figure may be a corrected 7 - blocker: no-key-material; other letters of this correspondence with clear words would confirm them.
