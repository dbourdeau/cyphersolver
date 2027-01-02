# benessa1530: five cipher letters from Ragusa to King Ferdinand's court, 1530 ("Angelus Caraphus")

Status: read in part. 1624 of the 1639 cipher words that can be seen are read (99.1%): 1567 straight from the key (95.6%), 57 with a letter that the clear text of the time supplies. **Two of the four pages of the letter of 1 October are not among the archive's scans**; with their cipher words counted as unread the share is 88-91%, because their number is partly a guess (about 190); the letter of 1 October by itself stands at 44.6%. Every other page is covered. Andrew Beling, with AI agents, 2 January 2027.

**The letters were read at the time.** Three have a clear version in the same archive units and the other two have their clear text between the lines. No first reading is claimed. New here: the key, worked out from the first letter alone; the letters as they were sent; the name Damianus Benessa, which the archive's entries do not give; the real dates of the first letter and of that of 1 October, which the entry lists under 20 August and 1 September. No print of them was found.

[Reading](reading.md) · [English](translation.md) · [clear text of the time](contemporary.txt) · [output of the key](decryption.txt) · [key](key.tsv) · [word by word](words.tsv) · [copy](transcription.txt) · [second copies of two letters](transcription_second.txt) · [doubtful signs](doubts.tsv)

## What they are

"Angelus Caraphus" writes from "Naples" to Ioannes Franciscus Ritius of Pavia, at King Ferdinand's court. Both the name and the place are a cover. The clear version of the letter of 1 October ends "Damianus benessa. Datum ragusij prima die octobris". **It is the only one signed Benessa.** That of 18 September has "Ragusij xviij septembris. Data neapoli xxix augusti" and no name. We give him the other four because they have the same key, the same cover name and the same addressee.

That he is the humanist poet Damjan Beneša of Ragusa (1477-1539) is our inference. It rests on the name and the city; on the learning of the letters, which quote Virgil and bring in Demosthenes, Cato and church history; and on a remark of 25 November, where the writer thanks Ritius for offering "my work" to the Emperor and asks for a copy if it has been printed. No document we have seen says so outright.

The clear date at the foot is about a month too early in all five; the true one stands in cipher or in the clear version. He reports from inside the government of Ragusa: letters read in the senate, a merchant's news brought into the Small Council. Ragusa paid tribute to the Sultan, so such letters were dangerous, which would explain the cover; the letters do not say so.

- **September.** The sanjak-beys of Herzegovina and Bosnia have invaded Poljica because its people refused a new tribute of 37 aspers a man. An invasion of Bosnia now would find the people ready; to wait until the Sultan has gathered his whole strength would be a mistake.
- **18 September.** Troop movements from Vidin to the Drava. The Ragusan envoys' letters from Constantinople. A landing in Epirus with a land campaign at the same time. Eastern goods must now go through Constantinople, to Lodovico Gritti's profit.
- **1 October.** Twenty thousand horse are expected at Belgrade; three galleys are being built for the sanjak-bey of Bosnia. Peace with the Turk would empty "that kingdom" as it emptied Dalmatia (from the clear version). A fleet for the Red Sea is to disturb the Portuguese trade with India (from the clear version).
- **25 November.** Ivan Karlović alone still fights in Croatia and asks Ragusa for help, which it refuses. A Turkish force is destroyed in Poljica.
- **11 December.** How to draw up an army against the Turks. King Ferdinand's envoy is held under guard in Constantinople.

## How they were read

The cipher is a simple alphabet: one sign for each letter, one sign for *qu*, words kept apart. i/j and u/v share a sign.

1. The lead agent opened the units and saw that the later letters have clear text over the cipher. It had therefore seen glosses of sister letters.
2. The first letter has none. A second agent got only its images and was told that the language might be Latin or Italian. It had no key, gloss or sister letter. It copied 2,580 signs, ran a hill-climbing search on the letter frequencies and trigrams, and put f and x right by hand. The key was frozen with a hash at 05:14 UTC on 2 January 2027.
3. A third agent copied the same letter again by shape. Of the 2,580 signs, 2,568 agree (99.5%).
4. A fourth agent copied the letter of 18 September by shape, without the key. The frozen key reads it: 482 of 508 words. A fifth agent later copied this letter again by shape: 3,113 of 3,129 signs agree (99.5%).
5. The clear version of the first letter was found only after its key had been frozen. All three clear versions were then copied by an agent that had not seen our readings, and compared. They agree in substance.
6. In the other letters three values were added: *y*, *rum*, and *que* for the *qu* sign at the end of a word. They touch 12 words; without them 1555 of 1639 come straight from the key (94.9%).

