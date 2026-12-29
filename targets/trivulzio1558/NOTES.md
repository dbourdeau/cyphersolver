# Cardinal Trivulzio on Lorraine and Montmorency, Poissy, 20 November 1558

Status: in progress. 27 of about 43 cipher words are read (about 63%); the rest is blotted on the film. Key state: recovered; it was already in print. No catalogue entry; lead of issue #4887.

Three lines of digits in a letter of Cardinal Antonio Trivulzio, papal legate in France, to Cardinal Carlo Carafa in Rome: Biblioteca Apostolica Vaticana, [Barb. lat. 5713, f. 134r](https://digi.vatlib.it/view/MSS_Barb.lat.5713/0155). The peace talks of Cercamp and Cateau-Cambrésis were going on. Bryce Adams found the leaf (issue #4887) and read the clear parts (issue #4970).

What is read: there is little understanding between the Cardinal of Lorraine and another man, probably the Constable Montmorency; each secretly sends men and letters to somebody whose name is blotted, and to others.

## The key

`key.tsv`: the cipher of this legation, printed by [Aloys Meister (1906), pp. 196-197](https://archive.org/details/diegeheimschrift00meis/page/n211/mode/1up) and again on pp. 285-286, from Vatican Archives, Conc. 133, f. 94. Digits stand for letters, syllables and names; 1 and 2 are often nothing. Many digits have two values, and an 8 has two forms which the film hardly shows apart. So the division of the line depends in part on the sense. The project's test of 29 December 2026 ([`research/issue_leads_2026-12-29_barblat5713`](../../research/issue_leads_2026-12-29_barblat5713/README.md)) found long Italian words of 46 letters in all with this key, and at most 14 in 500 trials with shuffled values.

## The count

`words.tsv` has 38 places. Three of them stand for more than one lost word (2, 2 and 4 words, estimated from the space). That makes about 43 words, 16 of them holes. *Segretam.* is an abbreviation (*segretamente*) and counts as written. The issue counts digits (about 130 of 170); we count words.

## Transcription doubts

- end of line 1 - read: 85 5 ("si g") by Bryce Adams; checked: image; the digits look like 8 3 5, so "non si" is left open
- code after "Loreno et" - read: 05 with a dot below, the Constable; checked: image; blotted, the dot is not certain
- code after "lettere a" - read: not read; checked: image; a dot stands over the blot
- start of "questi" - read: 87 08 5; checked: image; partly blotted

## Remaining gaps

- the left ends of the three lines and the name after "lettere a" - blocker: `illegible` on the black-and-white film; a colour photograph could show them.
- the edition - blocker: `workable`. Jean Lestocquoy, *Correspondance des nonces en France: Lenzi et Gualterio, légation du cardinal Trivultio* (Acta Nuntiaturae Gallicae 14, 1977) covers this legation and was not opened by anyone here. It may print the passage in clear. Until then this is not called a first reading.

## Escalation

- [x] siblings: Bryce Adams looked at all 183 inner images of the volume: no other cipher and no decipherment
- [x] clear-pages: ff. 133v and 135r are in clear and do not repeat the passage
- [x] known-keys: Meister's key fits
- [ ] print: Lestocquoy 1977 to be opened at 20 November 1558
- [n/a] key-rebuild: the key is known
- [ ] retry: after a better photograph

## Credit

Bryce Adams: finding, copy and reading (text CC BY 4.0, code MIT). Aloys Meister: the key (1906). The project's review (an AI agent): the first match of the key (issue #4887), the comparison with the image, the word count, this note. The library's image is not copied. No person has checked the reading.
