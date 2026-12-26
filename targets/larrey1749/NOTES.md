# The States General to Marselis and De Larrey in Paris, 6 October 1749: a wine tax held in reserve, in a numbered code

Status: read. **The text was already known:** the States General kept a clear copy in their secret register, and the reading here starts from it. What this
folder adds is the key, rebuilt from the cipher and that copy: 283 numbers.

**The letter.** Marselis and De Larrey were in Paris for the Dutch Republic, negotiating with France about renewing the commercial treaty and tariff of 1739. The resolution
of 6 October 1749 tells them, in the part before the cipher, to ask the French court for a final answer. The part in cipher says what the Republic will do if their representations fail:

- French wine and brandy will pay a hundred guilders a cask, not the fifty of an earlier advice.
- Mixed wines count as French, and whoever says that his are not French must prove it.
- The Prince of Orange, as Admiral General, is asked to have the orders ready.
- The two envoys may use this only in the utmost necessity, with discretion.

| | where |
|---|---|
| cipher, 421 numbers | Nationaal Archief, The Hague, 1.01.02 (States General), inv. 4410, scans 28 right and 29 left |
| clear copy | the same archive, inv. 4705 (secret register), scan 412, left from line 4 and right |

The cover of the cipher (scan 28 left) has a summary of the time, with the tax of 100 guilders on each cask of wine.

## How the cipher works

- **Words and phrases** have the numbers above 240 without a mark, and all numbers with a mark: an acute, a circumflex or a bar above. The mark makes another number.
  The four series follow the alphabet one after the other:

