# Francisco de Borja's cipher, 1675-1678: six letters to the Duke of Villahermosa and the petition of the baron of Bergeyck (BNE Mss/2410, 2413, 2414)

Status: read. Seven documents, each over 75% of the cipher words: 5,540 of 6,253 together (88.6%).
Key state: recovered; seven code names (121, 123, 125, 132, 158, 166, M) and N have no value.

| Document | BNE | Words read | Share | State | Issue |
|---|---|---|---|---|---|
| Petition of the baron of Bergeyck to Charles II, spring or summer 1676 | Mss/2413 ff. 91r-96v | 1,022 of 1,154 | 88.6% | read | #5897 |
| Borja to Villahermosa, 27 and 28 February 1675 | Mss/2414 ff. 93r-96r | 677 of 751 | 90.1% | read | #5929 |
| Borja to Villahermosa, 3 July 1675 | Mss/2410 ff. 308r-313r | 941 of 1,058 | 88.9% | read | #5926 |
| Borja to Villahermosa, 14 August 1675 | Mss/2410 ff. 245r-249r | 734 of 803 | 91.4% | read | #5924 |
| Borja to Villahermosa, 28 August 1675 | Mss/2410 ff. 171r-174r | 389 of 435 | 89.4% | read | #6051 |
| Borja to Villahermosa, 11 September 1675 | Mss/2410 ff. 129r-135r | 1,032 of 1,172 | 88.1% | read | #6051 |
| Borja to Villahermosa, 15 June 1678 | Mss/2413 ff. 423r-427v | 745 of 880 | 84.7% | read | #5935 |

[Signs](transcription/) · [key](key.tsv) · [script and count](decode.py) · [key output](decryption/) · [Spanish](reading/) · [English](translation/)

Francisco de Borja wrote from Madrid to the Duke of Villahermosa, governor of the Spanish Netherlands. The petition is in his cipher too, and it is in the same volumes.

## What they say

- **28 February 1675.** Borja tells the new governor how to deal with the man who leaves the post (D in the cipher, from the facts the count of Monterrey). Don Juan goes to Messina; three naval commanders are sent to castles near Naples. Cambrai is in danger.
- **3 July 1675.** Money for Flanders: what the president of the treasury promised, which bills were protested. Oran is besieged by land and sea. The marquis of Castel Rodrigo is ill.
- **14 August 1675.** No ally will risk anything; they "eat and consume the country". Bellegarde is lost. Spain is being lost not for want of means but by waste and want of government.
- **28 August 1675.** The ministers hold a man called *Demotes* to be French, and Borja advises the duke to help him only with much caution. Madrid distrusts the Dutch and the prince of Orange: "they fear that his not acting is treason". Borja presses for the money for Flanders.
- **11 September 1675.** Borja has shown the duke's dispatches to the ministers. A million is to be raised from the town, and 130,000 escudos went by the last courier. The Council of State is to propose a new *maestre de campo general*. De Ruyter's squadron is late, don Juan is still in Zaragoza, and the French army marches on Puigcerdà.
- **Spring or summer 1676, the petition.** Bergeyck asks the King for money, troops and pressure on England: two fortresses are lost in three weeks, Ghent and Brussels can be cut off, and the people have nothing left to give but "groans and sighs".
- **15 June 1678.** The peace talks at Nijmegen. Borja defends the duke against those who blame him for a shameful peace. Puigcerdà is lost; Monterrey is called back from Catalonia.

## Key

- Rows of five numbers: a consonant with a, e, i, o, u (30-34 *ba be bi bo bu* ... 110-114 *lla lle lli llo llu*).
- Low numbers are single letters; frequent letters have two or three. From 115 numbers are words and names.
- Letter pairs: *da* = va, *ta* = ña, *se* = xe, *fi* = is, *xa* = que.
- Nulls: 170, 179, 180, q, p, a, O; in 1678 also round numbers (280 to 20000), marked { } in the copy.

## How it was found, and who was first

