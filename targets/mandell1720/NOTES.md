# Carl Gustav Mandell to King Frederick I of Sweden, Paris, 14 June 1720: the pirates of Madagascar

Status: read, from the words written above the numbers at the time. All 115 cipher words (220 number groups) are given by those words; the key built from them gives 114 of the 115 by itself (`decode.py`).

**This is not an independent solution.** Someone in the Swedish chancery deciphered the whole letter when it came in. What this folder adds: the transcription, the finding that the decipherment is complete although six lines have no words above them, the key (125 entries), the text and an English translation.

**What it says.** Mandell has private news, "unanimously confirmed" some days ago, that the pirates of Madagascar still hold their old nest, heap up riches every day, and want the protection of a power that suits them. He has seen this himself in a copy of a letter from "the head of the pirates" to "the English admiral Littleton". Morgan has handed Count Erik Sparre, the Swedish ambassador, a memorial with a list of the ships he has ready in France and England. He asks the new king to confirm the protection that the late king (Charles XII) granted and "her Majesty" (Ulrika Eleonora) confirmed, and to give him new commissions for each and every ship. Ships and men are expensive and the sailing season is near.

## The document

- Riksarkivet (Swedish National Archives), Stockholm, SE/RA/757/16/C/1/192 b (Riksarkivets ämnessamlingar, Miscellanea: papers of the expedition to Madagascar proposed by Morgan and Monnery in 1718), image volume R0003428, images 329 (right half) and 330. The scans are open on the archive's site; none are included here.
- Dated and signed "Paris d. 14 Juny 1720", "Carl Gustav Mand.." (the end is lost at the torn edge; his letters of 8 November 1719 in the same volume have "Mandell"). A docket in the chancery reads "Mandel, Parijs d. 14 Junij 1721". The year 1721 is a slip: the letter asks for commissions that were granted in August 1720 (below).
- The greeting is "Konungh", so it is to Frederick I, king since the spring of 1720.

## The words above run ahead of the numbers

The browner hand wrote its words closely, as running text, and not each over its own number. After six lines it is about four lines ahead: "beskydd att komma" stands over line L10, but its numbers are at the end of L14 and the start of L15. The ruled lines without words (L11-L14 and several stretches on the right page) are the clerk's sign that the text has already been given. Lines L18 and L19 have neither words nor rule; their text stands above L16 and L17.

How this was checked:

- **Repeats.** With the words put to the numbers in order, 41 numbers come more than once, in 128 of the 220 groups. Each has one value everywhere, apart from spelling (-lig/-ligen, håll/häll, ett/-et).
- **Taking the word straight above as the value fails**: 2498 would then have four different values.
- **The clear words fall in the right places**: *besitta* ock *innehafwa*, *utan* ock *att*, *der upp* ock *neder*, *Skepp* ock *fartyg*, *hwart* ock *ett Skepp*.
- **The empty lines confirm it from outside.** Of their 45 numbers, 25 are also met in other lines, and those alone give *för . f . de röf w e ry ti ll . a . . icke . . . . under . . . . s be s k y dd at* and, on L18-L19, *e ti ll . w . . . w er*. That fits *föröfwade röfwery till hopa sambla men icke ... under ... puissances beskydd att* and *Siöröfwarena tillskrifwit breef siälfwer*, which the clerk wrote over other lines.
- A second AI agent, given the numbers and the words but not this result, divided the text by itself: all 220 groups accounted for, 41 repeats, no conflict.

One word above has no number: **sedt** ("seen"), after *siälfwer*. The numbers end with *siälf-w-er* (4597 3472 1513) and the clear text goes on with *desse*. The clerk supplied the verb that Mandell had left out. The clerk also changed the order in one place: the numbers have *af hans högst sahl. K. May:t*, as in Mandell's clear letters; the words above have *högst Sahl. hans K. May:t*.

## The code

