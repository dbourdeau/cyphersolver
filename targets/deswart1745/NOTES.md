# The register of Mr Calkoen: nine Dutch letters from and to St Petersburg and Dresden, 1745 to 1748, in one numbered code

Status: decoded, not read. **All nine were already deciphered at the time**, and a clear copy of each survives in The Hague. The code book has not been found, so the key here is rebuilt from the clear copies.

**Result.** Marcellus de Swart, Dutch resident (from 1747 envoy) in St Petersburg, and Cornelis Calkoen, Dutch minister in Dresden, had the same code. The office in The Hague called it "'t Register der Cijffers van den Heer Calkoen".

| letter | in cipher | words given by the other letters | what it says |
|---|---|---|---|
| States General to Calkoen, 28 September 1745 | 1046 groups | 433 of 605 (0.716) | Maria Theresa is to be urged to accept the peace that Prussia offers. Calkoen is to win over the court of Saxony, in secret |
| De Swart, 23 October 1745 | 417 | 212 of 263 (0.806) | Bestuzhev offers thirty thousand men by galley as far as Lübeck, or forty thousand for three and a half million, but none for Austria |
| States General to Calkoen, 24 January 1746 | 126 | 65 of 89 (0.730) | Saxony may be offered more money if it sends twelve thousand men instead of ten |
| States General to Calkoen, 15 April 1746 | 839 | 442 of 569 (0.777) | Terms for hiring twelve thousand Saxons: 150,000 pounds sterling in the first year |
| De Swart, 8 April 1747 | 322 | 166 of 202 (0.822) | Count Santi is spared Siberia for now. British money will keep thirty thousand Russians ready in Livonia |
| De Swart, 26 August 1747 | 990 | 403 of 549 (0.734) | Opened letters of Prince August of Holstein; the chamberlain Schild must go; Betskoy and Sanches are dismissed |
| De Swart, 28 November 1747 | 44 | 38 of 44 (0.864) | The convention for the Russian auxiliary corps will be signed the day after tomorrow |
| **De Swart, 9 December 1747** | 853 | 346 of 483 (0.716) | **He asks for a new cipher, because Goldbach is deciphering in St Petersburg** |
| De Swart, 30 April 1748 | 239 | 114 of 138 (0.826) | A pretended negotiation for thirty thousand more Russians, to weigh on the peace conference at Aix-la-Chapelle |
| **all nine** | **4876** | **2219 of 2942 (0.754)** | |

If the values of a letter's own clear copy are counted too, it is 2884 of 2942 words (0.980). That is no test of anything, because the values were taken from those words.

## The letter about Goldbach

De Swart to the griffier, 9 December 1747, as the clear copy has it (1.10.29 inv. 3960, scans 22 right and 23 left):

> te meerder, dewijl ik wel een nieuw Cijffer nodig hebbe, alzo men hier een extra habil man in het ontcijfferen heeft, die zelfs door het Hof van Weenen geemployeert werd in het ontcijfferen van zulke brieven
> waer mede men aldaer niet te regt kan komen, daer ik dagelijks exempelen van zie. Dezelve is Goldbach genaemt, een Pruijs van geboorte, en staet nu door den Keizer tot Baron gemaekt te werden voor de goede
> diensten door zijne wetenschap albereits aen dat Hof beweezen.

"All the more because I do need a new cipher, since they have here an exceptionally able man in deciphering, who is himself employed by the court of Vienna to decipher such letters as they cannot manage there, of which I see examples daily. He is called Goldbach, a Prussian by birth, and is now about to be made a Baron by the Emperor for the good services he has already rendered that court by his learning."