1. **Andrew Beling** published 81 values of this cipher here on 7 December 2026 ([research/borja_villahermosa_1673](../../research/borja_villahermosa_1673/README.md), pull requests #1383 and #1395). They come from letters of 1678 and 1679 that have a decipherment of the time. Beling did not have these five documents.
2. **Carlos Ortega (coforfe)**, with Claude, built a table from the petition alone, without a text of the time, and closed it before seeing Beling's values. This is the contributor's account; the order cannot be checked from this repository. The entry point was the group *vu-e-s-sa ma-ge-s-ta-d*, "Your Majesty". The comparison afterwards: 79 of the 81 values are the same, one is i against y, and 28 (V.E.) is not in the petition.
3. Ortega then read the four letters with this table and added 28 (from Beling), 117 *porque*, 18 *i* and 129 *Castel Rodrigo*.

The method label follows this account for the petition: key recovered from ciphertext-only. It is an independent second recovery of a key that was already published here in part.

4. **Brice Dudout**, with Claude, copied and read the letters of 28 August and 11 September 1675 on 2 January 2027, with the published table and no change to it.

## Evidence for the key

- Borja's letter of 16 December 1676 (Mss/2413 ff. 118r-122r) has a decipherment of the time on f. 119. In 18 lines 335 of 345 letters agree (contributor's figure). This letter was a control; it is not counted as a reading.
- 79 of 81 values are the same as Beling's (contributor's comparison, not counted again here).
- 129: the cipher of 3 July says that 129 takes his purge that day; the clear end of the same letter says it of "our marquis of Castel Rodrigo".

## Counting

`decode.py` counts from the transcriptions, and for the petition from `reading/1676-bergeyck_words.txt`. A word is a hole when a sign is covered by the binding, doubtful, left out or wrong in the cipher, or has no sure value. Clear words are not counted.

- The contributor gives 1,026 of 1,155 words for the petition. Three places hold two words each, so the review had 1,026 of 1,158. Four of those words (*muy* three times, *mas* once) are written openly in the paper and are taken out here: 1,022 of 1,154.
- B (the King), D (Monterrey), 122 (His Majesty) and 175 (Italy) come from the sense only and are holes. With them the total of the first five documents would be 4,138; the letter of 11 September would have 1,037, and that of 28 August 392.
- 173 (Holland) is counted in the letter of 3 July. In the petition it keeps the contributor's question mark and is a hole.

## What was checked

- The maintainers applied the table to all signs with their own script and got the contributor's text.
- The Spanish was read from start to end: it is connected, and the events of 1675, 1676 and 1678 fit.
- No page image was opened by the maintainers. The signs were copied once by an AI model and rechecked by it in doubtful lines. No person has checked the signs or the readings.
- The contributor's test with 1,000 shuffled tables was not run again. The links to history in the contributor's notes were not opened.

## The two letters added on 2 January 2027

- Images: BNE Digital, Mss/2410, images 171-175 and 129-136 (CC BY 4.0, not included here). Each letter was copied once by an AI model that had seen the key, then doubtful places were looked at again. Three cipher lines at the foot of f. 129r were copied afterwards. No person has checked the signs or the readings.
- Control, on the first copies, with a 4-gram model of the Spanish readings of this repository: 1,000 tables shuffled inside their classes. 28 August: key -2.09, best shuffled table -3.15. 11 September: key -2.12, best shuffled table -3.24.
- Holes: 46 words on 28 August; 140 on 11 September, of which 90 have a sign in the binding, 24 a sign left out or wrong in the cipher, 6 a doubtful sign and 20 a sign without a sure value (two have two causes).
- Possible values, from the sense, none counted and none in `key.tsv`: 121 perhaps the Queen Regent (the dispatches read to 121 "must sadden her"); *sa* = xa and 12 = q, one place each, both fit the order of the table; 166 is a new sign, a person who came to Borja that morning.
- *Demotes* / *de Motes* is perhaps the baron Des Mottes, who is the duke's agent in Madrid in 1679 (Carlos Ortega, #6048). Not proved.
- The back of the letter of 11 September says *Decifrada*. No text of the time stands on images 127-136. The printed inventory announces a translation near f. 129; we did not find it there.
- Images 127-128 hold a letter of the count of Monterrey to the duke, of the same day, in another cipher.