Numbers from 30 to 4821 for whole words, syllables and single letters, with a few names low in the range (103 Engelland, 104 Franckeryk-, 187 Morgan, 209 Erich Sparre). It is partly in alphabetical order, in short stretches: 1260 *ta*, 1286 *ti*, 1292 *to*; 2628 *utan*, 2629 *uthi*; 3164 *ammiral*, 3167 *anse*, 3178 *anständig*; 3341 *nu*, 3343 *ny*; 3612 *der*, 3618 *deras*; 4084 *haf*, 4096 *hafwa*; 4447 *tyd*, 4465 *tyg*. The endings and letters used most lie between 3400 and 3562. Common words have more than one number (*af*, *ännu*, *beskydd* spelled two ways).

**Which code it is, is not known.** Mandell's colleague Otto Klinckowström wrote to the king from Paris on 26 November 1718 (images 333-334, clear) of having thrown the cipher from the chancery overboard at sea and of having had to use "Baron Görtz's key" since. That was about Klinckowström's own letters, nineteen months before this one, and Görtz was dead by then. DECODE R7691 (British Library, Add. MS 32287 f. 2, a key connected with Görtz, 1716) is described in `goertz1717` as a French code with four-digit numbers from 1000 to 9900; Mandell's code goes down to 30 and has nothing above 4821. The image of R7691 needs a login and was not opened, so the two were not compared entry by entry. The code of `goertz1717` itself runs from 1 to 848 and does not fit.

## Division that is not certain

The words are certain, the share of each number is not, in four runs: 3639 726 3846 (*mindre högeligen*), 2618 4474 1716 (*täcktes Eders*), 30 82 (*komma*), 2886 2472 (*nalkas*). They are listed as runs in `key.tsv` (six words). Of the single values, *warn* (4701), *tle* (1555), *to* (1292) and *d* (1067) rest on one place each.

## Transcription doubts

Two AI readers transcribed the numbers, the second without sight of the first. All 220 agree; the only difference was how to write the last group, which runs onto the folded edge. A third reader, who had not seen the package, transcribed all 220 again: no difference. The second reader marked eleven as doubtful, all settled as below before the words were put to the numbers. The first reader knew that list when writing the final copy.

- 3766 (L6) - read: 3766, the last digit has a 5 and a 6 written over each other; checked: image, decode, independent transcription. The word above is *Siöröfwarena*, which has 3765 3762 elsewhere; here the letter has 3415 3766 3765 4821 2088. Either the writer slipped: 3415 (*att*), 3765 (*siö*), 3765 again for 3762 (*röf*), 4821 (*war*), 2088 (*-ne*); or 3415 closes *bekräfftat*, 3766 = *att*, 3765 = *siö*, 4821 = *röfwar*, with no slip. For the first: 3415 stands for *att* in two other places (*att de*, *beskydd att*). The key leaves 3766 and 4821 open and the reading marks the word; the words above give it either way.
- 3402 (R17) - read: 3402; checked: image, decode, by two readers. On image 330 only 340 and the foot of a digit show; the edge is folded over, and image 331 (the back) shows the fold with a clear 2 and a dot.
- *den* (R14, clear) - read: *den*; checked: image, decode (a clear word, the key has no part in it). The word runs onto the same fold and may be *dem*.
- 3928 (L10), 3427 (L16), 2401 and 3907 (R1), 2629 (R4), 3828 (R7), 3910 (R11) - read: as given; checked: image, decode, independent transcription. Overwritten, pale or crossed digits; both readers chose the same.
- 30. 82. (L15) - read: two groups, with a clear dot between them; checked: image, decode, independent transcription.
- *hennes* (R9) - read: *hennes* rather than *hans*; checked: image, decode (a clear word, the key has no part in it), by two readers. The small word is altered and blotted, with more strokes than *hans* has elsewhere. The sense agrees: Mandell's letter of 8 November 1719 thanks the queen for confirming the protection. *Hans* has other numbers here (3829 3402 and 3847).

