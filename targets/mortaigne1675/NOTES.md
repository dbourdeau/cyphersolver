# Johan Bertram de Mortaigne to The Hague, Stockholm, February and March 1675

Two French letters partly in number cipher, among the papers of the Grand Pensionary Gaspar Fagel: Nationaal Archief, The Hague, 3.01.18 inv. 370, scans 0005-0009.

**Already deciphered when they arrived; no solution is claimed.** A clerk in The Hague wrote the clear words above every ciphered word in 1675. Everything here rests on that decipherment: the key is read off the clerk's words. What is new is the transcription, the key, the test of the key, the full text with a translation, a few corrections of the clerk, and two ciphered words in other letters of Mortaigne that had been left without a decipherment (*postdagh* and *Suede*, 11 signs).

## The letters

| | date | to | scans | cipher words | read with the key |
|---|---|---|---|---|---|
| F | 3/13 February 1675 | "Monsieur Fagel Griffier des Estats Generaus" (the clerk of the States General) | 0007 right, 0008, 0009 left | 122 | 121 |
| M | 2 March 1675 | "Monsieur Fagel Conceiller Pensionaire" (Gaspar Fagel) | 0005 right, 0006 left; address on 0007 left | 41 | 41 |

162 of 163 cipher words (99.4%), 866 signs. Counted by `scripts/decode.py`: a word is read when every sign can be read and has a value in `key.tsv`. The word left over is *expedié* (F, 8R11): its second sign is under a blot, and the *x* comes from the clerk.

### What they say

Sweden, paid by France, had just moved an army into Brandenburg, an ally of the Dutch. At the same time the Swedish envoy in The Hague, Edvard Ehrensteen, was negotiating a treaty of mutual guarantee.

- **February.** The draft that Ehrensteen sent home had pleased the Swedish Senate. Then the Hamburg papers reported that the Dutch would declare war. Mortaigne went to see the friends of his who were still in town, almost all the senators being away, and told them that nothing was decided: The Hague had only put off for six weeks the disbanding of some companies of foot. He was told that the Senate had corrected "some small things" and sent the draft to the King to be signed, and that the messenger was on his way to Holland. One of his own countrymen warned him that the King does not always follow his Senate. He also passes on a report that the Elector of Brandenburg had a Count of Nassau in Paris to treat with France, and does not believe it.
- **March.** The approval is late because Ehrensteen has reported that Fagel told him war could not be avoided unless the Swedish army withdrew into Pomerania. Mortaigne tells Fagel, politely, that he will know best how far he opened himself to that minister, and that he has assured people in the Senate that this was no more than the States had said three months earlier.

### Who wrote them

Both letters end with a paraph and no name. The writer is Johan Bertram de Mortaigne:

- the same paraph and the same hand are on Dutch letters in the same volume, which the office endorsed "Mortagne" and some of which are signed Mortaigne (scans 0010 and 0020-0021);
- his account in the volume (scan 0010 right) starts when he left The Hague on 7 December 1674, at 12 guilders a day;
- the States General's papers list his letters to the griffier Fagel from Stockholm, January to July 1675, among them one of 3 February and one of 2 March, and call him "extraordinair commissaris" (1.01.02 inv. 12585.70, not digitised);
- the resident Rumpf, writing from Stockholm on 29 June 1675, names "de heer Bertram de Mortaigne" (1.01.02 inv. 11673, scan 0296 left). The register signs him "Mortaigne" or "J: D: Mortaigne".

He was the son of a steward of the States General, held that post himself from 1639 to 1657, was consul-general in Algiers in 1663-1664 and commissioner in Munster in 1670. He died on 13 September 1697. His brother Barthold was a Swedish officer, and for years he tried without success to become Dutch envoy in Sweden or Swedish envoy in The Hague; the inventory of the family's papers thinks he may have spied for Sweden (Nationaal Archief, inventory 1.10.92, introduction and section III). The resident in Stockholm during his mission was Christiaan Constantijn Rumpf (`targets/rumpf1675`, another cipher). The inventory of the Fagel papers links inv. 370 with the exchange of ratifications of the Dutch-Swedish trade treaty of 26 November 1675: that was his second journey, in 1676, and those letters are in clear.

