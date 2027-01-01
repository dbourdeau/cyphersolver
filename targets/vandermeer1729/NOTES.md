# Griffier Fagel to François van der Meer, Dutch ambassador in Spain, 1725-1729: three letters on a Spanish-Prussian alliance, the Vienna marriages and the Ostend Company

Status: read in part. The key gives **233 of the 246 cipher words of the three letters (0.947)**. The numbers of all 13 other words are clear on the page, except one switch number written with a dry pen. Twelve of the words fail through eight slips of the writer that the sentence puts right; one is an unexplained name.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

| text | letter | cipher words given by the key | without letter values that rest on that letter alone |
|---|---|---|---|
| D | Fagel, 26 April 1725 | **55 of 55** | 52 |
| C | Fagel, 26 December 1726 | **140 of 151 (0.927)** | 123 |
| A | Fagel, 15 December 1729 | **38 of 40 (0.950)** | 32 |
| B | States General, 21 October 1734 (already known in clear; source of the letter table) | 223 of 233 | |

All three letters are from Griffier François Fagel at The Hague to François van der Meer, ambassador in Spain (Nationaal Archief, The Hague, 1.10.29, Fagel archive). Each has one long passage in numbers between clear text.

**1725 (text D, inv. 3800, scan 12 right).**

> *Men oordeelt alhier best te wesen dat U Excellentie beleefdelijck declineren om sigh te laten gebruijcken in het menageren van een Alliantie tusschen Spagne en Pruijssen, en dat U Excellentie aen den heere van Gromkouw soude kunnen antwoorden, dat U Excellentie sonder kennisse en goedvinden van haer Ho: Mo: sig in sodanige saecken niet soude derven mesleren.*

Van der Meer is to decline politely to be used in arranging an alliance between Spain and Prussia. The ambassador can answer Grumbkow, the Prussian minister, that without the knowledge and approval of the States General an ambassador would not dare to meddle in such things.

**1726 (text C, inv. 3804, scans 65-66).**

> *Het geen U Wel Ed: Gestr: voor eenige tijd aen [my] geschreven heeft op het subject van de correspondentie [van Maillet met] het hof van de Coning van Pruijssen, namentlyk dat hy schreef op een maniere die de Coning soude moeten afhouden van engagementen met Spagne, werd geconfirmeert door dien ick geadverteert ben dat de laeste brieven van Ma[?] van Pruijssen gekomen aen den Koning al vrij veel nadenken hadde gegeven, en dat dit nadenken vermeerdert soude kunnen werden, als den Coning te verstaen wierde dat het oogmerk van de Keijser ende van Spagne was, om door middel van de houwelijcken, die de grondslag sijn van het [Weener] Tractaet, de Keijser tegenwoordig [ende] sijn successeur een Prins van [Spagne] namaels soo [groot] ende despoticq te maken als Carel de Vyfde voorheenen is [geweest]. Indien U Wel Ed: Gestr: het daer toe konde dirigeren, sonder dat gemerckt wierde met wat oogmerk dit geëmporteert, dat dieswegen periode in de brieven van Maillet aen het hof van [Pruijssen] influeerde, soude het selve mogelijck van eenig goed effect kunnen wesen.*

The last letters that came to the King of Prussia had already given the King much to think about. That could be increased if the King were given to understand that the Emperor and Spain mean, by the marriages behind the treaty of Vienna, to make the Emperor, and after him a Spanish prince, as great and despotic as Charles V. If Van der Meer could steer it so, without the aim being noticed, that Maillet wrote of this to the Prussian court, it might do some good.

**1729 (text A, inv. 3816, scan 11 right and scan 12 left).**

> *het separat articul concernerende de abolitie van de geoctroyeerde Compagnie in de Oostenrijxe Nederlanden [welck] is in Vranckrijck en oock alhier wat te sterck, ende het welcke offensie soude kunnen geven aen den Keijser, als niet over een komende met de preliminaire articulen, waerom best geoordeelt is dat articul te supprimeren.*

The separate article on the abolition of the Ostend Company was thought somewhat too strong in France and at The Hague, could offend the Emperor because it did not agree with the preliminary articles, and so was to be suppressed.

