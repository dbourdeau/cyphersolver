# Slavic, Georgian and Byzantine sweep (27 Dec 2026)

Lane: early Slavic (Glagolitic and Cyrillic), Georgian, Byzantine Greek inscriptions and graffiti, Nubian and Coptic
cryptograms on walls. Method: find where an editor calls a text a cipher or says it cannot be read, then check whether
anyone read it later. Repository (`known.py`) and DECODE were searched for each row: no hits.

## Finds (candidates.json, 4 rows)

1. **Pseudo-Timothy's number series** (British Library Or. 7029, f. 73r-v, dated 992; copies at Qasr Ibrim and Old Dongola,
   11th-12th c.). 26 numbers, each the letter sum of a holy name, to be written on a house wall. Budge's printed page seen
   (1915, pp. 519-520), not the manuscript. The 2010 edition of the Qasr Ibrim copy (Lajtar and van der Vliet, no. 91 g)
   says most of them defy interpretation. Eight have a name: Adonai, Eloi, Sabaoth, Michael, Gabriel, Raphael, Ourouel, and
   1235 = Meliton (Plumley 1982, given with a question mark).
   - **Proposal made here.** Meliton is one of the four living creatures in Coptic prayers and on Nubian murals (Tsakos 2014).
     The number just before it, 2439, is the exact sum of σουρωθιων, the ox. The number just after it, 724, is one more than
     παραμυρα (723), the lion as spelled at Faras and Abdallah Nirqi. So numbers 10 to 12 may be three of the four creatures.
   - **How strong it is.** Weak to moderate. That exact spelling of the ox was not seen in any text (attested: ⲡⲥⲟⲩⲣⲟⲩⲑⲓⲟⲩⲛ,
     ⲥⲟⲩⲣⲟⲩⲑⲓⲟⲛ, ⲍⲱⲣⲱⲑⲓⲟⲛ). 180 natural spellings of the name reach 2.6% of the numbers from 2100 to 2800, so a match by chance
     is not excluded. 723 is not 724. The fourth creature (ἀκραματα and its variants) does not give 523 or 453.
   - **Tests.** `isopsephy.py`: 196 holy names hit 9 of the 26 numbers; random series of the same size average 2.6. This comes
     from the names already known plus 135 = δόξα, which is a common word and proves nothing. `iso_words.py`: the words of the
     Praise of Michael (P. Heid. Kopt. 686) and two other prayers hit 6 of 17 open numbers, random series 7.7: no signal.
   - **Not seen:** pp. 72-80 of Lajtar and van der Vliet 2017 (the Dongola copy; only the contents list is free), Plumley 1982,
     Müller 2001. Any of them may already explain more numbers.
2. **Kyiv, St Sophia, graffito 11** (1093), third line, 9 signs. Plate seen. The 2010 corpus: cannot be read for now. Greek
   numeral reversal gives υπξοκφ, litorea gives only consonants, number values give nothing. Too short for a control.
3. **St Petersburg, NLR Sof. 87, f. 387** (Lenten Triodion, about 1456), two groups, about 30 signs. Butskikh 2024 no. V.29, not deciphered.
   The scribe is known: Iakov, "Iakovishko", writing for Archbishop Evfimii II (Turilov 2009, Taseva 2018). His damaged note is at the end
   of the same book, so his name and the patron's are cribs. Turilov 2003 was not seen and may discuss the lines.
   **Possible: the last word is the scribe's name, Иакѡвъ.** See "Sof. 87 and the tolerant solver". Nothing else is read.
4. **St Petersburg, NLR Sof. 845, f. 181v** (Sluzhebnik, first half of the 16th c.), one line, about 18 signs. Butskikh no. V.30, not deciphered.

**Withdrawn: GIM Uvarov 285.** Read in print, see the next section.

## Butskikh 2024 checked against our items

N. V. Butskikh, *Drevnerusskaya kriptografiya* (2024): about 400 numbered Old Russian ciphers, a list of solutions (pp. 338-369) and an index of
manuscripts (pp. 371-383). Seen as single page images. "Text" is the page of the ciphertext, "sol." the page of the solution.