`docs/_validate.py`: pass (reading -2.04 per letter, random keys -5.67, keys fitted to shuffled signs -3.60). From a random start the same search on the real signs reaches the score of our key.

## Count

| Letter | cipher words seen | straight from the key | with the words the clear text shows | holes |
|---|---:|---:|---:|---:|
| September 1530 ("Naples, 20 August") | 444 | 430 (96.8%) | 443 (99.8%) | 1 |
| 18 September 1530 ("Naples, 29 August") | 508 | 486 (95.7%) | 505 (99.4%) | 3 |
| 1 October 1530 ("Naples, 1 September") | 153 | 147 (96.1%) | 153 (100.0%) | 0 |
| 25 November 1530 ("Naples, 25 October") | 191 | 179 (93.7%) | 186 (97.4%) | 5 |
| 11 December 1530 ("Naples, 10 November") | 343 | 325 (94.8%) | 337 (98.3%) | 6 |
| all pages seen | 1639 | 1567 (95.6%) | 1624 (99.1%) | 15 |
| with the two pages not scanned | 1,784 to 1,850 | | 1624 (88-91%) | about 205 |

1567 words come from the signs as first copied. In 1,230 of them the copyist noted no doubt about any sign. Of the 190 unseen words, 85 can be made out on fol. 6r, which shows through the next page (scan 06); they were read with the help of the clear version, so they are not counted as read. The 105 for fol. 5v are a guess from the pages on either side; 60 to 126 is possible, which gives 91% to 88%. The letter of 1 October alone has 153 of about 343 words (44.6%).

## Where the cipher and the clear version differ

- September: the cipher has "quintio bellum in gretia gerenti", T. Quinctius Flamininus, who proclaimed the liberty of Greece. The clear version has "quinetiam bellum in grecia gerenti", which loses the name.
- September: "bernardo de poza"; the clear version has "de puzio".
- 18 September: the cipher has "auriam", the clear version "doriam": Andrea Doria.
- 1 October: the letter has "de optione huius regni statu", the clear version "de optimo", which the sense needs.
- 1 October: the clear version is not word for word. For "commendentur" it has "mittantur", for "qua metus expectari futuras hostium impressiones" "qua creditur hostium impressionem futuram".

## Weak points

- Only the two letters wholly in cipher were copied twice. The other three rest on one copy each. In those a second agent looked again, by shape alone, at 60 words chosen at random (57 the same, 3 differ in one or two signs) and at all 36 words with a doubtful or wrong sign.
- The first copyist says that the values of the signs became plain while the copy was being made. The second copy, which does not have this fault, agrees.
- In the letters of 1 October, 25 November and 11 December the clear text above the cipher was visible to the copyist. Those letters do not test the key.
- 57 words have a sign that does not fit the key. In most of them the second copyist saw the same wrong sign, so they are the writer's own slips; `doubts.tsv` gives the place of each.
- Eleven words of the first two letters are written in two parts (at a line end or with a wide gap) and are joined in our copy.
- *Calus* ("quo maturius calus fieret", September) is clear in the cipher and in the clear version. It may stand for *callus*, the hard skin that practice gives; that is a suggestion.
- The clear versions were copied once. "Ignavi ingenii", said there of Sultan Selim, is the opposite of what the sentence needs; our English follows *gnavi*.
- The clear Latin of the letters of 1 October, 25 November and 11 December was read against the page a second time after the check had found errors in it; ten words were put right. None of them is in cipher.

## Who knew them before