**Text B** is the source of the letter table: a resolution of the States General to the same ambassador, 21 October 1734 (1.01.02 inv. 4299, scans 158-159), half in numbers. Its clear copy stands in the register of secret resolutions (inv. 4675, scans 201-202), so its content was never lost.

## The key

**Words: a period code book.** Numbers with a mark, and plain numbers from 180, are words in inv. 1219 of the same archive, "Voor den Ambassadeur van der Meer, gaande na Spagne" (1723): one alphabetical list, with the numbers starting again for each mark. The marks are given in the head of `key.tsv`. This is reading with a surviving key, not a solution of the code.

- Text A came first. Its numbers were transcribed twice, settled and hashed before the look-up; the pass marks were written before that. An agent that had seen only the page image copied the entry of each of the 33 word numbers and its neighbours up to 20 places away. All 33 have an entry.
- A second agent got 13 lists without knowing which was which: this one, ten moved by 1 to 20 places, and two made with other code books of the same office (inv. 1211, 1713; inv. 1227, 1730). It picked this one, 9.5 of 10, as the only list that reads as Dutch. The best neighbour (+1) got 5, the two other books 0.
- All word numbers of texts C and D are in the book too, copied from it in the same way.

**Letters: a table that is not in the book.** Numbers 1 to 150 without a mark spell words. Twenty-five are switch numbers (11-15, 31-35, 61-66, 92-95, 121-125); in rising order they add 0, 1, 2 ... 24. In 1725 and 1726 the switch stands in the row before the letters, in 1729 and 1734 it is written small above the first of them. The other 125 are letters in five blocks of 25, each with the whole 25-letter alphabet once (i = j; u and v are two letters). It is the same kind of table as in the folders `keppel1728` (pull request 3953) and `fagel1724` (3950), with other numbers.

- It was rebuilt from text B and its clear copy alone and hashed before it met text A. 121 of the 130 letter signs used for it agree with one table.
- *Text A* was a weak test: only ten three-letter groups are fully covered. Score by Dutch three-letter counts -3.58; best of 24 wrong shifts -4.58, best of 10,000 shuffled tables -3.62. Sixteen values were then filled in from the sense of text A.
- *Text C* was found after that key had been fixed. With the key unchanged it reads: -4.07 on 112 three-letter groups; best wrong shift -5.83, best shuffled table -5.40. Seven of the sixteen values of 1729 (20, 45, 49, 99, 110, 112, 150) recur in words of other letters and hold. None is contradicted, unless 102 in *gewe[e]st* is not a slip.
- Text C gives 23 more values. One of them replaces a value of 1734: 53 is *h*, not *s* (it had stood for the last letter of *aangenaemheyt*, taken as *d*).
- *Text D* was found last, with the values of 1726 already fixed. Every word reads: -3.38 on 74 groups; best wrong shift -5.69, best shuffled table -4.92. It adds one value (104 = *w*) and settles two that were left over (54, 67).
- The first three blocks (1-91) are now complete, each with every letter once. Fourteen numbers of the last two blocks were never met. Thirty-two values rest on one word that is read (list: 41 75 78 103 108 126 133 136 of 1734; 90 100 102 107 129 130 131 144 146 of 1729; 56 83 88 98 113 115 120 127 132 135 138 143 of 1726; 54 67 104 of 1725).
- Twenty-one of the 25 switch numbers are met in the four texts (not 65, 94, 123, 124). Seven were met for the first time in texts C or D (14, 32, 34, 35, 63, 64, 121). The shift left over for each in the row gave the right words, except 63, which stands where 66 is needed in C but works in D.

**The phrase of 1729 in two registers.** The resolution of 14 December 1729, the day before the letter (1.01.02 inv. 4665, scan 159), speaks of "een Separaet Articul vande Accessie vanden Staet ... **concernerende de abolitie vande Compagnie van Ostende**", which the French ministers wanted set aside "ende als niet gepasseert gehouden". The secret committee's draft to Van der Meer of 26 January 1730 (inv. 4271, scan 161) has "het **separaat** en secreet **articul, concernerende de abolitie van de** Compagnie van Ostende" and "de redenen, **waerom best geoordeelt is dat articul te** seponeren". Both were found after the decode and read on the image.

