# The Earl of Anglesey to the Duke of Ormond, 1663-1664: the numbers left without a gloss (HMC Ormonde, New Series III)

Status: read (2 Jan 2027). Of the 55 words that the edition of 1904 leaves in bare numbers, 44 are sure (80.0%) and 11 are holes, strict count. The editor glosses all the other numbers. Key state: recovered (S. Tomokiyo, from the editor's glosses).

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5940](https://github.com/dbourdeau/cyphersolver/issues/5940). Not a catalogue entry.

## The letters

Arthur Annesley, Earl of Anglesey (London), to the Duke of Ormond (Dublin). HMC, *Calendar of the Manuscripts of the Marquess of Ormonde*, New Series, vol. III (1904), [archive.org](https://archive.org/details/calmarqormonde01greauoft) (three volumes in one file; images n935, n967, n982, n984, n987). The letters are in clear English with words in numbers. The editor prints the numbers, and the plain word in brackets after most of them. Some numbers are left bare; those are the subject here. The manuscripts were not seen.

[ormonde](../ormonde/NOTES.md) uses the same file for letters of 1634-35 in another key. [ormond1678](../ormond1678/NOTES.md) is another cipher too.

## Earlier work

- **The editor of 1904** read most of the cipher words. These glosses give the key.
- **S. Tomokiyo** rebuilt the key from these glosses: "Ormond-Anglesey Cipher (1663-1664)", [Cryptiana, charlesii2.htm](https://cryptiana.web.fc2.com/code/charlesii2.htm). The article also shows that it matches a printed key template in DECODE. The article calls it R422; the [blog post of March 2024](https://cryptiana.blogspot.com/2024/03/duke-of-ormonds-ciphers-during-1660s.html) says R433. We did not settle which is right.
- **Alex4DB** worked from the glosses first, then found Tomokiyo's table and asked us to credit Tomokiyo for the key. Tomokiyo's section does not print the readings below and does not mention "courts" / "routs". The table marks 208 as "hou?"; *hou-se* in the proverb supports it.

## The bare numbers

`ciphertext.tsv` lists every number without a gloss, letter by letter, with the clear words around it. `key.tsv` has the values used for them (not the whole table, which is Tomokiyo's) with the basis of each. `reading.txt` is the result.

The contributor's list was compared by script with the archive.org text of all of Anglesey's cipher letters. One place was missing and was added: 3 May 1664, "896 confesseth". The run 82 40 258 314 56 46 187 1006 38 of 12 December is not bare: the editor prints its text after it ("met all this day at Earl St. Albans'").

| Letter | Words | Holes | Editor's glosses in the letter, about |
|---|---|---|---|
| 15 Aug 1663 | 2 | 0 | 3 |
| 6 Oct 1663 | 4 | 0 | 82 |
| 10 Nov 1663 | 2 | 0 | 20 |
| 17 Nov 1663 | 5 | 0 | 3 |
| 12 Dec 1663 | 21 | 4 | 65 |
| 22 Dec 1663 | 16 | 4 | 41 |
| 12 Jan 1663/4 | 2 | 2 | 103 |
| 16 Jan 1663/4 | 2 | 1 | 23 |
| 3 May 1664 | 1 | 0 | 78 |
| **Total** | **55** | **11** | |

The glosses were counted by script in the OCR text, so the last column is approximate. The glossed words count as read, as they have their plain text beside them. So every letter is read, also that of 12 January with its two open numbers. The letter of 19 December has no bare number.

A word is a hole when one of its numbers has a value from the context only. The seven: *from* (345), *honest* (566), *roast* (166), *eggs* (18), *truth* (173), *friendship* (309), *know* (427). Four numbers are open: 994, 985, 998, 969.

*The King's* (855) and *Sir George Hamilton's* (918) are written without the 's. They count as read, because the editor himself reads 896 both as "Earl of Anglesey" and as "Earl of Anglesey's" (12 January).

## The proverb of 12 December

"there were some who would (set a) [5] [3] hou-se on fi-re to [3] ro-st their e-g-g-s". The words *set a* are the editor's (99 40 1). The contributor compares Bacon, "Of Wisdom for a Man's Self": "they will set an house on fire, and it were but to roast their eggs". They add that Anglesey quotes a remark from Ormond's own letter. We did not check either.

## "Courts" or "routs" (19 December 1663, p. 121)

"the sooner 961, 166, 42, 172 (your Grace courts) this little sort of people, the more firmly will that kingdom and your Grace be established". The contributor reads *ro-u-ts*. 172 is *ts* in the editor's own "reports" (97 94 35 172) and 42 is *u*. 165 is *ri* and 167 is *st*, so 166 falls on *ro*; and the court has its own number, 264. But no gloss gives 166. So it is a proposed correction, not a proved one, and it is not in the count.

## Guesses that are not in the count

- 427 *know*: Tomokiyo has 424 *just*, so 427 falls near the beginning of K.
- 969, a woman "in more favour than she was": Lady Castlemaine would fit (the contributor's idea, no proof).
- 994, a lord "who in the Marq. behalf is much railed at here by some" (10 November).

## Transcription doubts

- 621. 104 (17 November, "committee") - read: 621 104; checked: image (contributor), decode; the full stop is a slip of the edition: 621 104 12 is glossed "(committed)" on 19 December.

No other number was marked as doubtful. Pages 119 and 121 were compared with the images in the review of 1 January 2027, pp. 104 and 124 with the OCR text only; the contributor checked pp. 104, 119 and 124 on the images. The numbers of 15 August, 6 October, 10 November, 12 January, 16 January and 3 May come from the OCR text, and nobody opened the page images for them.

## Verification

- `python docs/_replay.py anglesey1663 --check` reproduces: 51 of 51 words with a value are the exact output of the key; four have no value.
- Not checked: the manuscripts; Tomokiyo's table value by value; the page images of most letters. No person has checked the reading.

Images opened in the review: archive.org calmarqormonde01greauoft, pp. 119 and 121 (images n982, n984). No image is in the folder.

## Remaining gaps

- 994, 985, 998, 969 - blocker: open-codes; no gloss gives them
- from (345), honest (566), roast (166), eggs (18), truth (173), friendship (309), know (427) - blocker: no-key-material; only the context gives one number in each

## Escalation

- [x] known-keys: Tomokiyo's table and the editor's glosses used
- [x] siblings: all of Anglesey's cipher letters to Ormond in the volume searched for further glosses
- [x] print: the edition itself; no other print of these passages was found by the contributor
- [x] retry: the order of the alphabet tried on the open numbers; 427 and 166 fit, without proof
- [n/a] key-rebuild: the key was already rebuilt
- [n/a] clear-pages: the edition mentions no decipherment for these numbers