**Uvarov 285.** `uvarov_key.py` aligns his reading with our sign copy: 99 of 108 aligned pairs agree with one key; 40 shuffled texts reach 52 on
average, 59 at most. It is a plain substitution, so the solver test of 27 December (`sol.py`, `null_test.py`: best score -2.97, "not a letter-for-letter
substitution in Russian") was a **false negative**. Our sign copy has 112 signs for 113 letters and several slips, and the text is mostly names. The
same test on other items proves nothing.

### Table 1. Items we hold, and what he says

| Item | His no. | Text / sol. | Reading given? | Reading | Credit |
|---|---|---|---|---|---|
| GIM Uvarov 285 (17th c.) | V.24 | 73 / 344 | yes | сиꙗ книга столника кнзь михаила петървича борꙗтинскова а п(о)дписалъ сию книгу стольникъ кнзь осипъ федровичь борꙗтинскои своею рукою | Engovatov |
| GIM Eparch. 169, f. 751v (16th c.) | V.11 | 70 / 343 | yes | ключь границѣ азбоу(ч)неи пасхалии на ф и л и в лѣта ходи(т) и паки возвращаетсꙗ на пръвое и николи[...] | drawing from Speranskij; no one credited for the reading |
| GIM Synodal 708, f. 122(v) (15th c.) | III.10 | 39 / 339 | yes | а писалъ антонии диак иконописаръ страницу сию, а листъ сии написанъ бы(сть) м(ѣся)ца дек[абря] 9 | Kloss |
| Life of Dionisij of Glushitsa (1495) | XV.58, 59 | 243 / 359 | yes, two words with "?" | дїаконъ (?) иринархъ много(?)грѣшны(и) инокъ | partly Stroev |
| GIM Synodal 722 (Pskov Apostol, 1307), `е ззззз` | XIII.16 | 202 / 356 | the letters only | "5 lands"; the sense stays open | none |
| GIM Synodal 722, scribe's name in numbers | XV.1 | 231 / 357 | yes | домидъ | Speranskij |
| GIM Museum 1428, f. 154 (17th c.) | XV.54 | 242 / 359 | in part | [...] скомрошїи (answer to a riddle about a musician) | partly Speranskij |
| Catalogue 3737, GIM Synodal 895, f. 176v (1260) | I.7 | 21 / 338 | yes, with gaps | ка(ме)ни знаменану... б(ог)у же нашемѫ... | none; Gorskij and Nevostruev gave no reading |
| Catalogue 3742, Nizhny Novgorod Univ. 933744 (17th c.) | X.21 | 156 / 354 | yes | хотѧ мало да мудро, from `хомаддарумулотѧ` | none; he says Nesterov's reading is wrong |
| Lead 1248, Tsar Aleksei to Matyushkin | XII.2 | 184 / 355 | yes | братъ какъ тебѧ нѣтъ такъ менѧ хлѣбомъ з закалою и накорьмить нѣкому | none. The first letters of the words spell it, so it checks itself |
| Catalogue 3728, Pogodin 259, f. 154v | II.9 | 30 / 339 | no | | mentioned by Korogodina |
| Catalogue 3729, Solov. 476/495, f. 449v (1519) | II.10 | 30 / 339 | no | | noted by Korogodina |
| Catalogue 3735, RSL F. 228 no. 59 (1472) | V.27 | 74 / 344 | no | | mentioned by Speranskij |
| Catalogue 3736, charter 14976 | V.28 | 74 / 344 | no | | printed by Gryaznov |
| Catalogue 3731, Perm Kormchaia | note on p. 67 | 67 / - | no, "still not deciphered" | | |
| Catalogue 3920, Buslaev Psalter, f. 210v | X.23 | 156 / 354 | no | | |
| Catalogue 3923, NLR O.III.185, f. 20 | XV.57 | 243 / 359 | no | | printed by Toporkov |
| Catalogue 3924, GIM Chertkov 160 | XVI.76 | 293 / 367 | no | | after Asafov, Tikhomirov, Protas'eva |
| Catalogue 3925, Pogodin 940, f. 106v; RSL F. 228 no. 197, f. 177v | XVII.16, 17 | 311 / 367 | no; for the second only сию книгу | | the inventory has a "possible" reading of Pogodin 940: to be looked up |
| Catalogue 3926, RSL F. 79 no. 43 | XVII.29 | 314 / 368 | no | | |
| Catalogue 3928, Pogodin 1596, f. 73 | XV.55 | 243 / 359 | no | | method proposed by Lur'e |
| Lead 3927, NLR Q.XVII.56 | X.24 | 156 / 354 | no | | |
| Lead 3931, Anfim's word puzzle | XIII.17 | 202 / 356 | no | | Prokhorov. The caption wrongly repeats Synodal 722 |

Three of these change an entry we hold. **3742** is read: `хомаддарумулотѧ` has the letters of the reading except one у for о, and the related notes
X.19 and X.20 say the same kind of thing. **3737** has a published reading that differs from the partial one in `targets/synodal895_1260`
("...ни знати на... / ...ца нашея"); the two need comparing on a photograph. **1248** is read, as that lead suspected. Page numbers and the comparison for 3737 are below.

Not in his index of manuscripts, which lists only Russian and Ukrainian collections, one Vatican psalter and a few private ones: GIM Khludov 51, GIM 3491,
the Zograf, Sofia, Belgrade, Berlin, Ljubljana, Vienna and Athos Panteleimon items, and the Ohio State and Hilandar items (2109, 3914, 3915, 3918, 3919, 3932).
NGOUNB P 1021 (3739) is not there either. Kyiv graffito 11: a word search for Kyiv finds nothing. The index leaves some items out (it has no graffiti, and
XII.1 is a Belgrade manuscript), so absence from it is not proof.
NGOUNB P 140 is there as XIX.14 (pp. 336, 370), but that is the note of the 1850s on the binding, not the flyleaf cipher of 3740, which stays open.
For 3730 (RSL F. 299 no. 154) see the note already in the catalogue; its page was not opened.

### Table 2. What he himself calls undeciphered, oldest first

The ciphertext is printed for every numbered item.

| Date | Shelfmark | No. | Text / sol. | Held here as |
|---|---|---|---|---|
| in the Life of a prince who died in 1399; MS 15th and 17th c. | NLR Pogodin 1596, f. 73 | XV.55 | 243 / 359 | 3928 |
| "first half of the 15th c.", about 1456 in Turilov | NLR Sof. 87, f. 387 | V.29 | 74 / 344 | **new, row 3** |
| 1429 in his caption, 1470s-1480s for the RSL | RSL F. 304/I no. 308, f. 210v | X.23 | 156 / 354 | 3920 |
| 15th c. | Perm Kormchaia no. 1 | none, p. 67 | not printed | 3731 |
| 1460s-1480s | NLR Pogodin 259, f. 154v | II.9 | 30 / 339 | 3728 |
| 1472 | RSL F. 228 no. 59, ff. 453, 487 | V.27 | 74 / 344 | 3735 |
| 1519 | NLR Solov. 476/495, f. 449v | II.10 | 30 / 339 | 3729 |
| first half of the 16th c. | NLR Sof. 845, f. 181v | V.30 | 74 / 344 | **new, row 4** |
| 16th c. in the caption, 15th c. in his text | RGADA, GKE 14976 | V.28 | 74 / 344 | 3736 |
| not dated in his caption | Anfim's word puzzle | XIII.17 | 202 / 356 | lead 3931 |
| 17th c. | NLR O.III.185, f. 14 (7 letters in a pattern) | XIII.20 | 203 / 356 | no; f. 20 is 3923 |
| 17th c. | NLR O.III.185, f. 20 | XV.57 | 243 / 359 | 3923 |
| 17th c. | NLR Pogodin 940, f. 106v | XVII.16 | 311 / 367 | 3925 |
| 17th c. | RSL F. 228 no. 197, f. 177v | XVII.17 | 311 / 367 | 3925 |
| 17th c. | RSL F. 79 no. 43, ff. 130-130v | XVII.29 | 314 / 368 | 3926 |
| 17th c. | NLR Q.XVII.56 (index: Q.VII.56) | X.24 | 156 / 354 | lead 3927 |
| note in a book printed in 1600 | GIM Chertkov print 160, ff. 1-6 | XVI.76 | 293 / 367 | 3924 |
| 18th c. | NLR Pogodin 249, f. 138 (initials) | XIII.22 | 204 / 356 | not checked |
| 1779 | NLR Tikhanov 292, ff. 5, 6v | V.31 | 74 / 344 | not checked |
| 1780s | BAN Druzh. 76, f. 319v (initials) | XIII.23 | 204 / 356 | not checked |
| 1826 | RSL F. 7 no. 34, f. 446 (digits) | XIX.17 | 337 / 370 | not checked |
| late 19th to early 20th c. | BAN 1.5.93 (Burtsev 21) | XVII.26 | 313-314 / 368 | target `burtsev1900` |

Limits: all the solution pages (338-370) have now been opened, and the last 17 of them (341-342, 346-353, 361-366, 369) add **no** further item called
undeciphered. Numbers with no solution at all: VIII.1 and VIII.5 (letter tables, nothing to solve), IV.6 (the number is skipped in the book),
XVII.3-7 and 12. Readings he marks "(?)" are not in the table.

### Catalogue corrections owed

| Entry | Item | His no. | Text p. | Solution p. | What to change |
|---|---|---|---|---|---|
| 3742 | Nizhny Novgorod Univ. 933744 (17th c.) | X.21 | 156 | 354 | read in print: "хотѧ мало да мудро". Syllables taken alternately from the two ends. The rule wants `хомададромулотѧ`, he prints `хомаддарумулотѧ`: two letters swapped, one у for о |
| 1248 (lead) | Tsar Aleksei to Matyushkin | XII.2 | 184 | 355 | read in print: first letters of the words, "братъ какъ тебѧ нѣтъ такъ менѧ хлѣбомъ з закалою и накорьмить нѣкому" |
| 3737 | GIM Synodal 895, f. 176v (1260) | I.7 | 21 | 338 | read in print, and the reading is right as far as it goes (next section) |

### Synodal 895 (1260): his reading beside ours

Compared on the drawn copy in Gorskij and Nevostruev, p. 138 (enlarged), and his own redrawing, p. 21. No photograph seen. Ours is the reading in
`targets/synodal895_1260/NOTES.md`: "...ни знати на... / [щ] б(огоро)ца нашеꙗ".

| Sign | Shape in the drawing | Ours | His | Which fits |
|---|---|---|---|---|
| 1 | tall, runs into line 2 | К (first Ч) | К | same |
| 2 | cross with hooked bar | А | А | same |
| above 2-3 | T-like; then a hooked cross | "like sign 22", "like sign 21" | М, Е | **his**: these two shapes are М and Е again at 22 and 21 |
| 3 | P with crossing tail | Н | Н | same |
| 4 | figure 8 | И (first О) | И | same |
| 5, 6, 7 | theta with loop; P with tail; cross | З Н А | З Н А | same |
| 8 | two arches with a middle stroke | Т | М | **his**: a Т would have two loops, this is a plain м |
| 9 | hooked cross | И | Е | **his**: the same shape as sign 21, which both read Е |
| 10, 11 | P with tail; cross | Н А | Н А | same |
| 12 | P with crossing tail | П or Д | Н | **his**: the same shape as 3, 6, 10 and 18 |
| 13 | stem with bowl | П or ъ | Ꙋ | his, by sense only |
| 14 | cup with a tail below, stroke above | Щ | Б, under the abbreviation mark | his: щ made no sense in ours |
| 15 | like Cyrillic б, stroke above | Б | Ꙋ | open; his copes with both strokes as one mark |
| 16 | loop joined to a second loop on a stem | Ц | Ж | **his**: the two joined loops are the Glagolitic zhivete |
| 17 | cross-like, bar hooked on the left | А | Е | open: between the two shapes |
| 18-21 | P with tail; cross; three stems; hooked cross | Н А Ш Е | Н А Ш Е | same |
| 22 | T with split foot | И | М | **his**: the same as the sign above 2-3 |
| 23 | wheel | Ѧ | Ѫ | his, by grammar (нашемѫ) |

- **Verdict: his reading.** Line 1 is "камени знаменанꙋ" with all 15 signs used and every repeated shape given one letter. Ours left 1-3 and 10-13 without sense.
- **Independent support he does not mention:** "Камени знаменану от июдей" is the opening of the Sunday troparion of tone 1 in the wording used before Nikon's reform, still sung by
  the Old Believers ([service order](https://rpsc.ru/ustav/bogosluzhebny-j-ustav-na-voskresny-e-i-prazdnichny-e-dni-iyulya-2017-g/),
  [text](https://www.starovereya.ru/the-prayer/sunday-prayer/310-tropari1); both through search extracts, pages not opened). So line 1 is a hymn opening in a service book, as one would expect.
- **Line 2**, "б(ог)ꙋ же нашемѫ", is likely but less sure: signs 15 and 17 are open and no text was matched to it. A photograph would settle it.

## Sof. 87 and the tolerant solver

`tolerant.py`: annealing with a 5-letter model (680,000 letters: TOROT treebank, Wikisource texts, formulas of other solved notes; the Uvarov text left out). Several signs
may share a letter, and one wrong sign costs a fixed amount.

**What it can do.**

| Test | Letters right |
|---|---|
| Uvarov 285, exact text (113 letters) | 96% |
| the same with 10% wrong signs, two draws | 66%, 72% |
| Uvarov 285, our rough sign copy, look-alikes merged by a table made after the reading was known | 34%: words appear, not readable; the score (-2.54) beats shuffled copies (best -2.69) |
| the same with "сиꙗ книга" given | 82% |
| other texts with 10% wrong signs, 113 letters | 94%, 76%, 71%, 12% |
| 90 letters | 79%, 32%, 17%, 4% |
| 60 letters | 62%, 32%, 18%, 8% |
| 30 letters | 30% at best |

So it would have flagged Uvarov 285 as a real text and read it with one crib, but not blind from the rough copy. Under about 90 signs a failure means nothing.

**Sof. 87, f. 387.** Two groups, 14 and 15 signs, 20 kinds: far too short for free solving (`sof87.py`).
- Shape reading. In the last group, alpha, ѡ and a long s-shaped stroke look like а, ѡ and в; the last is в in the clipped alphabet of the Vatican Psalter (Butskikh p. 78),
  where letters lose their main stems. The end of the group is then "? а ? ѡ в ?", which takes **Иакѡвъ**, the name of the known scribe. It gives к to a hooked h and ъ to a spiral sign.
- Chance. Of 1,347 names in the treebank only 4 or 5 fit either group (Уваровъ, Саловъ, Башмаковъ, ...). A form of Iakov fits 1.4% of shuffled orders. The resemblance was noticed
  before the count was made, and 17 other cribs were tried, so the true odds are weaker than that.
- The other cribs (Евфимии, архиепископъ, Яковишко, многогрѣшныи, рабъ божии, господи помози, аминь, писалъ) either contradict the shapes or fit in so many places that they say nothing.
- **Status: a possible name, not a reading.** The rest gives no sense with these letters. A photograph would test it: the spiral sign comes back earlier in the group.

**The negatives of 27 December, again.** `sol.py` holds one text only, Uvarov 285: no other item in `sweep_2026-12-27_unread_in_print` was run through it, whatever that README's words "other
negatives" suggest. The transcriptions there (Synodal 722, Panteleimon, the Dionisij words, Rylands 379) have 8 to 40 letters, too few for any solver. Two texts elsewhere are long enough:

| Item | Test | Result | Survives? |
|---|---|---|---|
| Munich, Cod. graec. 288 (111 signs) | `greek288.py`, book Greek; then demotic Greek with spelling by ear (scratch script) | best -2.35 to -2.56, shuffled -2.56 to -2.92 (always worse than the text in the same test), true Greek with 10% slips -2.11 to -2.61. The best keys disagree with each other and give no sense. Controls over 50% right: 11 of 12 | **yes, now with weight**: not a plain letter-for-letter cipher in ordinary Greek with up to 10% slips, or our transcription is worse than that. The order of the signs is still not random |
| Novgorod birch bark 1131 (87 letters) | letter statistics, not the solver | 90% of neighbours alternate vowel and consonant, one letter is 36% of the text | **yes**: the evidence never came from the solver |

**Catalogue 3920 (Buslaev Psalter, X.23), `syllables.py`.** Butskikh prints it beside X.20 and X.21, whose syllables are taken from the two ends in turn. That rule and eleven other routes give nothing
on `гла-стра-шин-гло-па-рї-зо-ро-хи-фи-ва-ве-де-лѧ-та-ю`. The best free order scores -2.02; real Slavonic texts of 16 shuffled syllables reach -1.23 to -1.68, and 20 random sets of syllables -1.45 to -1.88.
It is worse than chance syllables, so it is not Slavonic text with its syllables moved.

## Doubtful (not rows)

- **Novgorod birch bark 1131** (1320-1340): after a clear address, 87 letters in three lines (27, 30, 30). 46 are vowels, 31 of
  them а; index of coincidence 0.18; 90% of neighbours alternate vowel and consonant. No letter cipher gives that. Gippius
  (Voprosy jazykoznanija 2021/5) calls it glossolalia or word-play. Also Novgorod 85 and 371 and Smolensk 11: too short.
- **Asinou, Cyprus, Panagia Phorbiotissa** (14th c., narthex arch, Rhoby 2009 no. 233, fig. 87 seen): 14 letters. Unknown
  cryptogram in 2009; Moutafov and Rhoby, Medioevo Greco 12 (2012) 181-187, propose a reading (article not seen).
- **Silistra, three limestone blocks** (Proto-Bulgarian, photographs seen): ΟΧΣΙΤΖΙΤΜΑΓΙΛΣ, ΑΝΖΙΖΕΡΑΥΤΖΙΑΞΟΕ, ΖΕΝΤΥΑΞΟΕ (39 letters).
  Georgiev 2007 and Rashev 2008 suggest cryptograms; Beshevliev reads Proto-Bulgarian words. `simple_systems.py` (numeral
  reversal, reversed alphabet, half swap, all shifts, both directions): best -4.60 per letter for the three together, real Greek
  about -2.2, and 33% of shuffles do as well. No simple system.
- **Kyiv St Sophia corpus**, about 100 graffiti with "content not established": plates of about 20 checked (6097, 5541, 5657,
  5269, 3218, 3321, 3024, 3652, 3818, 3836, 3947, 3995-3997, 4221, 185, 2559, 2520, 2765, 2990). Damaged, word-like, or singing
  syllables. 5541, 6097 line 1 and 185 run through `simple_systems.py`: no better than 33-45% of shuffles.
- **Murfatlar, Pliska rosette, Ravna** (10th c.) and the **Alekanovo pot**: unread script, no evidence of cipher.
- **Tretyakov icon of St Nicholas** (14th/15th c.): letter-like signs that Zaliznyak and Gippius could not read. No transcription
  found.
- **Nubia (DBMNT database)**: single number-names that nobody has identified: 141, 735, 172 (nos. 3362, 3521, 3920), and one
  unidentified cryptogram on BM EA82382 (no. 1273). `nubian_names.py`: 2,100 name forms of the database give several names for
  each value (172 = ⲙⲁⲕⲁⲣⲓ or ⲡⲁⲡⲓⲁ, 735 = ⲟⲩⲥⲉⲛⲓ), about as many as any other number. Not decidable, and too short for a row.
- **MMA 1152 ostracon item 6** (four letters) and unresolved letter groups on Byzantine crosses: too short.

- **Stojanović's own list of unresolved notes** (Stari srpski zapisi i natpisi, index of vol. III: "secret alphabet, unresolved",
  22 numbers). Pages of vols. I, II and IV seen on archive.org. All are short, and only no. 115 (14th c., Athos) is early; the
  unread-in-print sweep has it already. State of each:
  - Resolved in his vol. IV: 572, 765, 1765, 1957.
  - 539 = 6266 (Apostol printed at Târgoviște, 1547): last word `ȣлесȣхȣчȣм`, "incomprehensible" in 1923. The plain litorea swap
    gives ȣ селȣ Жȣгȣр, "in the village of Jugur". Mareș published that place-name in 1991, so it is read.
  - 4445 (c. 1600, Pljevlja): the binder's name as a number riddle. 3+2, 1x2, 200, 300, 10x5x2, 1, 300, 5x2 gives ЄВСТРАТІ, Evstratij.
    Worked out here; no later reading was looked for beyond vol. IV.
  - 1665 (1671): the same kind of riddle, 3 / 2 / 30 / 3 / 10 / 5. Perhaps Gligorije, but the second and the missing letters do not fit.
  - 1738 (1677): `к к е е ѳ к к д а`. Adding pairs gives М І Ѳ М Д А, close to Миѳодїа (Metodije), one pair wrong.
  - 915 (1602): words after "deacon Mihail" that he could not resolve and doubted were copied right. 616 (1560): two short words.
  - 4307 (undated): six letters `а г р к в д`, probably initials. 2231, 2276, 2311, 2438, 2834 and 4368 are of about 1690-1750.
    2803, 3234, 3627 and 4688 were not found or show no cipher in the pages seen.

## Excluded (already read, or not cipher)

- Zograf 64 f. 156 and 67 f. 173 (1653), called undeciphered by Turilov: read in 2009 on the blog kcmamu.livejournal.com.
- GIM Eparch. 190 and Serapion's 15th-c. cipher (Zaliznyak and Gippius), GIM Museum 1428, Sofia BAN 7, GIM Uvarov 46-8°, Hilandar
  18, Čajniče Gospel f. 89, the Serbian reliquary, Göreme St Sergios, the Pliska cryptogram, Dionysius of Suzdal's reliquary, the
  Ludogoshchinsky cross, the Theban Coptic cryptograms listed by Górecki and Lajtar 2012.
- Glagolitic graffiti of Novgorod nos. 1-55 (Slovo 62, 65, 72): the unclear ones are fragments, no cipher.
- Polotsk, Saviour church: searches name no unread cipher. Khevsureti "cryptograms": symbols.
- Romanian: the cryptogram in a copy of Îndreptarea legii (note of 1732) is read by Urs 2015.
- Georgian: 16 cipher systems are known (Athanelishvili 1982, not online); no unread Georgian cryptogram found.
- Croatian Glagolitic, stećci, Rhoby vol. 3 (stone): nothing unread.

## Hosts

- archive.org, item 2024_20251114 (a reader's upload of Butskikh 2024): about 85 single pages opened in its reader, the file not downloaded.
  pravenc.ru, drevnyaya.ru, typejournal.ru, ruvera.ru: open.
- raw.githubusercontent.com, `torottreebank/treebank-releases`: 14 text files for the language model (no robots file seen on that host).
- For a short time two scripts asked archive.org for pages at once, against the one-request rule. No refusal came.
- Used: gramoty.ru, epigrafika.ru, dbmnt.uw.edu.pl, archive.org, taubenschlagfoundation.pl, drevnyaya.ru, inslav.ru, titus, austriaca.at
  (vol. 1 and 3), slaviachristiana.ru, kcmamu.livejournal.com, scripta-bulgarica.eu, bazhum.muzhp.pl, murfatlar.blogspot.com, csla,
  library.oapen.org, hrcak.srce.hr, dipot.ulb.ac.be, coptic-magic.phil.uni-wuerzburg.de (no robots file), uni-koeln.de,
  cimec.ro, dacoromania.inst-puscariu.ro and corespondenteculturale.blogspot.com, journals.uco.es (PDF cut off by the server; text rebuilt from the part received).
- Refused by robots.txt: dspace.nplg.gov.ge, dlib.rsl.ru, trv-science.ru. **Slip:** one trv-science.ru article was fetched in the
  same command as its robots.txt, before the refusal was read. The file was deleted and nothing from it is used.
- 403, bot check or no answer: cyberleninka.ru, rusneb.ru, www.nplg.gov.ge wikidict, medcyprus.ucy.ac.cy, europeana.eu, cejsh.icm.edu.pl,
  shs.hal.science, in-scription.edel.univ-poitiers.fr, degruyterbrill.com, scholar.cu.edu.eg. Login needed: Rhoby vol. 2 (icons, objects).

## Left

- Empowering the Dead (2017) pp. 72-80 and a photograph of Or. 7029 f. 73. Medioevo Greco 12 (2012) for Asinou.
- Rhoby vol. 2. Slavic manuscript catalogues (RGB, RNB, BAN) for notes in cipher. Uzunova 1993 and Raikov 1980 on Bulgarian
  cipher notes. Athanelishvili 1982 on Georgian ciphers.