## The words not given by the key

| word | written | the key gives | needs |
|---|---|---|---|
| A 9 [*welck*] | 607, stroke through the 0 | *versorgen* | stroke through the 7 |
| A 31 *prelimina[i]re* | 71 | *g* | *i* |
| C 8, 15-17 [*my*], [*van Maillet met*] | switch 15 | *nz*, *vbo nbkmmfu nfu* | switch 14; one change puts all four words right |
| C 93, 102 [*Weener*], [*Spagne*] | switch 63, dry pen | *tbbkbo*, *pmxdkb* | switch 66; one change puts both right |
| C 97 [*ende*] | 482 with ^ | *gecanonneert* | 482 with v |
| C 105 [*groot*] | 140 with a line under it | a letter | 140 with two dots (book, scan 16) |
| C 116 [*geweest*] | 102 | *d* | *e* |
| C 141 [*Pruijssen*] | 224 without a mark | *accrochement* | 224 with the wave, as earlier in the letter |
| C 48 *ma* | 22 45 | *ma* | not settled; perhaps short for Maillet |

They were transcribed as they stand and are not counted. The corrections were seen after decoding, from the sense. In text B ten words differ from the clear copy (list in `B_words.tsv`), all clear on the page.

In the 1726 letter "met wat oogmerk dit geëmporteert" lacks a verb; both numbers are clear.

## The count

`count.py` checks the word lists against transcription and key and prints both figures for each letter.

- **C and D:** a second AI agent, which had not seen these letters, decoded and counted them with its own program before it saw this count: the same 140 of 151 and 55 of 55. Without knowing the readings here it proposed the same corrections of the two switch numbers and of *ende* and *Pruijssen*. It then looked at the doubtful numbers on the image: 15, 102, 22 45 and the caret on 482 are clear; the second figure of 63 is broken, by its shape a 3, and a 6 is not excluded. *Groot* is the weakest of the corrections: the line under 140 has no known meaning.
- **A and B:** another agent did the same. It had made one of the two copies of text A and had copied the book entries, so it checks the decoding and the count, not the transcription. Text A: the same 38 of 40. It would call *separat* debatable (*separaet* is more usual); it is counted as read because the key gives every letter written. Text B: 0.957 as here. Four words it found counted too kindly now count as not read.
- *Declineren* in D is an infinitive where *declineert* is expected; the book gives it so.

## Transcription

- Every text was read from the image by two AI readers, the second without sight of the first.
- **D:** 129 numbers, identical. The third group of line 5 (/999) is faded.
- **C:** 353 numbers, one difference: the struck 404 in line 66L.11, settled by its shape, but after decoding. ^900 lies under a folded corner and was read from the show-through on both sides of the leaf.
- **A:** all 75 numbers agree. The mark over 182 was settled by its shape before the look-up. The small *a* over 21 is the writer's note of the letter meant.
- **B:** 354 groups, eight differences, settled on the image. One was settled after decoding: the struck number in line 1 is 203, not 208.
- No person has checked the numbers against the images.

## Historical context

- **April 1725.** Spain, whose infanta had just been sent home by France, was looking for allies; its treaty with the Emperor was signed at Vienna on 30 April, four days after this letter. The letter implies that Grumbkow, minister of the King of Prussia, had asked the Dutch ambassador at Madrid to help with an alliance of Spain and Prussia. The Hague keeps out of it.
- **December 1726.** Europe was split between the allies of Vienna (the Emperor and Spain) and of Hanover (Britain, France and at first Prussia; the Republic had joined in August 1726). Prussia had moved towards the Emperor by the treaty of Wusterhausen in October. In the clear part Fagel notes the troops marching on Gibraltar, which Spain besieged from February 1727. The marriages are those planned between sons of Philip V and daughters of the Emperor. Maillet wrote to the Prussian court, and Van der Meer was expected to be able to influence it; so Maillet was probably Prussia's agent at Madrid. That is an inference; Prussian records were not searched.
- **December 1729.** By the treaty of Seville (9 November 1729) Spain came to terms with Britain and France. The Republic acceded on 21 November with a separate, secret article for the abolition of the Ostend Company. The registers show that the French ministers asked for the article to be set aside; the States General agreed on 14 December, and Fagel told Van der Meer the next day. What the letter adds is Fagel's own statement that the article was thought too strong "here too".
- **October 1734 (text B).** In the War of the Polish Succession the Spanish minister Patiño had hinted at peace with the Emperor through British and Dutch mediation. The States General welcome it, but leave the first step to Spain.