## Prior work

- The printed inventory of the library (vol. VII, Mss/2413 no. 23) says that on 1 July 1676 (f. 73) Borja sent a cipher letter of the baron of Bergeyck. The petition is that enclosure by the clear copy of Bergeyck’s letter of the same day (ff. 107v-108r): he sends a copy of the memorial given to the King and says that he asked Borja to put it in cipher. Reported by Carlos Ortega (issue #6033, 1 January 2027), not seen here. Bergeyck’s own letters are in another cipher: [bergeyck1676](../bergeyck1676/NOTES.md).
- A note on the back of the petition says that it was deciphered on 16 July 1676. That text has not been found.
- Brice Dudout found the correspondence (lead 2253, issue #254; Borja's letters are lead 3983). Muthana03 listed the four letters by folio, as letters with no translation named, on 19 December 2026 ([note](../../research/vetting_2026-12-19_Muthana03/notes/3983.md)).
- The contributor found no earlier reading of these five documents.
- Other ciphers of the same volumes: `targets/condestable1675`, `targets/monterrey1674`, `targets/monterrey1675`, `targets/falces1678`.

## Transcription doubts

- signs at the line ends of the verso pages - read: completed from the sense where possible, marked ~ or ?; checked: image, decode (by the contributor); covered by the binding, open
- 129 (1675-07-03, f. 309v, catchword) - read: 12 and a covered end; checked: image, decode (by the contributor); open, kept as a hole
- *muy*, *mas* in the petition (ff. 91v, 92v, 93r) - read: written openly; checked: image (by the contributor when copying, not opened in the review), decode; they stand as clear words in the contributor's copy
- crossed letter (petition, f. 93v, line 6) - read: perhaps y; checked: image (by the contributor, not in the review), decode (not settled by it); open

- 1675-09-11, f. 129v, lines 3-4 - read: *atencion idolo de el estado*, perhaps *condolido*; checked: image, decode (by the contributor); signs clear, sense open
- 1675-09-11, f. 130v, lines 5-6 - read: *se...ns mil*; checked: image, decode (by the contributor); a sign in the fold, open
- 1675-09-11, f. 131v, line 1 - read: *paguistas*; checked: image, decode (by the contributor); signs clear, word not explained

## Remaining gaps

- letters at the line ends of the verso pages, in the binding (most of the holes) - blocker: needs-physical-access
- code names 121, 123, 125, 132, 158, 166, M, N - blocker: no-key-material
- B, D, 122, 175, known from the sense only - blocker: no-key-material
- an amount struck out (1675-07-03, f. 311v, lines 17-18) - blocker: illegible

## Escalation

- [x] siblings: the five documents read together; the letter of 16 December 1676 used as a control
- [x] clear-pages: no decipherment of these five found by the contributor in Mss/2413, images 40-150; the other volumes not searched page by page
- [x] known-keys: Beling's values of the same cipher compared
- [x] print: no edition found by the contributor; the printed inventory was read for the folios
- [x] key-rebuild: all rows have values
- [x] retry: 129, 18, 173 and 117 settled from the other letters

Next: Borja's letter of 20 December 1673 (Mss/2409 ff. 1-3) can be tried with the full table. Letters for which the inventory names no translation: Mss/2409 ff. 115, 209, 244. About thirty others have a translation of the time and could give the open names.

## Provenance and licence

The letters of 28 August and 11 September 1675 (copies, readings, translations): Brice Dudout with Claude, pull request #6051 (issue #254), CC BY 4.0. All the rest:

Transcriptions, table, readings, translations and notes: Carlos Ortega (coforfe) with Claude, issues #5897, #5924, #5926, #5929 and #5935, CC BY 4.0 (https://github.com/coforfe/carta-bergeyck-1676, https://github.com/coforfe/cartas-borja-1675). Brackets in the readings, the script and the counts: maintainers. Documents: Biblioteca Nacional de España, seen by the contributor in the library's viewer; no image is reproduced.