- The office at Ferdinand's court in 1530, as the clear texts show.
- The archive's entry for the letter of 18 September: cipher, "deliberately misdated according to Gévay", deciphered text enclosed, under the name Angelo Caraffa. The entries do not name Benessa.
- This repository's catalogue, former entry 498. Entry 498 listed 1-5-20; Brice Dudout reported its contemporary glosses, 27 October 2026. The entry has the sender as Angelo Caraffa. Its source list does not have 1-5-1 or 1-5-13. He read one letter of that entry, 2-2-19, in another cipher (`ferducci1532`).
- This repository's lead 2690 (16 November 2026) has the letter of 18 September, fol. 64-67, from the Hungarian inventory, and closed it as read because a decipherment is filed with it. It says the unit is not online; it is now.
- Vlado Rezar, "Pisma Damjana Beneše europskim vladarima", *Povijesni prilozi* 42 (2012), 191-214, prints three letters of Benessa of 16 June 1534 and infers from them earlier ones to Ferdinand. We searched the text layer of the article for the names, for Ferdinand and for cipher, and found no mention of these five, the cipher or the cover name. It was not read through, and the check did not look at it again.
- Gévay's volumes for 1528 to 1532 were searched in the machine-read text only ("Caraph", "Ragus"): nothing. Such text has errors, so this is not proof.
- This repository (targets, catalogue, leads, pull requests and issues): searched on 2 January 2027. Nothing but entry 498 and lead 2690. Zenodo records (DataCite index, same day): nothing under Benessa, Beneša or Caraphus.

## The source

Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv, Vienna, Staatenabteilungen, Türkei I. The scans are open on the archive's site; no image is in this folder.

- 1-5-1, fol. 1-15: https://www.archivinformationssystem.at/detail.aspx?ID=6197053 (15 scans)
- 1-5-13, fol. 64-67: https://www.archivinformationssystem.at/detail.aspx?ID=6197121 (5 scans)
- 1-5-20, fol. 84-87: https://www.archivinformationssystem.at/detail.aspx?ID=6197185 (5 scans)

Independent AI check: pages drawn by lot, 771 of the 1,639 cipher words (47%), were copied again without the key or the reading. No key word was refuted and the counts are the same. No person has compared the readings with the scans.

## Transcription doubts

The review of 2 January 2027 did not open the image; the checks named here are the contributor's.

The full list, sign by sign, is [doubts.tsv](doubts.tsv). The places that leave a hole, and three that the clear text settles:

- DOCAVLDA (September, line 32 of page 1) - read: impendi[...]; checked: image, decode, transcription; the word is not complete
- P I J D (18 September, line 1.02) - read: [...]ubi; checked: image, decode, transcription; the first sign is a thin stroke standing apart
- XSVIGAD (18 September, line 2.29) - read: conu[...]; checked: image, decode, transcription; the A joins the bar of the D
- XSOOAQFDSAX (18 September, line 2.32) - read: commertio[...]; checked: image, decode, transcription; the last two signs are small and stand in the fold
- TMEMFS (25 November, line 1.04) - read: l[...]gato; checked: image, decode; the second sign is filled with ink
- IVEMQD? (25 November, line 1.11), GSBF? (1.18), DVRABFDQAO (1.21) and the word after it - read: ungari[...], host[...], infest[...]rem, [...]; checked: image, decode; torn or repaired paper
- DVAQFD? (11 December, line 1.03), BMOMVLQVA (1.07), JLDVAABD (1.08), XMFMRQMXF?QI? (2.06) - read: inerti[...], samandr[...], bdine[...], catafract[...]; checked: image, decode; torn edge or fold
- QMLMXFMO (11 December, line 2.16) and LATTS (3.21) - read: r[...]dactam, [...]ello; checked: image, decode; slips or a hard gloss
- OMTTSQ (September, line 1.11) - read: [f]allor; checked: image, decode, transcription; the first sign is small and square; the clear text has the word
- OMFIQD? (September, line 1.05) - read: maturi[us]; checked: image, decode, transcription; the last sign is a light curve at the edge; the clear text has the word
- QA (September, line 1.07) - read: [t]e; checked: image, decode, transcription; the clear text has the word

## Remaining gaps

- Fol. 5v and 6r of the letter of 1 October. Blocker: needs-physical-access. The archive's series goes from fol. 5r (scan 05) to fol. 6v (scan 06). A scan of that opening would settle it. What the pages say is known from the clear version.
- 15 words with lost or doubtful signs at torn edges and folds. Blocker: illegible. The paper is torn or folded there, and the clear text does not cover the word or does not give these letters.

## Escalation

- [x] siblings: all units of Türkei I for 1530 described as in cipher were opened; five letters in this key
- [x] clear-pages: clear versions of three letters, clear text between the lines of two
- [x] known-keys: not needed, the key is recovered
- [x] print: Rezar 2012 (searched, not read through); Gévay 1528-1532 (machine-read text only)
- [x] key-rebuild: complete for the letters used; k and w do not occur
- [n/a] retry: the open words are torn or folded away
