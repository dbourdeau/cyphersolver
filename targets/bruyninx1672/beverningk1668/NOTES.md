# Beverningk's embassy to Aachen: five letters of April 1668 in the cipher of bruyninx1672

Status: **read**, 67 of 73 cipher words (91.8%). Three of the five letters have no plain text on the page for the cipher; in those, 17 of 21 words (81.0%).

Nationaal Archief, The Hague, 1.01.02 (States General), inv. 8536, the papers of Hieronymus van Beverningk as envoy to the peace talks at Aachen. Four of the letters are his own, one was sent to him from Brussels.

| Letter | Scan | From, to | Plain text over the numbers | Cipher words read |
|---|---|---|---|---|
| 13 April 1668 | 0054 left | Burgersdijck and van der Tocht, Brussels, to Beverningk | yes, a decipherment in the letter received | 28 of 28 |
| 14 April | 0061 right | Beverningk to the deputies at Brussels | no | 6 of 6 |
| 17 April | 0082, 0083 right | Beverningk to the deputies at Brussels | yes, in Beverningk's own copy | 22 of 24 |
| 24 April | 0170, 0171 right | Beverningk to Coenraad van Beuningen, Paris | no | 8 of 10 |
| 27 April | 0177 right | Beverningk to Johan de Witt | no | 3 of 5 |

Every letter has at most two open words, so each is read under the rule for short texts. In the letter of 27 April the two open words are the point of the sentence. The volume is Beverningk's own papers. The letter of 13 April came to him, so the words over its numbers are a decipherment. Those of 14, 17, 24 and 27 April went out, so these are the copies that he kept. The words over the numbers of 17 April may therefore be the plain text that his own office wrote there, and not a decipherment. Either way they are of the time and give the same values.

From the image alone the count is 65 of 73: one figure is under a stain (24 April) and one word over the numbers is partly under a blot (13 April).

## The cipher

It is the cipher of the parent folder, [bruyninx1672](../NOTES.md), four years earlier. Brice Dudout worked that key out from words deciphered at the time, and Jacob Houtrouw corrected and extended it (issues #3863 and #3865). We applied it; we did not break anything.

- A number from 1 to 24 sets the alphabet: 1 is a, 24 is z (24 letters, i = j, u = v).
- Numbers 28 to 99 are letters in blocks of three, from the setting letter onwards.
- Higher numbers are words. Judging by the values known so far, the numbers from about 200 to 700 are names grouped by country (212-228 the Empire, 268-270 the Republic, 475-479 England, 509-547 France, 584-606 Spain); from about 700 the words run in alphabetical order.

Example, 14 April: `812 62 40 83 49 41 61 50 67 85 37 42 66` with setting 1 is *correspondentie met hem houden*.

The plain text over the numbers of 13 and 17 April gives nine new word values: 547 *Parijs*, 397 *Marquis de Castel Rodrigo*, 828 *demolitie*, 606 *Franche Comte*, 1074 *restitutie*, 1075 *restitueren*, 982 *militie*, 269 *de Staten Generael*, 883 *guarant*. They are in [key.tsv](key.tsv), marked `new`. None of them is needed for the three other letters. The parent folder is not changed. [beuningen1668](../../beuningen1668/NOTES.md), Van Beuningen's letters from Paris of the same spring, has the same alphabet rule and the same values for several words.

## What was happening

France had overrun much of the Spanish Netherlands and the Franche-Comté. The Dutch, with England and Sweden, pressed both crowns to make peace, and the treaty was signed at Aachen on 2 May 1668. In these letters the Dutch envoys complain that Temple, the English resident, encourages the Spanish governor Castel Rodrigo in his mistrust. Beverningk fears that the power to call up Dutch troops will be used to draw the Republic into war with France. In the last two letters he looks past the treaty: he sounded out Baron van Bergeyck, the Spanish plenipotentiary, on giving France the Franche-Comté and something else in place of its conquests in the Low Countries.

## Open words

- **370 and 387** (24 and 27 April, twice each). No decipherment of them was found. They should be two places. In the draft treaty of 15 April (scan 0122) the alternative to the conquests is the Franche-Comté, or Luxembourg in its place, with Cambrai and the Cambrésis, Douai, Aire, St-Omer, Bergues, Furnes and Linck. On 27 April Beverningk names Douai, Aire, Bergues, Furnes and Linck as further demands, which leaves Cambrai, Luxembourg and St-Omer. The two numbers stand close to 397, the governor of the Spanish Netherlands, in the part of the book where names are grouped by country, so places in the Spanish Netherlands fit. Cambrai and Luxembourg are the likely pair; which number is which is not settled. This is a suggestion, not a reading, and it is not counted.
- ***pretext*** (17 April): the key gives *pretfxt*. The number 38 is plain, and the clerk wrote e over it. A slip in the cipher.
- ***om*** (17 April): the key gives *oe*. The number 32 is plain, and the sign over it is not a clear m. Probably a slip for 52 or a neighbour.

## Where we looked for the open words

- Both fair copies of Beverningk's journal, inv. 8537 and 8538. They write out the numbers of 14 April without a decipherment, and leave an empty space for the cipher of 24 and 27 April (8537 also for 17 April). The clerk evidently could not fill it.
- The papers of Johan de Witt (3.01.17): inv. 3532 (nine letters from Aachen to the States of Holland, all clear), inv. 2147 (one letter from Aachen, 10 April, clear) and inv. 1887 (Van Beuningen in Paris to De Witt, 1668: letters in April, July and August, none from the days after 24 April, and no cipher in them). *Brieven aan Johan de Witt* II (1922), p. 397, says that only the letter of 10 April survives from Beverningk's time in Aachen.
- In print: the *Lettres, mémoires et négociations* of d'Estrades, volume 6 (1743, machine-read text on archive.org), which covers the spring of 1668: searched by word for Beverningk, Bergeyck and Aix-la-Chapelle, it names them but none of these letters turned up. Mignet, *Négociations relatives à la succession d'Espagne*, was not searched for 1668: only the first volume was found on archive.org.
- The repository, its issues and pull requests, for the volume, the names and the dates: nothing on these letters (2 January 2027).

## Checks

- A second AI reader copied the numbers of all five letters without the key or the reading. The copies agree except in two places, both settled in [readers.tsv](readers.tsv).
- [control.py](control.py): the letter runs of the letters of 14, 24 and 27 April (69 letters) score far above 2,000 random tables (none as good, z 4.8) and above the 23 wrong settings.
- `docs/_validate.py` on the letters of all five passages gives "weak": far above random keys (z 6.0), but just short of its bar against keys fitted to shuffled text (z 2.9, bar 3). There are only 120 letters in separate runs. The evidence for the key is the plain text of the time over the numbers, not this test.
- `docs/_replay.py` reproduces [reading.md](reading.md) from the key and the numbers.
- Independent AI check; no person has compared the readings with the scans.

## Files

[transcription.txt](transcription.txt), [key.tsv](key.tsv), [decode.py](decode.py) (writes [decryption.txt](decryption.txt), what the key gives letter for letter), [reading.md](reading.md), [translation.md](translation.md), [sources.tsv](sources.tsv) (scans). The images belong to the Nationaal Archief and are not copied here.