## The cipher

One sign, one letter; no word signs and no names in code. Three rows run side by side:

- numbers in alphabetical order, four for the vowels *e a i o u* first (1-16, in the order e, a, i, o, u), then two for each consonant from 17: b 17-18, d 19-20, g 21-22, m 25-26, p 27-28, r 29-30, t 31-32, x 33-34, y 37, s 41-42, q 43-44, n 45-46, l 47-48, h 49-50, f 51-52, c 53-54;
- a fifth number for each vowel, 55-59: a 55, e 56, i 57, o 58, u 59;
- letters that stand for other letters: the vowels turn round (e = a, a = i, u = o, o = u) and the consonants go one step on (q = l, r = m, long s = n, t = p, x = r, y = s, z = t), with pairs c = g and g = c, h = d, b = f.

The first row gives e the numbers 1-4 and a 5-7; i 8-10, o 11-13 and u 14-16 have three. Not used in these letters: 23, 24, 35, 36, 38-40. By their place 23-24 could be k; that is a guess and is not in the key.

He spells by ear, in cipher as in clear: *cenat*, *cepmaines*, *casasion*, *lisensier*. `reading_fr.md` is in modern spelling; `text_original_spelling.md` keeps his.

`key.tsv` was made from the clerk's words over letter F alone. b, c, h, r and 34 occur once in the two letters, and their values rest on one word each.

### The cipher in use

- On 9 March 1675 Mortaigne asked the griffier to write to him in it: "vous pouries vous servir du chifre et vostre subscription en lieu de mon nom pouroit estre au sieur Engelbrecht a Stockholm". His letters came under cover to a merchant there, Rouland, through his correspondent in Amsterdam, Johan Bosman (1.01.02 inv. 11673, scan 0142 right).
- There was a reason for a private cipher and a false name. On 10/20 March 1675 the resident Rumpf reported that a secret resolution sent to him in cipher had been known all over Stockholm before he received it, and that the ambassador Ehrensteen and the Swedish secretaries "het cijffer van haer ho: mo: griffie bekent moet sijn", must know the cipher of the States General's office (same register, scan 0146 left). That is the States' cipher, not this one. The link between the two reports is our inference.

## Tests

