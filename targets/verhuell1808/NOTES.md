# verhuell1808: part of the Madrid code of the Dutch envoys, 1807-1809, from six letters with clear copies; a seventh, N° 37 of 28 April 1808, decoded in part, not read

Status: no write-up: six of the seven letters were known in clear in their own time (class **already solved**), and N° 37 is decoded in part, not read. So there is no new reading to show, and no page; recorded in the ledgers on 2 January 2027.

State of the work: **six letters already solved at the time; N° 37 decoded in part, not read.** The envoy C.A. Ver Huell and his successor H. van Zuylen van Nijevelt wrote these letters from Madrid to the foreign minister of the Kingdom of Holland. Six have the foreign office's clear copy beside them and give 367 signs of the code. N° 37 has no clear copy. **46 of its 91 signs** have a value fixed by the other letters. That gives 31 whole words out of about 50 to 65 (48 to 62%; the total depends on how the rest is read), but no coherent sentence. Andrew Beling, with AI agents, 2 January 2027. No person has compared the copies with the scans.

[French](reading.md) · [English](translation.md) · [cipher](transcription.txt) · [second copy](transcription_second.txt) · [clear copies](contemporary.txt) · [key](key.tsv) · [N° 37 sign by sign](N37_signs.tsv) · [proposed values](key_proposed_N37.tsv) · [alignment](alignment.tsv) · [output of the key](decryption.txt) · [counts](checks.py)

## What they say

Christiaan Antonij Ver Huell (1760-1832), elder brother of the admiral, was appointed envoy in Madrid in March 1807. He was still on his way there in early August (Colenbrander, *Gedenkstukken* V, p. XLIX) and left in the autumn of 1808. H. van Zuylen van Nijevelt, his secretary of legation, then ran the mission.

- **October 1807.** A French and Spanish squadron of ten ships is being fitted out at Cadiz, six more lie ready at Cartagena. The Prince of the Peace (Godoy) hints that the Cadiz squadron may be meant to act against the departure of the Portuguese.
- **December 1807.** Godoy announces 80,000 Frenchmen for a siege of Gibraltar. The Queen of Etruria is said to be coming, and to be compensated in Portugal.
- **10 March 1808.** French troops have seized Figueras, Pamplona and Barcelona. Nobody knows what so large an army is for; the mood in Madrid is tense, but the city is quiet.
- **28 April 1808, N° 37.** The fixed values give "... ne ...sant pas ... Roi d'Espagne ... a de ...s projets avec ce ... et ... à mander à Votre Excellence que le ... de dina..ie est ...u". *A probable conjecture, not a reading:* the change of dynasty is decided, and it may not be settled to whom "ce grand empire" will fall. The open letter of the same day, N° 36 (inv. 330, scans 0262-0264), says that Ferdinand was received at Bayonne with every distinction, as Prince of Asturias. It speaks of "de gewichtige veranderingen die men voorheeft" (the weighty changes that are intended) and refers to "my enclosed dispatch in cipher, N° 37".
- **6 November 1809, N° 73.** In Madrid it is rumoured that King Joseph will get Italy and that the Emperor will take the crown of Spain himself. Joseph jokes about it. Marshal Soult has been accused by his generals of dealing with the English and of listening to offers to make him King of Portugal.

## The letters

All in Nationaal Archief, The Hague, 2.01.08 (Ministerie van Buitenlandse Zaken), open scans.

| No. | Date | cipher | clear copy | signs |
|---|---|---|---|---:|
| 10 | 8 October 1807 | inv. 329, 0566R | inv. 329, 0565R | 83 |
| 14 | 19 October 1807 | inv. 329, 0573L; office copy 0574R | inv. 329, 0573R | 67 |
| 34 | 7 December 1807 | inv. 329, 0644L | inv. 329, 0644R | 37 |
| 36 | 14 December 1807 | inv. 330, 0003L | inv. 330, 0003R | 42 |
| 18 | 10 March 1808 | inv. 330, 0103R | inv. 330, 0104R | 148 |
| 37 | 28 April 1808 | inv. 330, 0264R | none found | 91 |
| 73 | 6 November 1809 | inv. 331, 0841R, 0842L | inv. 331, 0842R | 188 |

Inv. 204A, scans 0255 and 0256, has the office's file copies of the clear texts of N° 10, 14 and 34. The numbers start again in 1808, so there are two letters N° 36.

