# Subh-i Azal's numbers: the closing formula in Browne's Babi manuscripts (1884-90) and in the Paris copies (1903-14)

Status: read. 17 of 17 digits of the formula and 14 of 14 of the signature in the Paris copies. Model reading; no reader of Arabic or Persian has checked it. Worked 24 Dec 2026.

## The numbers

- E. G. Browne, "Catalogue and Description of 27 Babi Manuscripts", JRAS 1892, p. 489: ٣١٢٥٣١١٣٧٦ and ٥٣٣١٦٨٥ at the end of the Naghamat al-ruh (BBF. 4, now Cambridge UL, Browne F. 43, f. 101b), repeated on f. 203a of the same volume and at the end of BBF. 5 (F. 39). The covering letter of F. 43 is dated 4 February 1890 (p. 483).
- P. 493 prints them again for F. 39, above the year 1302 (AH; 1884-85). That volume was written out by Subh-i Azal himself (p. 492).
- Browne, p. 489: Subh-i Azal told him that they show that the writings are his, but "was not willing to divulge" what they mean. Browne guessed at the abjad notation.
- The same two numbers close many of the volumes that Rizwan Ali, Subh-i Azal's son, copied at Larnaca for the Bibliotheque nationale. 22 volumes with them were seen, 1904-14 where dated (list below; four of them added on 31 Dec 2026).

## The cipher

Each digit is one Arabic letter: its abjad value with the zeros left out (`key.tsv`). 1 can be four letters, every other digit three. The digits are read from right to left, the right-hand number first. No dots or marks show the rank.

- 6 7 3 1 | 1 3 5 2 1 3 = و ع ل ي | ا ل ن ب ي ل, wa-Ali al-Nabil
- 5 8 6 | 1 3 3 5 = ن ف س | ا ل ل ه, nafs Allah

The digits alone do not fix the words: 408 million letter strings fit them (`check.py`).

## How it was read, and the proof

1. The project's sweep of BnF Arabic manuscripts found the digits in the Paris volumes. The signature gives the copyist's known name. The words of the formula were first proposed from the digits alone. 17 digits are too few for a letter model to decide it.
2. **Arabe 6531, view 281 (2 March 1911 on the page) has the words written out in ordinary letters at the place where other volumes have the numbers:** وعلى النبيل نفس الله, with the two alifs of the articles set below the line. All 17 letters give the 17 digits. Arabe 6532 v. 567 and Arabe 6594 v. 323 (AH 1329, 1911) mix digits and letters: the two l's of Allah stand as letters.
3. Browne's printed digits are the same 17 as those of Arabe 6252 v. 410 (1906), looked at side by side.
4. Control (`check.py`, `check.log`): among 7,073,817 stretches of 17 letters in works of Ibn Arabi, the best agreement with the digits is 13 of 17, the mean 2.7.

## What it means

- *Nabil* ("noble") adds up to 92, as *Muhammad* does. Browne, same article, p. 480: "The name Nabil always stands for Muhammad, with which it is numerically equivalent"; on p. 472 he explains "Nabil before Ali" as Muhammad Ali. "Ali before Nabil" is the usual veiled way to write Ali Muhammad, the Bab's name (footnotes of a Persian page on bahaibahai.com, which also cites "Ali before Nabil is the essence of God" from the Bab's Lawh-i Haykal al-Din, p. 5; the source itself not seen).
- *Nafs Allah*, "soul" or "self of God": Stephen Lambden (hurqalya.ucmerced.edu/node/2971, draft of 2019, seen 24 Dec 2026) writes that the Bab "claimed to be the nafs, the persona or Logos-Self of God" (Persian Bayan II.11). A signed comment by a Bayani on iranian.com (node 61145) says that the Bab applied nafs Allah to himself and quotes the Bayani call to prayer "ashhadu an 'aliyan qabla nabil mazhar nafs allah"; it adds that the phrase has the value of Nur, "light" (256), one of Subh-i Azal's epithets. Not a primary source.
- So the formula probably names the Bab: "and Ali Nabil [Ali Muhammad], the soul of God". The word "before" is missing here, and Nabil has the article.
- The first word can also be the preposition: "and upon the Nabil, the soul of God". The spelling is the same, and the grammar is at least as natural. Which one is meant is for a reader of Arabic. A collection of letters is said to use "soul of God" of Subh-i Azal himself (bahairesearch.org, seen only in summary).
- Either way the numbers do not spell Subh-i Azal's own name, although he told Browne that they mark his writings.

