# Griffier Fagel to François van der Meer, Dutch ambassador in Spain, 15 December 1729: the article against the Ostend Company is dropped

Status: read. The key gives **38 of 40 cipher words (0.950)**. **Seven of the 38 need letter values that were settled in this letter itself, by its sense; without them it is 31 of 40 (0.775).** The rule written down before decoding was to keep
those apart, so both figures are given everywhere. Four of the seven words are borne out by two registers of the time that use the same phrase (below).

**The letter (text A).** Nationaal Archief, The Hague, 1.10.29 (Fagel archive), inv. 3816, scans 11 right and 12 left. It begins and ends in clear; the middle, six lines, is in numbers: 75 groups. In clear, Fagel
says that the courier from Spain is back with the instruments of the Dutch accession to the treaty of Seville. In cipher Fagel adds:

> *het separat articul concernerende de abolitie van de geoctroyeerde Compagnie in de Oostenrijxe Nederlanden [welck] is in Vranckrijck en oock alhier wat te sterck, ende het welcke offensie soude kunnen geven aen den Keijser, als niet over een komende met de preliminaire articulen, waerom best geoordeelt is dat articul te supprimeren.*

The separate article on the abolition of the Ostend Company was thought somewhat too strong in France and at The Hague, could offend the Emperor because it did not agree with the preliminary articles, and so was to be suppressed.

**Text B** is the source of the letter table: a resolution of the States General to the same ambassador, 21 October 1734 (Nationaal Archief 1.01.02 inv. 4299, scans 158-159), half in numbers. Its clear copy stands in the register of secret resolutions
(inv. 4675, scans 201-202), so its content was never lost. The key gives 223 of its 233 cipher words (0.957).

## The key

**Words: a period code book.** Numbers with a mark, and plain numbers from 180, are words in inv. 1219 of the same archive, "Voor den Ambassadeur van der Meer, gaande na Spagne" (1723): one alphabetical list, with the numbers starting again for each mark. The marks are given in the head of
`key.tsv`. This is reading with a surviving key, not a solution of the code.

- The numbers were transcribed twice, settled and hashed before the look-up. The pass marks were written first.
- An agent that had seen only the page image copied the entry of each of the 33 word numbers and its neighbours up to 20 places away. All 33 have an entry.
- A second agent got 13 lists without knowing which was which: this one, ten moved by 1 to 20 places, and two made with other code books of the same office (inv. 1211, 1713; inv. 1227, 1730). It picked this one, 9.5 of 10, as the only list that reads as Dutch. The best neighbour (+1) got 5, the two other books 0.
  Inv. 1211 has none of the numbers; inv. 1227 has ten of them.

**Letters: a table that is not in the book.** Numbers 1 to 150 without a mark spell words. Twenty-five are switch numbers (11-15, 31-35, 61-66, 92-95, 121-125), written small above the first letter of a run; in rising order they add 0, 1, 2 ... 24. The other 125 are letters in five
blocks of 25, each with the whole 25-letter alphabet once (i = j; u and v are two letters). It is the same kind of table as in the folders `keppel1728` (pull request 3953) and `fagel1724` (3950), with other numbers.

- It was rebuilt from text B and its clear copy alone and hashed before it met text A. 121 of the 130 letter signs used for it agree with one table; alphabets of 23, 24 and 26 letters give 107 to 115. Twelve switch numbers occur in text B; their shifts fit the rising row, and the other thirteen are the shifts left over. The two switches of text A (125 and 95) are among those thirteen, so their shifts rest on the row and on the words they give.
- *Test on text A.* With the words still unknown it gave `prelimin.a` in line 5, where the writer had put a small *a* above the number for *a*. By Dutch three-letter counts the covered runs score -3.58; the best of 24 wrong shifts -4.58, the best of 10,000 shuffled tables -3.62. That is a pass, but a narrow one: only ten
  three-letter groups are fully covered.
- *Five values* (39, 41, 68, 108, 140) come from words of text B left out of the first pass.
- *Sixteen values* (`basis` 1729 in `key.tsv`) come from text A itself. They fill *separat, concernerende, abolitie, in, als, niet, is*. None gives a letter twice in its block.

**The same phrase in two registers.** The resolution of 14 December 1729, the day before the letter (1.01.02 inv. 4665, scan 159), speaks of "een Separaet Articul vande Accessie vanden Staet ... **concernerende de abolitie vande Compagnie van Ostende**", which the French ministers wanted set aside
"ende als niet gepasseert gehouden". The secret committee's draft to Van der Meer of 26 January 1730 (inv. 4271, scan 161) has "het **separaat** en secreet **articul, concernerende de abolitie van de** Compagnie van Ostende" and "de redenen, **waerom best geoordeelt is dat articul te** seponeren". Both were found after
the decode and read on the image. They bear out *separat*, *concernerende*, *abolitie* and the *is* before *dat articul*. The words *in, als, niet* rest on the sense and on the table's one-alphabet-per-block rule.