| series | numbers seen | words |
|---|---|---|
| no mark | 256 to 994 | *aan het* to *gelyk* |
| acute (') | 10 to 814 | *hoogst-*, *geweest* to *ordres* |
| circumflex (^) | 14 to 997 | *prompt* to *willen* |
| bar (-) | 22 to 427 | *wy* to *wysen*, then numerals (*vyftig* 91-, *hondert* 96-), names and titles (*Vrankryk* 416-) |

- **Letters** have the numbers up to 240 without a mark (144 seen), in no order that we can see: 24 numbers stand for *e*, 11 for *r*. Some stand for the syllables *en*, *de* and *eeren*.
- Frequent words have several numbers next to each other: *te* 421^ 422^ 423^, *van* 527^ 528^ 529^, *dat* 632 to 635.

Worked piece, lines 28.04 and 28.05:

    354  9 4 162 10 19 33 11   22- 48 6    675'  953^   294 422^ 5 29 36 27   670  228^
    als  g-e-b-r-a-n-de        wy-n-en     om    welke  af  te   h-a-l-en     de   Scheepen

The order was not used to build the key, so it is a check on it: the words of each series come out in alphabetical order (a participle stands under its verb: *gesonden* 277^
next to *selfs* 274^). One number does not fit, 498 for *met*, which belongs with 497' and 501'. The mark was probably forgotten.

## The test

Lines 28.01 to 28.20 (276 numbers) were set against the clear copy and gave a first table (`key_frozen_before_test.tsv`, 206 numbers). It was applied unchanged, once, to lines 28.21 to
29.05 (145 numbers). The lines, the pass mark and the script were fixed and hashed before (`verification/`).

| | result | needed |
|---|---|---|
| held-out numbers that the first table knows | 60 of 145 | 20 |
| letters right in these 60 | 144 of 152 (0.947) | 0.85 |
| best of 200 tables with the values shuffled | 0.614 | |
| margin | 0.333 | 0.30 |

- **What the test shows and what it does not.** 60 of 145 numbers could be checked. Of the 97 held-out words, 32 have only known numbers, and 29 of those are right. The other values
  rest on the clear copy alone: 77 numbers occur only in the held-out lines, and most numbers occur once.
- **The held-out clear text was not unseen.** The whole page had been looked at as a thumbnail before the test, by the same AI agent that built the table. The table uses only
  values from the first lines, and that can be checked in `words.tsv`. The hashes are a local record without an outside time stamp.
- **What the test corrected.** The first table split *wynen* as *wyn-e-n*. The held-out lines have 156 as *n* (in *point*) and 6 and 117 as *en*, so it is *wy-n-en*.
  Ten numbers were changed for this, and 304^ from *soo* to *so* (A* in `key.tsv`). 22 as *n* also fits *representatien*, where the first table had *representatiee*.
- An earlier attempt on images 1100 pixels wide, before this page of the register was at hand, tried three keys of this repository (deswart1748, goslinga1730, keppel1728) and that of an unmerged folder, deswart1745, judged by eye: none gave sense.

## The count

`count.py` counts 233 words, and the key gives 230 of them (0.987). This is a count of the finished key on the text it was made from. It shows that the key is consistent, not that it would read
another letter. Not counted as read:

- *gebrande* in line 28.11: the *r* is missing (*gebande*);
- *prudentie* in line 29.02: the *t* is missing;
- 673- in line 28.01, between *in* and *cas*: the clear copy has no word there. It may be a null.

Small differences, kept as the cipher has them: *Marcelis en Larrey* (clear copy *Marselis en de Larrey*), *tot prompte* (*tot de prompte*), *voorig* (*vorig*), and single for double vowels in words spelled out (*halen*, *begrepen*, *gerekent*, *ogmerk*, *menen*).
304^ is *so* or *soo*: it also begins *soorten*.
For *Heere* (163'), *Prince van Orange* (310-) and *Admiraal Generaal* (314-) the clear copy has *den Heere Prince van Orange en Nassau, als Admiraal Generaal*; which number covers *en Nassau, als*
is not certain. *Voorschreven*, *voornoemde* and *hoogstgemelde* are abbreviated in the clear copy.

## Transcription

The numbers were copied three times by AI readers working apart: twice from images 1100 pixels wide and once from images 5000 pixels wide. The third copy differed from the agreed text of the first two in six
places, and the large image was for the third copy each time. The clear copy was made twice, by two AI readers working apart; they differ in capitals, one accent and one word division (*afte-haalen*, *af te-haalen*).
No person has checked the numbers against the images.

## Transcription doubts

- 34 or 84 (28.11, 9th) - read: 84; checked: image, decode; the first two copies had 34; the large image has 84, and *wynen* needs *en*
- 547^ or 527^ (28.19, 9th) - read: 527^; checked: image, decode; *van*, next to 528^ and 529^
- 214' or 814' (28.23, 8th) - read: 814'; checked: image, decode; *ordres*; 214' is *hooge*
- 186 or 156 (28.27, 1st) - read: 156; checked: image, decode; *point*; both numbers are *n*
- 776^ or 778^ (28.27, 6th) - read: 778^; checked: image, decode; *voornoemde*, just before *voorschreven* 781^
- 679' or 675' (29.01, 8th) - read: 675'; checked: image, decode; *om*, as in two other places
- 796 (28.05, 10th), a faint trace left of the 7 - read: 796 without a mark; checked: image, decode; *eerlang* fits the order between 751 and 800
- 635 (28.14, 6th), pale last figure - read: 635; checked: image, decode; *dat*, next to 632 to 634
- 216 (28.19, 10th), heavy top stroke - read: 216 without a mark; checked: image, decode; *r*, as in 28.16
- 498 (28.09, 1st) - read: 498; checked: image, decode; no mark is on the image

## Earlier work

- The clear copy in the secret register, by the clerks of the States General, 1749.
- In this repository, on 26 December 2026: no target, lead or pull request found for this resolution, and no key table with these values. DECODE and printed
  editions were not searched. The code book itself may be among the ciphers in the Fagel papers (1.10.29), where others of these years are. That is a guess and was not looked up.

## What would add to it

Other letters to or from Marselis and De Larrey of 1749 and 1750 in the same code. No image is included here; the scans are open on the site of the Nationaal Archief.

## Files

- `transcription.txt`, `clear_copy.txt`: the numbers, and the clear text of the time.
- `key.tsv`; `key_frozen_before_test.tsv` (the first table); `decode.py` and its outputs `decryption.txt` (running text) and `decryption_numbers.txt` (number=value). The reading check scores this Dutch low (clean share 0.318): 18th-century forms such as koele, gebrande, representatien are not in the `nl` word list.
- `reading.md`, `translation.md`; `words.tsv` and `count.py` (`--heldout` for the words of the test); `replay.py`.
- `verification/`: the protocol, the hashes, the output of the one run, and `score.py`, which repeats it from the files of this folder. In the hash lists `key_train.tsv` is
  `key_frozen_before_test.tsv`, byte for byte. The other names are working files that are not included: `transcription2.txt` (the numbers of `transcription.txt`, without the colon after the line label), `clear1.txt` and
  `clear2.txt` (the two copies of the clear text, before their differences were settled), and the scripts as they were run, with local file paths.
