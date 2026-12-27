# The governor and councillors at Kassel to Landgrave Philip of Hesse, 13 May 1534: words in cipher

Status: read in part by the image alone (37 of 46 cipher words, 0.804); 43 of 46 (0.935) when a doubtful sign is settled by the sentence. **Every cipher word was read at the time:** the solution is written above the signs. Three words are known only from it.

New are the key, the transcription and the translation. No key sheet for this cipher is in the file.

## What it says

Philip was in the field to win Württemberg back for Duke Ulrich. His governor and councillors at Kassel report a talk with the chancellor of Duke Ernst of Lüneburg. The archive's description names him: Johann Furster.

- **Burgundian money at Münster.** Ernst's spies found that the *Burgundians* had had *Schenck Jorgen* in the camp before Münster among the soldiers, and had offered *ten thousand guilders* to whoever could win the soldiers for them.
- **The fear.** The soldiers might be *lured away with money*, to the harm of "all the Evangelical estates".
- **The plan.** Saxony and others should help *bear the cost and take on the soldiers*. If the request came from Hesse, it would arouse suspicion. The matter should be brought before the allies at the meeting in Nuremberg.
- **The bishops.** The chancellor believes that the Bishops of Münster and Bremen will turn *Burgundian*, that is, to the Emperor's side. The councillors hope not.
- **Guns and money** are expected *from Brabant*. How the business at Münster could be ended amicably, the councillors do not know.

An undated slip in Duke Ernst's own cipher has the same news of Schenck and his money: [`../ernst1534`](../ernst1534).

## The count

| of 46 cipher words | | |
|---|---|---|
| every sign is settled on the image, and the key gives the word | **37** | **0.804** |
| a sign is doubtful, and only one of the possible shapes makes sense | 6 | |
| together | **43** | **0.935** |
| known only from the note of the time | 3 | |

- **The writing is unclear in most of these nine words.** They are kept in the reading and the translation, and marked: `[?word]` for a doubtful sign, `[word]` where the signs do not give the word. `doubts.tsv` lists the shapes that the image allows and what each would give.
- The three words: *hessen* is one sign that occurs once. In *geschutz* (guns) the writer left out the u. *schenck* ends in an odd sign, which the reader without the notes did not take for k.
- *sachsen* is also one sign, but it occurs twice, and both notes say the same. It is counted.
- With the values shuffled 1000 times, no key gives more than 5 of the 37 words (`count.py`).

**Three copies.** Copies 1 and 2 were made with the notes in sight. For copy 3 each word was cut out, the note covered and the words put in random order; the reader saw neither the key nor any German text. All three are in `copies.tsv`; `decode.py` settles them by a fixed rule. Two words on which the copies agree were moved to doubtful after a check on the image (`judged.tsv`). Copy 2 lacks *sachsen* in l. 27 of the left page, and has *knechte* in l. 14 of the right page from that later check.

## How the key was found

By setting the signs against the notes above them. Twenty letters have one sign each. *und*, *das*, *sachsen* and *hessen* are one sign each. Most signs are invented; an 8 stands for n, a slanting cross for r and a 4 for *das*.

**A test.** Leave one word out, build the key from the other 45, and read the word with it (`holdout.py`). 40 of the 46 words come out exactly as the note has them, and 4 more but for its ending ("knecht" for *knechte*). *hessen* and *geschutz* fail. If the odd last sign of *schenck* is not taken for k, that word fails too. This is a check of the finished table, not a test fixed in advance.

`2~` (w) rests on two words. Letters p, q, x and y do not occur.

The key is not Duke Ernst's. By its shapes it is not the key of `eck1532`, `kassel1548` or `saalfeld1531` either.

## People and places

