# knobel1900: the Dutch minister in Peking asks leave to join a demand for an audience, 9 June 1900

Status: read (56 of 56 units).

German Foreign Office, Political Archive (PAAA), RZ 201/18497, image 556: form of the Peking telegraph office, F. M. Knobel to the Foreign Ministry at The Hague (telegraph address "Celer"). One of the original telegrams found buried near Tungchow after the relief of Peking. Lead 12304. We have not seen the image.

**Transcription and analysis: George Lasry**, [The WWI Cipher Repository](https://www.ww1ciphers.com/message/paaa-rz201-18497-img556), where the telegram stood as not deciphered on 26 December 2026. He had established the four-figure units and the cut from the first figure, and reported that a comparison with Sittler's dictionary of 1879 gave no reading. The book is Sittler's all the same: the legation had renumbered its pages. The key and the reading are ours.

## Key
The book is F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th edition, 1879 ([Google Books](https://books.google.com/books?id=lFZ9RQuvWCMC)): 100 pages of 100 numbered lines. Its page headings are blank, and the instructions tell correspondents to agree on a numbering of their own. A unit is two figures of page number and two of line.

| Pages of the book | Number used by the legation |
|---|---|
| 1-16 | 15-30 |
| 17-47 | 50-80 |
| 48-66 | 31-49 |
| 67-100 | 81-99, then 00-14 |

So the count starts at 15, and pages 17-47 change places with 48-66. All 100 are in [key.tsv](key.tsv): 80 are seen in the papers or the telegram, and 20 are filled in from the pattern. Among those 20 are pages 48, 66 and 67, next to the cuts, so the exact place of the cuts is inferred.

**Where it comes from.** The legation's own papers of November 1900 to March 1901 (Nationaal Archief 2.05.90) have the French words with the groups: eight drafts of telegrams sent, one telegram received, and an undated pencil list of groups with their words. That gives 199 pairs, 161 different groups, in [drafts.tsv](drafts.tsv). The printed entry is the word written there, a form of it or the phrase it belongs to, with two kinds of exception. Six Chinese names stand on lines that are blank in the book, which Sittler left at the end of each letter for words of the users' own: 3744 *Li Hung Chang* at the end of L, 8946 *Peking* and 8948 *Port Arthur* at the end of P, 0975 *Tientsin* at the end of T, 1460 *Weihaiwei* at the end of W, and 3480 *Kiaotschou* on the last blank line before K, which belongs to J. And 0325 in the telegram received is *Sous* in the book, where the legation wrote *spéciale* (see below). The clerks drew a stroke after every fifth figure, which is why the telegram is in fives.

**The Hague wrote in the same code.** The telegram received of 24 December 1900 (scan 43) came in fives; pencil strokes cut it into fours, and the legation wrote the words below. De Beaufort lets Knobel sign the joint note, with a reservation: *Je vous autorise à signer [0325] réserve que gouvernement hollandais se réserve liberté de ne pas participer aux mesures de force qui pourraient résulter de un refus de Chine.* The book gives *sous réserve*, "subject to"; the legation read *spéciale réserve*, and *Spécial* is line 45 of the same page. Either 0325 is right and the legation misread it, or 0345 was meant. A telegram in clear English of the same day (scan 44) gives the leave to sign without the reservation.

**The groups of June 1900.** Of the 53 different units of the telegram of 9 June, 16 also stand in these papers with their word, and all 16 agree with the reading.

## Reading
[Reading](reading.md), in French; [translation](translation.md); [output of the key](decryption.txt). The key was applied as it stood, with no change for this telegram.

The British minister has suggested that the diplomatic corps demand an audience of the Emperor and declare that the powers will restore order themselves if the rising is not put down at once. Knobel asks leave to join. The other representatives have leave already or are asking for it. His archives are in safety at the Russian legation.

## Printed sources
We found no printed text of this telegram. Its first part is nearly word for word the telegram of the French minister, Pichon, to Delcassé of the same day (*Livre jaune*, Chine 1899-1900, No. 52), so the two ministers very probably worked from one text. Pichon has the Empress where Knobel has the Emperor. Conger had sent Washington the same proposal the day before ([FRUS 1900, d126](https://history.state.gov/historicaldocuments/frus1900/d126)). Neither was used for the key; we compared them afterwards. The last two sentences, on the other representatives and on the archives, are not in either.

## Transcription doubts
- none in the telegram: George Lasry's figures were used as they stand, and every unit falls on an entry that fits
- 1460 (inventory 10, scan 113, *Weihaiwei*) - read: 1460, perhaps 1469; checked: image, decode; both lines are blank, 60 at the end of W and 69 at the end of X, so the place favours 1460
- 8666 (pencil list, *presque*) - read: 8666; checked: image, decode; first written 8686, the third figure struck out and a 6 written above
- 7257 9 (telegram received, 24 December 1900) - read: 72579; checked: image, decode; the form has four figures and the fifth is added in pencil, and with it the next units are *qui* and *pourraient*, as written
- 9278 (draft of 10 February 1901, *réclame*) - read: *réclame*, the first letter written over; checked: image, decode; the book has *Réclamer* there
- 4125 (draft of 22 March 1901, *ministre*) - read: 4125; checked: image, decode; the same unit opens the telegram

## Remaining gaps
- none in the text. The infinitive *Mettre en sûreté* leaves open whether the archives had been moved or were being moved - blocker: workable; Knobel's letters in 2.05.90 may tell.

## Open avenues
1. Read the other papers of 2.05.90, inventories 10 and 11: we have used ten scans of 11 and one of 10. They may give more of the names the legation wrote in.
2. Look for other Dutch telegrams of 1900-1901 left in figures, for instance in the Foreign Ministry's archive at The Hague.

## Escalation
- [x] siblings - no other telegram of the Dutch legation in Peking is listed on the site
- [x] clear-pages - drafts of 1900-1901 with their groups, used for the key
- [x] known-keys - Sittler 1879 with its pages renumbered
- [x] print - *Livre jaune*, *China No. 3 (1900)*, FRUS 1900
- [x] key-rebuild - done
- [x] retry - nothing left unread

## Prior work
On 26 December 2026 we found no reading on the site or in this repository (main, pull requests, issues). DECODE, Dutch printed documents and the Hague copy of the telegram were not searched. The Belgian legation used the same dictionary with its pages numbered in order ([pull request #4260](https://github.com/dbourdeau/cyphersolver/pull/4260)).

Tests: [verification/README.md](verification/README.md).