- **Two copies.** The signs were copied twice, by two readers who did not see each other's copy: 863 of 866 the same. The three differences were settled on the image (below).
- **Held out.** Key from letter F, fixed before the test, applied to letter M: 213 of 220 signs (96.8%) agree with the clerk; the best of 1,000 shuffled keys reaches 69 (31.4%). The pass mark, 90% against less than 40%, was written down first (`verification/test_plan.md`). The seven signs that differ are spelling (*agreasion* for the clerk's *aggreation*). This was not fully blind: whoever copied the signs had seen the clerk's words.
- **Another letter, no decipherment.** The States General's register of incoming letters has Mortaigne's letter of 10/20 April 1675 (1.01.02 inv. 11673, scan 0208 left, received 5 May). Its only ciphered word, 27 11 41 31 19 6 21 49, has no clear word with it. The same key gives *postdagh*: "vermits voorleden postdagh", "as last post-day". Eight signs of eight, in Dutch, in a different archive. `targets/paets1675_apr` noticed this line and rightly said that it was not in Paets's key.
- **A word the clerks left blank.** The same register (scan 0109 left) copies his letter of 9 February 1675 with gaps where the cipher stood, but keeps three numbers: "sa maj.te de 42: 14: 2. de". The "Secreet" copy in inv. 370 has a blank there. The key gives *sue*: "de Suede". Text and comparison in `letter_9_february.md`.
- **Check.** A third reader, not involved in the work, copied all signs again, decoded 12 lines drawn at random before opening the solution, and compared the reading with the images. No sign and no cipher word changed; eight clear words and an address were corrected.

Commands: `python3 -I scripts/decode.py`, `python3 -I scripts/heldout.py`.

## Where the key corrects the clerk

- F 7R16: *m'a obligé*; the clerk has "me".
- F 8L8: *lisensier*, licencier, to disband; the clerk has "les censeurs", which gives no sense.
- F 8L19: *il l'avoit envoié*; the clerk has "on".
- F 8L2: *ces scrupules*; the clerk has "ses".
- F 8R14: the cipher stops at *monseigne*; the clerk finishes the word.
- M 6L5: *guarandie*; the clerk has "guarande".

## Doubtful signs

- [x] F 8L11, first sign of *signé* - read: 41; checked: image; the tail of the clerk's g covers the second figure, 41 and 42 are both s.
- [x] F 8L19, third sign of *l'affaire* - read: b; checked: image; the second reader had 6. The stem is straight.
- [x] F 8L11 and 8R2, last sign of *Roi* - read: 57; checked: image; written over something, the third reader first thought of 37 (y).
- [x] F 8L1, *leurs* - read: 47 1 14 29 42; checked: image; 1 and 14 are written above the line.
- [ ] F 8R11, second sign of *expedié* - under a blot; not read.

## The rest of the volume

All 42 scans were looked at. There is cipher only in these two letters. Scans 0001-0002 are a deciphered copy of a third letter that was partly in this cipher (`letter_9_february.md`). The rest is in clear: letters in French and Dutch from February to July 1675, the account, letters of May to August 1676 from Stockholm and of September 1676 from Danzig, several in duplicate. This corrects `research/leads.json`, which says that inv. 370 shows no cipher.

## Other letters in this cipher

- The key was compared by script with every key file in this repository for targets of 1660-1709 (240 tables with at least eight signs in common). The best agreement is 3 of 12 signs, which is chance. It is nobody else's key here: not Rumpf's, Van Haren's, Paets's, Heemskerck's or the States General's of 1673.
- The search of 23 December in `research/hunt_2026-12-23/nordic` went through the neighbouring Fagel volumes on Denmark and Sweden; its lists have no letter in this cipher.
- His letters to the griffier Fagel of 1674-1675 (1.01.02 inv. 12585.67 and 12585.70, about forty, with the letters of 3 February and 2 March) are the likeliest place for more of this cipher. The archive has not digitised them.
- The States General's register of incoming letters for 1675 (1.01.02 inv. 11673) copies some of his letters: thirty-five entries received between January and July 1675 (his letter of 6 July stands there twice). The pages were looked at one by one (scans 0028-0179, 0197-0203, 0207-0209, 0222-0223 and 0226-0320; the others from 0180 to 0225 were searched in the machine text only, where his name does not occur). Only two of the letters show cipher: 9 February (scans 0108-0109, three numbers and dotted gaps) and 10/20 April (scan 0208, one word). The rest are in clear. The last is of 10 July 1675 (scan 0309), when he was leaving Stockholm after the declaration of war. Scans 0001-0027, before 12 January, were not read.

## Prior art, 25 December 2026

- This repository: no target, catalogue entry or lead on these letters. The harvest of 11 November 2026 (`research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`) lists inv. 370, whose inventory entry says that some letters are partly in cipher.
- Web searches for Mortaigne, Stockholm, 1675 with Fagel, Ehrensteen, Rumpf and the treaty: no edition of the letters and no key found. K. Wirta and H. Hannula, "Trade must go on" (*Legatio* 5, 2021), on Dutch-Swedish trade in 1675-1679, was searched and does not name him.
- Not seen: J. Römelingh, *De diplomatieke betrekkingen van de Republiek met Denemarken en Zweden 1660-1675* (1969), which covers these years and may cite the letters.

Photographs: Nationaal Archief. No image is copied here.

## Remaining gaps

- The second sign of *expedié* (F, 8R11) is under a blot. Blocker: illegible on the published scan. The clerk's word gives the sense.