## Who read it before

Van der Meer must have deciphered the letters; no trace of that is on them. No printed edition and no later reading was found: searched were this repository with its pull requests and issues (25 December 2026), the machine-read pages of 1.01.02, and the web. Text B was in clear in the register from the start.

`goslinga1730`, `keppel1728` and `fagel1724` use other codes of the same office. `vandermeer1710` cites a key "van der Meer 1723" in the DECODE database (record 2804); that is probably inv. 1219. The record was not seen.

## More letters in the same code

Fagel's letters to Van der Meer are the first part of each year in the series "Brieven van ministers" (for 1724 the second). All of them, 1724 to 1738, were looked through on the scans: inv. 3797, 3800, 3804, 3808, 3812, 3816, 3819, 3823, 3826, 3830, 3833, 3836, 3839, 3842, 3845. Only the three letters given here have cipher. Except in inv. 3816 this was done on small images, so a few numbers inside a clear line could be missed. The ambassador's own letters in cipher, which Fagel mentions (1725, 1729, 1732), are not in these folders and were not found.

A script tried the letter table on all machine-read pages of 1.01.02. Only the two pages of text B stand out. Letters badly read by the machine could be missed.

## Transcription doubts

- 63 (switch number, 1726) - read: 63; checked: image (second AI agent), decode; the second figure is broken, by its shape a 3, a 6 is not excluded; 66 gives the words, which count as holes
- 140 with a line under it (1726, *groot*) - read: 140; checked: image, decode; the line has no known meaning; hole
- ^900 (1726) - read: ^900; checked: image (show-through on both sides of the leaf), decode; under a folded corner
- struck 404 (1726, 66L.11) - read: struck; checked: image (shape), decode; the one difference between the two AI readers, settled after decoding
- /999 (1725, line 5) - read: /999; checked: image, decode, transcription (two AI readers the same); faded
- the mark over 182 (1729) - read: as in the transcription; checked: image (shape), decode; settled before the look-up
- the struck number in line 1 of 1734 - read: 203, not 208; checked: image, decode, transcription (clear copy); settled after decoding

## Remaining gaps

- **Twelve words lost through eight slips of the writer** (table above) - blocker: no-key-material; a better image will not help. A clear copy or draft of the letters would prove the corrections; none is in these folders.
- ***Ma*** (1726) - blocker: no-key-material; a clear copy, or the letters that came to the King of Prussia from Spain in the autumn of 1726, would settle the name.
- **Letter values that rest on one letter alone** (listed by `count.py`) - blocker: no-key-material; the period letter table, or another letter in this code, would test them. The table is not in the code book.

## Escalation

- [x] siblings: all of Fagel's letters to Van der Meer, 1724 to 1738, looked through on the scans (15 inventory numbers); only these three have cipher
- [x] clear-pages: no clear copy of the three letters; the resolution of 1734 has one (inv. 4675) and gave the letter table
- [x] known-keys: code books inv. 1211, 1219 and 1227 compared blind; only 1219 fits; the tables of `keppel1728` and `fagel1724` are of the same kind with other numbers
- [x] print: machine-read pages of 1.01.02 and the web searched; no edition found
- [x] key-rebuild: letter table from the text of 1734, extended with 1729, 1726 and 1725; 14 numbers of the last two blocks never met
- [x] retry: a second AI agent decoded and counted all texts with its own program and looked at the doubtful numbers again

## Files

`A_` to `D_transcription.txt`; `key.tsv`; `decode.py` (writes `A_` to `D_decryption.txt`); `A_` to `D_words.tsv` and `count.py`; `A_` to `D_reading.md` and `_translation.md`; `replay.py` (for `docs/_replay.py`). No images are included; the scans are open on the site of the Nationaal Archief.