## The signature in the Paris copies

Same key, same direction: ١٣٧٥١٦٨٢ and ٣٧١٨٢٩ = رضوان علي / صبح ازل, "Rizwan Ali, Subh-i Azal". Seen on Arabe 6252 v. 410 after "and I am the lowly, poor servant". 14 of 14 digits. The BnF and Vajda name the copyist; Arabe 6154 v. 1002 writes "son of" before the second group; 6435 v. 554 has "C. Persan" above the digits (he was known in Paris as Constantin Persan).
Arabe 6531 v. 281 has the name as two sums instead: 105[7] under the library stamp, and 138 = Subh-i Azal. Arabe 6645 v. 296 (30 November 1913) has the same two sums, 1057 and 138, both clear, after "and I am the lowly servant": 1057 = Rizwan (200+800+6+1+50), 138 = Subh-i Azal (100+38).
Arabe 6143 v. 808 (1903) writes a place the same way after "in": 1 6 2 3 5 1 2 2 1 6 = اسكله قبريس, "the Scala, Cyprus". Likely; no copy in clear.

Volumes seen (S signature, F formula; Gallica views; dates from the BnF notices): 1903 6143 v.808 S; 1904 6154 v.1002 F S; 1905 6170 v.189 S, 6171 v.878 F S, 6247 v.1043 F S; 1906 6245 v.538-539 F S, 6248 v.1681 S, 6252 v.410 F S, 6258 v.208 F S; 1907-08 6288 v.742 F S, 6308 v.417 F S, 6396 v.537 F S, 6398 v.482 F S; 1909-10 6431 v.676 F S, 6435 v.554 S, 6436 v.233 F S, 6483 v.903 F S, 6485 v.210-211 F S; 1911-14 6531 v.281 (formula in clear), 6532 v.567 F S, 6593 v.378 F, 6594 v.323 F, 6595 v.327 F S, 6610 v.395 S, 6629 v.357-358 F S, 6645 v.296 F (name as sums), 6646 v.386 F S, 6652 v.431-432 F S.

Added 31 Dec 2026, when the sweep of BnF Arabe reached them; digits read on the full-size Gallica images, dates from the pages themselves:
- Arabe 6593 v. 378 (f. 371): formula, 17 of 17 digits; no date on that page. The BnF describes 6593-6594 together (Kitab al-alwah).
- Arabe 6594 v. 323 (f. 302): formula, with the two l's of Allah as letters; below it AH 1329, 1 Safar as read (about 1 February 1911).
- Arabe 6645 v. 296 (f. 291): formula, 17 of 17; Larnaca, 30 November 1913; the name as sums, 1057 and 138.
- Arabe 6646 v. 386 (f. 382): formula, 17 of 17, and signature, 14 of 14; Larnaca, 16 December 1913.

## Not this cipher: the number in Browne F. 16 (catalogue 2895, stays open)

Browne p. 651: a colophon of 1 June 1885 in another manuscript ends with 51092 where the scribe's name should stand. It has a zero, so it is not written in this key. It could be two sums, 92 Muhammad and 510 Taqi, "Muhammad Taqi": about 2 % of five-digit numbers give some name or pair from a list of 82 names, 0.06 % give Muhammad and a name. The names were listed after the reading was seen and no scribe of that name is identified, so this is a suggestion only (`f16_names.py`, `f16_names.log`).

## Already published?

Not found in what was checked: Browne 1892; Nicholson's 1932 catalogue and the Fihrist records (the vetting of 15 Nov 2026); four extended web searches in English and Persian (24 Dec 2026); Vajda's notices for four of the Paris volumes. Not read: D. MacEoin, The Sources for Early Babi Doctrine and History (1992); surveys of the Bayani manuscripts in Cyprus and Princeton; Vajda's notices for the other volumes.

## Limits

- Arabe 6531 v. 281 gives 2 March 1911 as a Tuesday; it was a Thursday (Wednesday in the Julian calendar).
- The Cambridge manuscripts were not seen, only Browne's printed digits.
- All readings of the Paris pages are by one model. Views 410 of 6252 and 281 of 6531 were looked at in two sessions, the other volumes in one; the four added on 31 Dec 2026 were read in a later session than the rest.

## Transcription doubts

- the third digit of the signature on Arabe 6252 v. 410 - read: 6; checked: image, decode; written like the Persian 6 there, and the Arabic 6 in the formula on the same opening
- the alifs in Arabe 6531 v. 281 - read: two alifs below the line, for al-Nabil and Allah; checked: image, decode
