# joostens1900: the Belgian minister in Peking to Brussels, eight telegrams on the eve of the siege, 28 May to 10 June 1900

Status: read in part, open avenues (284 of 300 units sure, 94.7%; 10 probable, 6 unread). Four of the eight telegrams are past 95% (images 540, 543, 546, 548). *Pékin* and *Tientsin* stand on lines that are blank in the book; twelve of the sure units are these two names, given by the context. Without them the sure share is 272 of 300 (90.7%), and 540, 546 and 548 stay past 95%.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

German Foreign Office, Political Archive (PAAA), RZ 201/18497, images 528, 538, 540, 543-544, 546, 548-549, 550 and 554: forms of the Peking telegraph office, Maurice Joostens to the Foreign Ministry, Brussels (telegraph address "Extérieur"), Nos. 35 and 37 to 43. They are among the original telegrams found buried near Tungchow after the relief of Peking. Catalogue 12347, 12352, 12354, 12357, 12359, 12361, 12362 and 12366. We have not seen the images.

**Transcription and analysis: George Lasry**, [The WWI Cipher Repository](https://www.ww1ciphers.com/code/belgian-legation-1900), where the eight stood as not deciphered on 26 December 2026. He established the four-figure units, their cut, that the eight share one book ("Book B"), and that a weekday key moves the first and third figures. **Brice Dudout** showed that the legation's "Book J" is Sittler's dictionary of 1879 (`research/belgium1900_sittler/`, `research/belgium1900_sittler_reading/`, `research/belgium1900_book_j_nine/`). We used his copied places to find the key.

## Key
Book B is the same dictionary: F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th edition, 1879 ([Google Books](https://books.google.com/books?id=lFZ9RQuvWCMC)), pages numbered in order from 00, as in Book J. Three things hide it.

1. **The figures of each pair are swapped.** Unit *abcd* becomes *badc*.
2. **A number is added to each pair, without carrying.** Take 65 off the first pair and 5 off the second on a Sunday, 64 and 4 on a Monday, 61 and 1 on a Thursday: one less for each day of the week. The other weekdays do not occur and are not tested. The result AA BB is line BB of table AA + 1.
3. **The words go in reverse order.** The last word of the message is sent first. On image 538 the form itself has the place name as "Hsintien Chang", which George Lasry had noted.

Carrying from the second pair to the first gives the same number except where the second pair is below 5. Our first version carried, and got six units wrong that the right rule reads: *escorte* (3298, No. 35), *ajourner* (0295) and *pouvoir être* (6998, No. 39), *représentant* (8099, No. 40), *nous* (6099) and *ma lettre de, du* (5199, No. 41). None of the six had made sense, and all six do now.

Example, first unit of image 540 (Thursday): 0217 becomes 20 71; less 61 and 1 is 59 70, *Nécessaire*, the last word of the message.

**The direction of the weekday key.** To get back to one book the weekday has to be put back, that is, one less is taken off for each day. With it put back the eight telegrams have 163 pairs of equal units, against 71 with it taken off once more and 75 with it left alone. The page on the repository words this the other way; that may only be a difference of wording.

[key.tsv](key.tsv) has the 217 different book numbers with their entries. An AI agent looked up 130 of them on the page images. The other 87 are Brice Dudout's copies for Book J; the agent checked them against the images and saw no conflict, but the lines 3151, 0838, 0918, 3382, 8667 and 6440 were partly cut off in its view.

**Blank lines.** Sittler left blank lines at the end of each letter for words of the users' own. The Dutch legation wrote *Peking* and *Tientsin* on the blank lines at the end of P and T in its copy (`targets/knobel1900/NOTES.md`), on other numbers.

| Number | Where | Meaning | Why |
|---|---|---|---|
| 7452 | end of P | *Pékin* | six uses, all fit: the railway from Tientsin, the gates, the refuge, the town about to be cut off |
| 9478 | end of T | *Tientsin* | six uses, all fit: the staff who left Paoting for it reached it; end of a railway from Peking |
| 9484 | end of T | probable: *Tsungli Yamen* | takes a protest and a note in No. 41. The telegram to Jadot of 31 May (image 539, Book J) has "protestation énergique adressée [9484]", left open in `belgium1900_book_j_nine` |
| 2170 | end of C | probable: the Peking-Hankow railway, or its company | cut by the rebels; has a northern section, staff and a loan. It is also open in image 553, "Dégâts [2170] considérables" |
| 2166 | end of C | unread | a party ready to enter into talks for a loan |

## Reading
One file for each telegram: `reading_<image>.md` (French), `translation_<image>.md` (English), `decryption_<image>.txt` (output of the key).

Marks: `{+x}` supplied by us; `[?x]` probable, either a blank line with a meaning taken from the context or a group one figure from the word that fits; `[... 1234: x]` not read. The book gives infinitives and singulars; the endings, accents and stops are ours. *Cosaque*, *Balliau* and *Paoting* (No. 43) are spelt in letters and syllables.

- **28 May:** rebels have cut the railway; the powers have ordered an escort of sailors ashore.
- **31 May:** Changhsintien is destroyed; six months to restore traffic. He asks leave to borrow men from the Austrians.
- **3 June:** the railway builders were attacked on the way to Tientsin; at his request the Russian minister is sending Cossacks to look for the missing. Peking may be cut off at any moment.
- **4 June, urgent:** Peking will probably be cut off at any moment; one telegraph line is left. The ministers ask their governments that the commanders of the squadrons be charged with the necessary measures if the rising gets the upper hand.
- **7 June, No. 41:** he wants more than repair of the damage: an additional guarantee for the subscribers to the loan.
- **7 June, No. 42:** a party we cannot name (2166) is ready to enter into talks for a loan of £200,000. Whether it would lend or borrow is not known. Brussels should send a negotiator and not mind the crisis, which cannot last. The siege of the legations began on 20 June.
- **10 June:** a Belgian, Balliau, has disappeared between Paoting and Tientsin.

## Agreement with other sources
Compared after the additive was found. Images 539 and 551 then helped with single words, as said below, so for those words they are not independent. Images 539 and 553 failed their own frequency control in `belgium1900_book_j_nine`.

- **No. 37 and Book J.** To Jadot on 30 May (image 532, read by Brice Dudout): "Il faudra six mois pour rétablir [le] trafic." No. 37, the next day: six months to restore traffic.
- **No. 39 and Book J.** Image 542, 2 June: all who left Paoting [...] Tientsin "excepté Ossent, Madame Astier et deux Italiens". No. 39 has the same four missing.
- **No. 40.** Conger to Washington on the same day: "It is possible we may be besieged in Pekin, with railways and telegraphs cut", with the same request for the admirals ([FRUS 1900, d117](https://history.state.gov/historicaldocuments/frus1900/d117)). George Lasry had suggested, as possible and not proven, that this telegram was about that request.
- **No. 41.** Image 539, 31 May: a protest sent "dès [la] première heure" and renewed that day. No. 41 calls the step of 31 May the first; the two do not quite agree. This image supports 9484.
- **No. 43.** Image 551, 8 June: "[J']apprends aujourd'hui pour [la] première fois" that a Belgian, Balliau, is missing. It was used for the slips 0476 and 5231 below.

## Transcription doubts
Five groups give a word that does not fit and are one figure (or one exchange of figures) away from one that does. Each group has 36 neighbours at one figure, so a word that fits suggests a slip and does not prove it. The image was not seen, and each stays probable.

- 3193 *enquête* (No. 38) - read: 2193 *danger*; checked: decode (image not seen by us); "en cas de danger grave"
- 0301 *n'ajoutez rien* (No. 42) - read: 0001 *à*; checked: decode (image not seen by us); "suite à télégramme"
- 0476 *apposer* (No. 43) - read: 0480 *apprendre*; checked: decode (image not seen by us); image 551
- 5231 *licence* (No. 43) - read: 5221 *li*; checked: decode (image not seen by us); Bal-li-au, as in image 551
- 2152 *cupide* (No. 43) - read: 2170, blank line; checked: decode (image not seen by us); 8657 for 8675 before the swap; the weakest of the five

9116 *télégraphe* (No. 40) is read as *télégramme*, which is the line before it, 9115.

## Remaining gaps
- 5710 *au minimum* (No. 35), 0573 *artistique* and 5471 *marché mauvais* (No. 37, last two words): the printed entries do not fit - blocker: workable; the figures should be compared with the images
- 5094 (Nos. 39 and 42) is a person by the sense: he or she puts off a departure, has a family, and asks for the telegram about the loan. The printed entry is *Kreutzer*, a coin; it may stand for that name or one like it, or for another person - blocker: open-codes
- 2166: blank line with the legation's own word - blocker: open-codes; the copy in Brussels would settle it
- 2170 and 9484 are only probable - blocker: open-codes

## Open avenues
1. Compare the unread groups with the images of RZ 201/18497.
2. Look for the received copies or the legation's drafts in the Belgian Foreign Ministry archives. No. 36, of about 30 May, is not in the German file.
3. Book L, the long telegram to Jadot of 30 May, gives no clear peak in the same test: 19 common words in 293 units, the next best 15.

## Escalation
- [x] siblings - the eleven Book J telegrams, compared above
- [x] clear-pages - none known
- [x] known-keys - Sittler 1879
- [x] print - FRUS 1900, one telegram; *China No. 3 (1900)* only as quoted by George Lasry; no Belgian printed collection searched
- [x] key-rebuild - done
- [ ] retry - not done: the images were not seen

## Prior work
The repository's pages of these telegrams, as they stood later on 27 December 2026, carry this reading as a proposal and mention a separate one by George Lasry, submitted on the same day. As the pages report it, he also has "danger" in No. 38, takes *Kreutzer* (5094) as the name of the person in Nos. 39 and 42, writes "grandes puissances de l'Europe" in No. 40, and gives the missing employee of No. 43 as "Baillau" where we have *Balliau* ([540](https://www.ww1ciphers.com/message/paaa-rz201-18497-img540), [543](https://www.ww1ciphers.com/message/paaa-rz201-18497-img543), [546](https://www.ww1ciphers.com/message/paaa-rz201-18497-img546), [554](https://www.ww1ciphers.com/message/paaa-rz201-18497-img554)). We have not seen his full text, and we do not know whether it was made without this one. No count here is changed by it.

On 27 December 2026 we found no reading on the repository's site or here (main, issues and pull requests), and web searches found none. DECODE, Belgian printed documents and the Brussels archives were not searched.

## Tools
Claude Opus 5.6, run as an agent by minimumnz, did the search, the look-ups, the readings and the translations. Two further AI agents reviewed the first version. No person has checked the readings.

Tests: [verification/README.md](verification/README.md).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Bouillard, engineer of the Peking–Hankow railway, Peking, to Jean Jadot, engineer in charge of the construction of the Peking–Hankow railway, Hankow, 30 May 1900](https://www.ww1ciphers.com/m/11254) (his count: deciphered). A telegram this folder did not hold as a document (Bouillard to Jadot, catalogue 12351): his reading, copied here.
- [Maurice Joostens, Belgian Minister, Peking, to Jean Jadot, engineer in charge of the construction of the Peking–Hankow railway, Hankow, 29 May 1900](https://www.ww1ciphers.com/m/11252) (his count: 23 of 23 (deciphered)). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