| in the letter | |
|---|---|
| schenck iorgen | probably [Georg Schenck von Toutenburg](https://en.wikipedia.org/wiki/Georg_Schenck_van_Toutenburg), the Emperor's stadtholder in Friesland. The identification is ours |
| iohan von rasfelt | a Johann von Raesfeld; not looked up further |
| der bischof von monster | Franz von Waldeck, then besieging the Anabaptists in Münster |
| Reichart | not identified |
| der premisch | probably the envoy of the city of Bremen; the archive's description mentions its envoys at Nuremberg |

## Source

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv des Landgrafen Philipp) Nr. 1491, images 0019 to 0022; the cipher is on 0021 and at the top of 0022. The date is on image 0022: Wednesday after Vocem Jocunditatis 1534, 13 May. It is signed by office, without names. The archive's viewer is at digitalisate-he.arcinsys.de/hstam/3/1491/. **Andrew Beling saved the 77 images by hand;** no program fetched them. No image is reproduced here. They are black and white, from a film. A statement of the licence for this file was not looked up.

The [archive's description](https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=148810) (Arcinsys) names the report and Chancellor Feige.

## Who read it before

- **The receiving side in 1534,** probably Philip's clerks. The notes are in `copies.tsv`, beside the signs.
- **In print:** nothing found in four web searches. Not seen: K.-H. Kirchhoff, "Die Belagerung und Eroberung Münsters 1534/35", *Westfälische Zeitschrift* 112 (1962), which could cite the file (the site with the article did not answer), and C. A. Cornelius's edition of reports on the Münster Anabaptists (1853).

## What was checked

- `count.py --check`, `decode.py --check` and `docs/_replay.py kassel1534 --check` pass.
- An AI agent that had built none of this compared every cipher word with the images, and checked the content. It found one word that we had missed (image21.R14.1), corrected the first count, and wrote its own version of the test above. Its corrections are worked in.
- All 77 images were gone through twice for further cipher. The first pass, by an AI agent, missed image 22 and the key sheet, so every written page was looked at again, enlarged. No other cipher was found; a single word in cipher inside a clear page could still have been overlooked.
- No person has checked the transcription.

## Remaining gaps

- 6 words with a doubtful sign, and the last sign of *schenck* - blocker: needs-physical-access; ink-filled or crossed signs. The film shows no more at any enlargement; the leaf or a colour photograph could
- the sign for *hessen* - blocker: too-short; it occurs once. A second letter in this key would settle it
- *geschutz* - blocker: too-short; a slip of the writer. The word is known from the note
- a few words of the ordinary writing on images 21 and 22, marked (?) or [...] - blocker: needs-physical-access; the pen strokes are thin and broken on the film

Images 19 and 20, the first pages of the letter, hold no cipher. They are not transcribed here; that is a choice, not a gap.

## Escalation

- [x] siblings: all 77 images of the file looked at; no second letter in this key. The Kassel councillors' cipher letter to Duke Ulrich named in the calendar of Nr. 3054 (catalogue 1625) could be in it, but was not found in the images of that file
- [x] clear-pages: no clear copy; the notes above the signs are used
- [x] known-keys: compared by shape with Duke Ernst's key and with `eck1532`, `kassel1548`, `saalfeld1531`
- [x] print: web search and the archive's description; see above
- [x] key-rebuild: done from the notes
- [x] retry: every open word looked at again, enlarged

## Transcription doubts

All nine are in `doubts.tsv`; the ninth is the sign for *hessen*, which is plain but occurs only once.

- # / HZ (image21.L4.1 *burgundischen*) - read: # (u); checked: image, decode, transcription; the ink-filled sign before it (b) was read alike by all three
- HZ / # / BM (image21.L6.1 *zehen*) - read: HZ (z); checked: image, decode, transcription; half filled with ink
- X / V/ (image21.R22.4 *monster*) - read: X (r); checked: image, decode, transcription; crossed by a stroke
- o/o / TO (image21.R30.1 *die*) - read: o/o (i); checked: image, decode, transcription; crossed by a stroke of the note
- # / HZ / U_ (image22.L1.1 *uf*) - read: # (u); checked: image, decode, transcription; filled at the foot
- BM / U_ (image22.L3.2 *brabant*) - read: BM (b); checked: image, decode, transcription; filled with ink
- KQ / KT (image21.L4.2 *schenck*) - read: not settled; checked: image, decode, transcription
- HZ / # / 8x (image22.L2.1 *geschutz*) - read: not settled; checked: image, decode, transcription; a u is missing before it in any case

## Related

- [`../ernst1534`](../ernst1534): the other cipher of this file, with its key sheet.