- **This is the mathematician [Christian Goldbach](https://en.wikipedia.org/wiki/Christian_Goldbach)**, of Goldbach's conjecture. He was born in Königsberg in Prussia and was appointed decipherer at the College of Foreign Affairs on 18 March 1742.
  The name, the birthplace and the work all fit. The identification is ours; the letter gives no first name.
- **What was known of his work.** V. V. Kirillov (Vestnik MGLU, Gumanitarnye nauki 4 (793), 2018), from the Russian foreign archive and earlier Russian studies: Goldbach deciphered 61 letters of the Prussian and French ministers between July and December 1743, and in
  1744 the letters of the marquis de La Chétardie, which led to that envoy's expulsion.
- **What may be new.** De Swart says that Goldbach also worked for Vienna, and that a barony was coming. We did not find either in the literature we saw. It is De Swart's report, and we have no second source.
- **Had De Swart's own code been broken?** He does not say so. D. A. Larin (2012) mentions Russian copies of letters of 1742 from the Dutch resident, so his post was opened. We found no evidence that this code was read.
- **What followed.** De Swart's letter of 26 December 1747, 17 days later, is in another code (`../deswart1748`; that letter is in the follow-up to pull request 3778). That the complaint caused the change is a guess: 17 days are short for a letter to The Hague and an answer, and the letter of 30 April 1748 has the old code again.

## How the code works

A number stands for a word, a phrase, a name or a letter. The words stand in alphabetical order through five series:

| series | written here | holds |
|---|---|---|
| no mark, 201 to 999 | 743 | A to G |
| last figure struck through | 247/ | G to O |
| line above | 743- | P to V |
| hook above | 512v | V to Z, then courts, countries and titles |
| caret above | 146^ | figures, months, sums, places, titles |

- **1 to 200 without a mark are letters**, in two tables, A and B. Three small crosses open table A, and a struck O or a struck 6 opens table B. The letter of 23 October 1745 has no sign: it begins in A and goes over to B in line 14 of scan 11 left.
- Endings are spelled after the word. Small clear letters after a number are an ending (`+te`).
- Numerals: an even number is the figure, the next one the ordinal (142^ *een*, 143^ *eerste*).

Worked line, 9 December 1747, line 11 of scan 21 right, with the values of the other letters:

    106  629  610/  798  252  504-        605   883-  805-  543-       8 138 121 28 37  769
    en   dat  mij   een  af   [schrift]   daar  van   toe   gesonden   w-e-r-d-e        door

    ... en dat mij een afschrift daarvan toegezonden werde door [expresse]

504- *schrift* occurs in no other letter, so *afschrift* counts as not read.

## The count

`count.py` counts a word as read when every group has a value and the values joined give the word. **A value counts only if another letter gives it.** A phrase with one number (*haar hoog mogende*) is one word.
Words that the other letters do not give stand in brackets in the readings, from the clear copy, and are holes. The word division comes from the clear copies.

- By groups it is 4166 of 4876 (0.854). The best of 500 keys with the values shuffled gives 3 to 26 words in a letter.
- A second agent recounted the eight letters whose clear copies stand beside them with its own program and its own rules: 2184 of 2875 words (0.760), or 0.724 if the spelling has to agree exactly.

## Three tests

1. **Letters held out.** A key made from De Swart's five other letters was frozen before 9 December 1747 was decoded, and then used on the letters to Calkoen as well. For the letter of April 1746 a pass mark was written first: at least 70 in 100 of the word signs with a value right, and five times the best of 200 shuffled keys. For the other two no mark was set.

   | letter | signs right, of all | of those with a value | best of 200 shuffled keys |
   |---|---|---|---|
   | 9 December 1747 | 78.0 % | 99.6 % | 9.7 % |
   | 15 April 1746 | 74.5 % | 98.9 % | 8.5 % |
   | 28 September 1745 | 73.1 % | 98.5 % | 9.3 % |

   April 1746 passes, and the other two would. The letters to Calkoen show that Dresden and St Petersburg had the same book. The freezes are local records without an outside time stamp.
2. **The order of the alphabet.** Of 448 word values that rest on one letter only, 414 stand in their alphabetical place between their neighbours. Dealt out at random inside the series, 117 would (`count.py --order` lists the 34 others).
3. **A prediction.** 24 January 1746 had no clear copy beside it. We inferred its 24 open words from the sense and the order of the numbers, and hashed that reading. Then we looked for the resolution in the register of secret resolutions (1.01.02 inv. 4699) and found it.
   21 of the 24 words agree, two differ in a vowel (*werd*, *wierd*), and one was wrong: we had *corps*, the register has *getal* (number).

## The key

`key.tsv`: 1179 numbers with a value, taken from the clear copies, with the letters in which each was found. 17 signs in these letters have none.

- `v988 Romen` is not from a letter but from the note of the office on 23 October 1745, which quotes the register. It is never counted.
- That note is about `988^` in "three and a half million 988^". The clerk did not find it in the register and thought that the secretary meant roubles.
- `682v` is *Trier*. In September 1745 it stands where the court of Prussia (689v) is meant: the register of resolutions has "om zig met het Hof van Pruijssen te verstaan". The clear text in Calkoen's volume has "Trier". So the slip was made in The Hague, and that clear text was made from the numbers.

## Clerks' slips

`slips.tsv` lists 24 places where the number does not give the word of the clear copy. Most are a mark left out or a wrong table. They are not corrected in the count and not used in the key.

## Search for the code book

- **1.10.29 (Fagel papers), inv. 1207 to 1267, the scanned code books of the period.** Inv. 1222, "Calkoen, 1726", was the first candidate: it is another code, with another layout and four letter tables. The rest were compared with the letters by eye on sample pages. None fits.
- **1.02.13 (legation in Russia), inv. 84, "Cijfer, 1744"**, from the papers of Daniel de Dieu, is the best candidate by date and place. It is not scanned. Whether it is this code is unknown. Inv. 66 (ciphers, 1750 to 1751, De Swart) is not scanned either.

## Source

Nationaal Archief, The Hague; open scans on the archive's site. No images are included here.

| letter | cipher | clear copy of the time |
|---|---|---|
| 28 September 1745 | 1.01.02 inv. 8756, scans 195 right, 196 left, 198 right, 199 left | same, 196 right to 198 left; also inv. 4697, scans 543 right to 545 right |
| 23 October 1745 | 1.10.29 inv. 3893, scans 10 right, 11 left | same, 9 right, 10 left |
| 24 January 1746 | 1.01.02 inv. 8756, scan 225 | 1.01.02 inv. 4699, scan 116 |
| 15 April 1746 | 1.01.02 inv. 8756, scans 259 and 260 | same, 256 to 258 |
| 8 April 1747 | 1.10.29 inv. 3960, scans 3 right, 4 left | same, 4 right, 5 left |
| 26 August 1747 | inv. 3960, scans 7 right, 8 left, 10 right, 11 left | same, 8 right to 10 left |
| 28 November 1747 | inv. 3960, scan 13 right | same, 14 right |
| 9 December 1747 | inv. 3960, scans 21 right, 22 left, 24 right | same, 22 right to 23 right |
| 30 April 1748 | 1.10.29 inv. 4010, scans 6 right, 7 left | same, 7 right, 8 left |

Inv. 8756 is the report (*verbaal*) of Calkoen's mission to Poland and Saxony. De Swart was secretary in Russia from 1729, resident from 1733 and envoy from 1747 to 1760
([inventory of the legation in Russia](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.13), section II).

**Not included.** A letter of De Swart of 2 December 1747 (inv. 3960, scan 17 right) has 47 numbers with slanting ticks. It is in a third code, which we have not identified.

## The time

- The Dutch Republic, Britain and Austria stood against France in the [War of the Austrian Succession](https://en.wikipedia.org/wiki/War_of_the_Austrian_Succession). In September 1745 Prussia was again at war with Austria and Saxony. The Treaty of Breslau (1742) had given it Silesia, and in December 1745 the Treaty of Dresden confirmed that.
- The Republic and Britain wanted Austria to be free of Prussia, so that its troops could fight France. They also looked for troops to hire, in Saxony and in Russia.
- The Grand Chancellor is [Alexey Bestuzhev-Ryumin](https://en.wikipedia.org/wiki/Alexey_Bestuzhev-Ryumin), who favoured Britain and Austria. The Vice-Chancellor is Mikhail Vorontsov, with whom, De Swart says, the French party carried on intrigues.
- The convention of November 1747 sent the Russian corps to the Rhine. The peace of Aix-la-Chapelle was made in 1748.

## Who read it before

- **The clerks of the time.** The office of the griffier (secretary) of the States General deciphered De Swart's six letters. The letters to Calkoen stand in clear in his own volume or in the secret registers. All are transcribed in the `*_clear_copy.txt` files.
- No printed edition of these letters, and no quotation of the passage on Goldbach, was found. The search was short: web searches, Kirillov 2018, Larin 2012, and chapters 7 and 8 of K. de Leeuw, Cryptology and Statecraft in the Dutch Republic (2000). The Basel edition of the Euler and Goldbach letters was not consulted.

## What was checked

- Every line of cipher was transcribed twice from the images by AI readers, the second without sight of the first. They differed at 36 signs, which were settled by shape before anything was decoded.
- A second agent, who had not built the key, read 25 lines (365 groups) again from the images. It differed at two groups, both in one line of September 1745: one is blotted, the other is cut by the binding. Three of the lines, of October 1745, were not fully blind.
- The same agent found values that had been bent towards the clear copies. About 50 values were corrected after its list, and the count fell or rose with them. The recount above was run again on the corrected files.
- `python targets/deswart1745/decode.py --check`, `count.py --check` and `python docs/_replay.py deswart1745 --check` pass.
- No person has checked the transcription or the readings.

## Remaining gaps

- 723 words in which at least one number has no value from another letter, or another value - blocker: needs-physical-access; the code book is needed. 1.02.13 inv. 84 (Cijfer, 1744) is the first volume to look at; it is not scanned
- About twelve groups at the ends of lines on scan 196 left (28 September 1745) - blocker: illegible; they run into the binding, and the volume opened flat would show them
- 24 clerk's slips, among the words above - blocker: too-short; each occurs once, and only the clear copy shows what was meant
- The code of 2 December 1747 - blocker: too-short; 47 numbers, not part of this folder

## Escalation

- [x] siblings: all nine letters tried with one key; `../deswart1748` and `../deswart1782` are other codes
- [x] clear-pages: a clear copy of each of the nine found and transcribed
- [x] known-keys: the scanned code books in 1.10.29 inv. 1207 to 1267 compared; none fits
- [x] print: short searches; no edition found
- [x] key-rebuild: `key.tsv`
- [x] retry: every line transcribed a second time; doubtful signs looked at again on the image

## Transcription doubts

- 630/ (8756-0225L line 7) - read: 630/; checked: image, decode, transcription (second figure doubtful; *mogen*)
- 45- and 1^ (8756-0225L, ends of lines 6 and 7) - read: as far as visible; checked: image, decode, transcription (cut by the binding; *zal*, *duizend*)
- 1 (8756-0225L, end of line 4) - read: 1; checked: image, decode, transcription (cut by the binding; *d* in *wierd*)
- 555/ (8756-0196L line 12) - read: 555/; checked: image, decode, transcription (blotted; the second agent read 558/)
- 308/ (3893-0010R line 4) - read: 308/; checked: image, decode, transcription (plain; 305/ *houden* was meant)
- 792 (3893-0011L line 10) - read: 792; checked: image, decode, transcription (a line above shows through from the back of the sheet)
- 740/ (3960-0024R line 9) - read: 740/; checked: image, decode, transcription (plain; 720/ *niet* was meant)
- 462^, 395-, 932/, 891, 729- - read: as given; checked: image, decode, transcription (plain, but no certain word in the clear copy)
- Seven struck-out groups (8756-0198R line 4) and the struck-out foot of 8756-0260R - left out of the transcription

## Related

- `../deswart1748`: the code that De Swart used from December 1747 (pull request 3778 and its follow-up).
- `../deswart1782`: Johan Isaac de Swart, St Petersburg, 1782 and 1787; another book.