## The letters beside it (images 323-336, all in clear)

- **Mandell to Queen Ulrika Eleonora, Paris, 8 November 1719**, two copies (323-325 and 325-327, the first marked "Doubl."), each with a postscript. The ship owners have sold the ships meant for the expedition because of the cost and because they could not be sure of Mandell's return. Morgan has come back, is grateful that the queen has confirmed the post and the protection granted by the late king, and with Galloway and "Sutkot" offers to fit out new and stronger ships, if they are sure that the peace and alliance with the king of England do not take away the force of the protection. They fear that England will ask for the pirates once they are in Sweden. Klinckowström and Mandell promised to ask for orders. The postscript: Morgan asked both of them not to report that question; Mandell reports it.
- **Mandell to the king, no date** (327-328): asks for the title and rank of assessor, to carry out the king's business with more authority. Marked "föredragit för K. M:tt i Rådet d. 19 Aug. 1720" and "fiat" (granted).
- **Klinckowström to the king, Paris, 26 November 1718** (333-334), signed "O K.": the prospects are better; the cipher went overboard; the details go to Görtz.
- **Klinckowström to the queen, Paris, 8 November 1719** (335-336, goes on after 336): why Klinckowström went with Morgan to Spain: the partners there were close to dealing with the Spanish court or selling their ships while they waited for Mandell.

## Historical context

In 1718 William Morgan offered Charles XII the submission of the pirates of Madagascar. The machine-read text of an account of the affair in the same volume (images 70-73, not checked on the image) fits this letter closely: the queen's commissions were dated 29 April 1719; Sparre told Morgan that they were no longer enough and had to be renewed by the new king, and offered to take a memorial to Sweden and support it; the new commissions were dated 18 August 1720 and came to Paris in November. By then Law's bank had failed and Morgan's money was gone. A Swedish expedition under Commander Ulrich followed and failed; Ulrich was imprisoned on coming home (Lewis 2021).

**Littleton** is very probably James Littleton (later admiral), who as commodore brought the *Anglesea*, *Hastings* and *Lizard* to Madagascar about 1699-1700 with a royal pardon for the pirates (*A General History of the Pyrates*, vol. 2, chapters on Howard, Burgess and North). If so, the letter shown to Mandell as fresh proof was some twenty years old. That is an inference; the letter itself is not in the images seen. H. M. Lewis (2021) argues that Morgan's ties with the pirates were invented and that few pirates were left by then.

## Who read it before

- The clerk of the chancery, 1720 or 1721, all of it.
- No print or later use of this letter was found. H. M. Lewis, "International Irish Jacobite Networks and the Madagascar Project", *Northern Studies* 52 (2021), was read: it uses Morgan's letters to Görtz and the Stuart Papers, not this volume, and does not name Mandell.
- Not seen, and the likeliest places for it: C. K. S. Sprinchorn, "Madagaskar och dess sjöröfvare i Karl XII:s historia", *Karolinska förbundets årsbok* 1921; C. Dawson, "The Madagascar Affair" (1995); M. Wanner, *Prague Papers on the History of International Relations* 2008, pp. 73-94.
- This repository had no entry for the letter; the volume was only in lists.

## Tools

Transcription, alignment, key and translation by AI agents from the scans; a separate agent made the second transcription another aligned words and numbers without seeing the key, and a third checked the finished package against the images. No person has checked the numbers against the image. Andrew Beling saved the scans.

## Files

`transcription.txt`; `contemporary_words.txt` (the words above, line by line as they stand); `key.tsv`; `words.tsv` (each word with its numbers); `decode.py` (writes `decryption.txt`, counts); `reading.md`; `translation.md`; `replay.py`.

## Remaining gaps

- None in the text. The division of four runs of numbers and the values of 3766 and 4821 (one word, given by the words above) would be settled by the code book or by another letter in this code; neither is known to exist.