Searched for more letters in this code, scan by scan: inv. 330, 331 and 332 (the mission's letters from December 1807 to 1810) and inv. 329 from scan 0428. N° 73 was the only further one. The part of inv. 329 before scan 0428 is older than Ver Huell's mission.

## The code

French words and syllables, numbers from 1 to about 967, each plain or with a bar over it.

- **Two halves.** Barred: a to g, then *J*, *jà*, *Italie*, *l'*, *la*, *le*, *les*, *me*. Plain: *françois*, *fort*, *gué*, and h to z. I and J count as one letter.
- **Alphabetical in short runs.** Within a half the order starts again several times, so *de*, *est*, *que* or *les* have several signs.
- **Names** have small barred numbers: 6 and 7 the Prince of the Peace, 15 Cadiz, 16 Cartagena. But *l'Empereur* is 47 and *le Roi* is 758 with a bar, in their places in the alphabet.
- **Opening and closing signs.** Each letter starts and ends with a few ordinary code numbers that carry no text; N° 73 has five more in the middle.

[key.tsv](key.tsv) has 367 signs. When N° 73 was added, no value fixed earlier had to be changed. Two signs got a second spelling: 36 with a bar (*arm*, *armée*) and 470 (*publi*, here perhaps *ée* with the bar forgotten). Some cuts between words were chosen so that repeated signs agree, so this shows one code; it does not prove every cut.

**How far the key carries.** Leave one letter out and decode it with the other five: 224 of 505 signs with text (44%) and 121 of 359 words (34%) come out. 221 of the 328 values rest on one place only. The one blind test forward, N° 73 with the key from the other five letters, gave 61 of 174 signs (35%) and 23 of 125 words (18%).

## N° 37: how sure is it?

| | signs of 91 |
|---|---:|
| value fixed by the clear copies of other letters | 46 |
| plus values forced by order and word (*st* in dinastie, *ré-sol* in résolu) | 49 |
| plus all values proposed from the sense | 79 |
| opening and closing signs, taken as without text | 10 |
| unread (780 with a bar, 947) | 2 |

- **A test in the right order.** 26 values had been guessed for N° 37 and time-stamped ([frozen/PREDICTION_N37.tsv](frozen/PREDICTION_N37.tsv)) before N° 73 was found. N° 73 contains seven of them: **four hits** (*le*, *il*, *ne*, *en*), **one miss** (823 is *us*, not *ues*), **two undecided** (*même*: the clear copy has no such word there; *n'*: the sign stands in *gra-n-de* and in *faveur*). The other 19 do not occur. The four hits are short common words: they support the order of the book more than the sentence.
- **The sense still rests on proposed values.** *Changement*, *résolu*, *formes*, *échoira*, *empire*, *Ferdinand* and *reconnaissant* are fixed by no other letter.
- **Other words fit as well:** *forces* (our own first reading, [frozen/N37_reading_r1.txt](frozen/N37_reading_r1.txt)) for *formes*, *l'accompagnent* for *l'accompagneront*, *laissant* or *faisant* for *reconnaissant*, *autorisé* for *fondé*, *empereur* for *empire*. Neither 780 with a bar nor 947 is a known sign for the Emperor or the King, so the subject of the first sentence is open.
- The proposed values stand in the right alphabetical place, 31 of 32. They were chosen with that order in view, so this is no proof. The exception is 129 with a bar, *ac*.
- "Forced" was tried on a French list of 318,838 forms: between *di*, *na* and *ie*, only *st* fits the place of 659; for 346 792 820 (*u*), only *résolu*.
- The new proposals, made after N° 73, are stamped as a second prediction ([frozen/N37_reading_r3_and_prediction2.txt](frozen/N37_reading_r3_and_prediction2.txt)).
- **Not blind.** Values from N° 18 alone were laid over N° 37 once before anything was stamped. Later keys were adjusted after N° 37 had been looked at (frozen/key_r2.tsv, key_r4.tsv, key_r5.tsv).
- **N° 73:** its cipher and our own reading of it were stamped before the clear copy was opened (frozen/N73_reading_r1.txt). The first lines of the clear copy had been visible in small on an overview sheet; *trône d'Italie*, *Soult*, *roi* (564) and *maréchal* (131) in that reading are therefore not independent. The guesses tested above are.
- That 649 and 662 with a bar carry no text is an assumption from their place near the end. So it is for 351, the last sign, which N° 73 uses twice inside the text (perhaps *n*).

## Who read N° 37 before?

Very probably the ministry. Its register (inv. 20, scan 0469L, N° 1371-1372) says that duplicates of N° 36 and 37 had come in with N° 39 and had been communicated to the King. N° 39 is entered on 15 May 1808 as N° 1270 (scans 0435-0436). No decipherment was found; that there was one is our inference. No earlier reading was found in this repository, the Zenodo and DataCite lists, the web, or Colenbrander's *Gedenkstukken* V (index and word search; the pages were not read through). Not seen: T. Landheer, *Oranje of Napoleon?* (2007), the biography of Ver Huell.

## Transcription doubts

- The two copies agree on all 656 signs; no place is named as doubtful.
- The maintainers compared the 91 numbers of N° 37 with the scan (inv. 330, scan 264) and found no difference. They did not compare the scans of the six other letters.
- Which places were looked at again after the values were known is not stated; the contributor was asked on 2 January 2027.

## Remaining gaps

- **N° 37: 2 signs unread, 33 only proposed.** More text in this code, the code book or a clear copy would settle them. Three places are likely, none of them scanned: the papers of H. van Zuylen van Nijevelt on Madrid, 1807-1811 (Nationaal Archief 2.21.179.01, inv. 2); the foreign minister's letters to King Louis, 1807-1810 (2.01.01.07, inv. 263); Ver Huell's letters to his brother the admiral, 1805-1814 (2.21.004.04, inv. 304). The archive of the legation itself was handed to the French envoy in 1810 and has not been traced since (introduction to 1.02.16).
- **21 signs of the key, grade C:** the cut between two words, or the value, is open.

## Method

Each letter was copied twice, the second time by an agent that saw only the images: 656 of 656 signs agree. The numbers alone gave no word (frozen/N37_copy_and_numbers_only.txt). Then the clear copies were set against the numbers, and the values carried to N° 37. `python3 checks.py` repeats every count on this page. It counts N° 37 in 59 words, those of the full proposed text.