## The words not read

| word | number | gives | needs |
|---|---|---|---|
| A 9 [*welck*] | 607, stroke through the 0 | *versorgen* | 607 with the stroke through the 7 is *welck* (book, scan 39) |
| A 31 *preliminaire* | 71 under shift 19 | *g* | *i* |

Both numbers are clear on the image and both readers have them. They look like slips of the writer. The word *preliminaire* is not in doubt; *welck* is an inference. In text B ten words differ from the clear copy (list in `B_words.tsv`), all of them clear on the page.

## The count

`count.py` checks the word lists against transcription and key and prints both figures for text A.

A second AI agent decoded both texts with its own program from `key.tsv` and counted them before it saw this count. It had made one of the two copies of text A and had copied the book entries, so it checks the decoding and the count, not the transcription.

- Text A: the same 38 of 40, the same two words not read, and 31 of 40 without the values of 1729. It would call *separat* debatable (*separaet* is more usual); that word is counted as read because the key gives every letter written. Without it the count is 37 of 40.
- Text B: 221 of 231 by its own choice, 0.957 as here; it joins some words that are two here. It pointed out four words that had been counted too kindly (*blijven* for *blijft*, *aengaed*, *agtervolgen*, *van hier* for *van haer*). They now count as not read.
- Every value of 1729 stands in one word only, so none is tested by a second word.

## Transcription

- **Text A:** two AI readers from the image, the second without sight of the first. All 75 numbers agree. They differed in the mark over 182 (settled by its shape, before the look-up, as the small wave) and in the sign over 21, which is a small *a*, the writer's note of the letter meant.
- **Text B:** two AI readers, 354 groups each, eight differences, settled on the image. One was settled after decoding: the struck number in line 1 is 203, not 208. Its last figure has two round lobes like the struck 3 of 13; the 8 of this hand is a slanted loop. The first figure of four numbers (998, 999) can also be read as 4; the clear copy has *van* there.
- No person has checked the numbers against the images.

## Historical context

- By the treaty of Seville (9 November 1729) Spain came to terms with Britain and France. The Dutch Republic acceded on 21 November. Its great interest was the end of the Ostend Company, the Emperor's chartered company for trade with the Indies. The preliminary articles of 1727 had only suspended it, for seven years.
- The accession had a separate, secret article for the abolition of the Company. The registers show what became of it: the plenipotentiaries wrote from Paris on 10 December that the Cardinal (Fleury) had doubts, and the French ministers asked that the article be set aside and held as not passed. On 14 December the States General agreed, trusting that their
  allies would bring about its effect "sooner or later". Fagel told Van der Meer the next day, in cipher. The formal order to tell the King of Spain followed on 26 January 1730.
- What the letter adds to the registers is Fagel's own statement that the article was thought too strong "here too", not only in France.
- Text B: in October 1734, in the War of the Polish Succession, Spain's minister Patiño had hinted at peace with the Emperor through British and Dutch mediation. The States General welcome it, but leave the first step to Spain.

## Who read it before

Van der Meer must have deciphered the letter; no trace of that is on it. No printed edition and no later reading was found: searched were this repository with its pull requests and issues (25 December 2026), the machine-read pages of 1.01.02, and the web. Text B was in clear in the register from the start.

`goslinga1730`, `keppel1728` and `fagel1724` use other codes of the same office. `vandermeer1710` cites a key "van der Meer 1723" in the DECODE database (record 2804); that is probably inv. 1219. The record was not seen.

## More letters in the same code

- All 13 scans of inv. 3816 were looked at: no other cipher, no clear copy, no answer. On 30 November 1729 Fagel writes there of cipher letters received from Van der Meer; those were not found.
- The folders of letters to Van der Meer of 1730 and 1731 (inv. 3819, 3823) were looked at as small images: no cipher seen.
- A script tried the letter table on all machine-read pages of 1.01.02. Only the two pages of text B stand out. Letters badly read by the machine could be missed.

## Remaining gaps

- ***welck*** and ***preliminaire***: slips of the writer. A better image will not help. A clear copy or draft of this letter would settle them; none is in inv. 3816.
- **The sixteen letter values settled in text A**: the period letter table, or a second long letter in this code, would test them. The table is not in the code book. Neither was found.

## Files

`A_`, `B_transcription.txt`; `key.tsv`; `decode.py` (writes `A_`, `B_decryption.txt`); `A_`, `B_words.tsv` and `count.py`; `A_`, `B_reading.md` and `_translation.md`; `replay.py` (for `docs/_replay.py`). No images are included; the scans are open on the site of the Nationaal Archief.
