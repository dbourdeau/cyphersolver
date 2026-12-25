# BnF Arabe 2703, *Hall al-rumuz wa-fakk al-aqlam wa'l-tilasmat*: a handbook of secret alphabets, whole book

Status: no write-up (the study of the book is done; notes only, no page on the site, 23 Dec 2026)

**No Arabist has checked any of this.** All readings of Arabic and all sign cuts are by a model from the Gallica images.

- Paris, Bibliotheque nationale de France, Arabe 2703 (Vansleb; Suppl./old marks 175, 1005, A.F. 1224). 61 leaves, 160 x 110 mm, Egyptian copy, 16th c. (Vajda). No date and no copyist in the book.
  Gallica `btv1b10884388r` (used, every page at full size); second digitisation `btv1b110018991`.
- Title, f. 1r: "The Solving of the Ciphers and the Breaking of the Scripts and Talismans". It counts 129 scripts (f. 1r and f. 61v): 18 musnads, 28 lists of letters, 83 others. De Slane's "vingt-neuf alphabets" is a slip or a reading of only the last words.

## In short
- It is a book of keys: 89 alphabets in signs, 3 tree scripts, 2 number scripts, 28 lists of signs that can stand for one letter, one table of letter names, and 98 signs for whole words of alchemy.
- There is no enciphered text in it and no worked example. One line, on f. 5v, is not read.
- Four lines on ff. 5r-5v look like cipher but are key verses. Three are known verses from the Mamluk chancery books: Qummi, Fahlawi, and one that those books leave without a name. This book calls it *al-qalam al-Tini*.
- The table of f. 36v, "the barbawi script, language of Enoch", hides a letter-swap cipher in the names it gives the letters.
- Garrett 52B says of the same keys that they are the scripts "with which we solved" books on alchemy, perfumes and spirits, and it names some of the books.
- F. 23v ascribes the letter lists (not the whole book in so many words) to Abu'l-Qasim al-'Iraqi al-Simawi, the 13th-century alchemist. A second copy at Princeton says the same more clearly.

## Files
- `inventory.md`: every page. `text.md`: all running text with a working translation.
- `keys.json`: 89 alphabets, letter -> box on the Gallica image, 2,546 signs. `letter_lists.json`: 810 boxes for the 28 lists. `sheets/`: the cut signs side by side, one column a letter.
- `trees.tsv`: branch counts (blind reader) for two tree scripts. `enoch_names.tsv`, `letter_names.tsv`, `word_code.tsv`: the three kinds of name and word tables.
- `check_lines.py`, `check_lines.txt`: test of the verses. `blind/`: the second readers' answers and the answer keys.
- `images/`: pages as evidence. BnF images: Bibliotheque nationale de France, Gallica. `garrett52B_*.jpg`: Princeton University Library, Garrett 52B.

## The four lines of ff. 5r-5v
Each is written on a baseline, with small letters above and below, after "these are the descriptions of the scripts". Each verse is a list of letter pairs, and the two letters of a pair change places.

| Name in the book | Verse | Where the verse is known |
|---|---|---|
| Qummi | كم أو حط صلا له در سع / في بز خش غض ثج تذ نق | Ibn al-Durayhim, Miftah; al-Qalqashandi 9:231 |
| Fahlawi | قد ضج زحر وشكا بثه / مذ سخطت غصن على لافظ | Miftah; Ibn 'Adlan; Penn LJS 51 f. 38v |
| Tini (الطيني) | طرقت شموس فظل ذا جزع / خبلا (أبدا) حديثك نصه غض | Miftah (Mrayati 1, pp. 167, 327; 2, pp. 355, 395), with no name for the pen |
| Nabati | not read | matches none of eight known key verses |

- Test (`check_lines.py`): each line against each verse and 1,000 shuffles of it. First reader z = 9.6, 10.2, 10.9 on the right verse; second reader, who saw only the images, 3.4, 8.8, 7.7. All other pairs stay under 2.3.
  The second reading of the Qummi line is weak: its score does not pass the best shuffle.
- The name "Tini" for the third pen was not found elsewhere (two web searches, the Arabic texts on Wikisource, this repository). That is a limited search, not a claim of novelty. The word itself is undotted or doubtful in form.
- The same four names head sign alphabets on ff. 8v-9v. Those signs have nothing to do with the swaps. On f. 9v the heading "Tini" is repeated by a slip over the Nabati signs; Garrett 52B f. 23v has the right heading.

## F. 36v, the "language of Enoch"
Each letter has a short name: ta is called *wah*, waw *thah* or *tah*, dal *kah*, kaf *dal*, and so on. The first letter of the name is another letter, and it works both ways:
ج-ن, د-ك, ط-ص, ف-ر, ق-ذ, ش-ظ, ه-ث, ل-خ, ا-ي, و-ت (10 of 14 pairs). ب-م, ز-ع, ح-ض, س-غ are not clear.
It is a swap cipher and none of the three verses above. Garrett 52B f. 4v has the same table ("names of the letters of the temples, the language of Enoch"), with a few other spellings (`enoch_names.tsv`).

## Tree scripts
- **Al-Sabti, f. 47v.** The eight words are abjad, hawwaz, hutti, kalaman, sa'fas, qarashat, thakhadh, dazagh. Branches on the right = number of the word (1-8); branches on the left = place of the letter in it (1-4). The top of the trunk is not counted.
  A second reader who did not know the rule or the letters counted all 28 trees: 26 agree. In the other two (kha, ghayn) a letter is written across the top. This is the rule of the tree in Penn LJS 51 f. 63v.
- **Plato, "used by al-Farabi", f. 15v.** The page states the same rule with the eight words numbered, but the trees are badly copied: about 10 of 28 agree with it.
- **Dioscorides, f. 15r.** A number tree: the tips give the digit 1-9, and extra strokes at the lower right (none, 1, 2, 3) the rank: units, tens, hundreds, thousand. So the number of tips is digit + rank. I count 9 of 9 units right; the blind reader's counts give 7 of 9 units and 17 of all 28, mostly off by one where the ink runs together. Garrett 52B f. 38r has the same tree in a clear grid headed units, tens, hundreds, thousands.
- "Tree of the natural script, drawn from the cross" (f. 14r) is a set of plain angular signs, not a branch count.
- The tree of f. 47v can read any passage under the LJS 51 rule. It adds no new rule.

## The keys
| Pages | Alphabets |
|---|---|
| ff. 6r-8r | Kufic (two tables), Frankish, Greek, Coptic, Syriac, each with letter names. The Greek, Coptic and Syriac names are real ones (alfa, vida, ghamma ...; alaf, beth, gomal ...) |
| ff. 8v-9v | Qummi, Fahlawi, Tini, Nabati |
| ff. 10r-14r | musnads 1-7 "of the seven planets" (Kronos, Zeus, Ares, Apollo, Aphrodite ..., see below), ancient musnads 1-7, script of the cross |
| ff. 24r-43r | "by which something of ... was broken": medicine 1, al-talab ("the seeking", probably treasure seeking) 10, alchemy 9 (two of them "by Jabir"), talismans 3, perfumes 2, the Names 3, ancient musnads 5, scripts of Andromachus, Galen, Plato, Noah |
| ff. 46v-60r | Persian 3, barbawi 2, Sindi, qalfatini 5, "of Jerusalem" 2, "known only by the dots", ghubar, the talisman 2, and ten others |

- 72 of the 89 are in alphabetical order and 17 in abjad order; `keys.json` says which.
- **Repeats.** The same alphabet copied twice: f. 28v = f. 41r, f. 31r = f. 41v, f. 31v = f. 42r, f. 29r nearly = f. 42v (al-talab, all of them); ancient musnad 3 (f. 12v = f. 34v) and musnad 4 (f. 11r = f. 35r).
  By shape 12, 15 and 9 letters agree in the first three; two different keys usually agree in 1, and 99% of the 3,570 pairs (85 keys, without ff. 8v-9v) in 4 or fewer. The rest was seen by eye.
  Ancient musnads 1 and 2 come twice under the same names (ff. 12r, 12v and ff. 33v, 34r) with different signs.
- Doubts: f. 58v has five signs for the six letters ra to dhal, so kha is left empty; f. 47r has seven shapes for the six letters ha to zay; signs missing on the page: ra and shin f. 10r, sin f. 12r. On crowded pages (ff. 50v-59v) a crop may hold a dot or stroke of its neighbour.

### The 28 letter lists, ff. 16r-23r
For each letter, all the signs that can stand for it. In Garrett 52B ff. 24r-26r every letter has exactly 28. The cut here gives 24-36, because some signs join or split.
**Were they compiled from the keys in the book? Not shown.** The nearest key sign has the right letter in 4.8% of cases, against 3.6% by chance (up to 5.8% in 2,000 shuffles). The test is weak: it also misses most letters of alphabets known to be repeated.

### Word signs, ff. 43v-46r
98 words with a sign each, in four groups: verbs (dissolve, pound, cook, distil, bury, burn ...), drugs and metals, colours and qualities, planets and metals. Venus is missing. No text using them is in the book.

## Second, blind copy
Two separate agents got images only, no letters and no explanation.
- Ten keys (ff. 25v, 28v, 31v, 37r, 40r, 43r, 49v, 52v, 55v, 58v), cut signs shuffled, to be matched to the page: 278 of 289 right (seven keys 29 of 29; f. 31v 27; f. 49v 24 of 29; f. 58v 24 of 28). The misses were wrong cuts of mine on crowded pages. They are corrected, and all 61 row pages were then looked at again with the boxes drawn in.
- This tests which sign stands under which letter. It does not test the reading of the headings.
- The four lines and the trees: see above.

## Author and date
- F. 23v: "set down by the sage Abu'l-Qasim b. Ahmad, known as al-'Iraqi and [as] Khusrawshah al-Simawi" (written *khrwrshah*). It closes "the separate letters which help to solve what the sages made into riddles", so it covers the letter lists. Nothing in the book names an author for the whole.
- **Princeton, Garrett 52B** (18th c., 46 leaves, breaks off) is a second copy of the same material in another order, with a better text. F. 26r, at the same place: "Abu'l-Qasim Ahmad b. Muhammad, known as al-'Iraqi and as Khusrawshah al-Simawi". See the next section.
- This is the alchemist of the *'Uyun al-haqa'iq*, written under Baybars (between 1260 and 1277: Holmyard, Casanova). The same two names stand there, with the same trouble over "Khusrawshah".
- Hajji Khalifa (no. 4593) gives him a *Hall al-rumuz wa-fath aqfal al-kunuz* on ancient scripts. Holmyard (1926, p. 413 n. 31) could trace no copy. **2703 and Garrett 52B may be or draw on that book; this is a possibility, not an identification.** The titles differ, and only the lists are ascribed to him.

## What the Princeton copy adds
Seen on the images, not transcribed in full. Credit: Princeton University Library.
- **The seven musnads belong to the seven planets by their Greek gods**, in the old order from Saturn to the Moon (ff. 31r-34r): Kronos (لقرونيوش), Zeus (لزاوشيوش), Ares (لاريشوش), Apollo (لابلنيوش), Aphrodite (لافروديطانون); then لفرنيوش and للكمانيوش, where Hermes and Selene are expected and the spelling is spoiled.
  2703 has the same names in worse shape and turns Apollo into "Apollonius the sage".
- **The headings speak in the first person** (ff. 26r-30v): "scripts with which *we solved* something of the science of al-talab / alchemy / perfumes / the Names / the spirits". 2703 mostly has "was broken". F. 40v closes: "finished are the scripts with which we solved all the books". So the row keys are presented as the results of someone's work on enciphered books.
- **Some headings name books** (ff. 27r, 30r-30v): Jabir b. Hayyan; the Epistles of the Brethren of Purity (رسايل اخوان الصفا); al-Khwarizmi's secrets; the Banu Musa's Devices; al-Mas'udi's *Bada'i' al-asrar*; the *Jawahir al-ahjar* of Hermes; two more not read safely. 2703 does not have these names.
- Two keys compared by eye are the same in both: 2703 f. 37r = Garrett f. 28v (perfumes), and 2703 f. 37v = Garrett f. 29r, which puts it under the Names. Six more are in "Leads followed up" below.
- It has 24 more alphabets (ff. 1v-21r) and about 20 "scripts of simiya" without letter values (ff. 41r-45v). It has the signs of the four secretarial pens but not the four verses.

## Literature
- Read: Vajda's typed notices (Gallica `btv1b84701114`) of 2703, 2675, 2676, 2727; de Slane; Holmyard, Isis 8 (1926); Brockelmann S I 909 (lists neither copy); Hajji Khalifa III 4593; Raggetti 2021;
  Casanova, "Alphabets magiques arabes", JA 11e ser. 18 (1921) 37-55, in full: on al-'Iraqi and the "Davidic" alphabet; it uses Arabe 2650, 2651, 2673, 2674, 2676 and never mentions 2703. Mrayati et al. in part (ar.wikisource).
- Not opened: Ullmann, Sezgin, Steinschneider, Canteins, Coulon, El-Daly's book, Qatar Digital Library record of BL Add. 23390 (403), Fihrist work_6693 (bot check), Vajda's notice of 2726.
- Repository, pull requests and `origin/main` searched 23 Dec 2026: 2703 was only a line in `research/sweep_2026-11-30_bnf_oriental/key_leads.json`, which says its signs have no letter values. They do; that line needs correcting.

### Other Paris volumes
- 2676 and 2675: another compilation (tables and rows, and a real chapter on breaking ciphers, 2676 views 240-245). 2727 views 6-11: about 45 alphabets sharing some names. 2657, 2673, 2674: no such chapter found. 2340, 2726, 6805: tree scripts only, known here from the sweep notes, not reread.

## Keys tried on unread scripts
All 85 keys cut at that point (without ff. 8v-9v) were compared by shape, with shuffled controls, and the best few by eye.
| Unread text | Result |
|---|---|
| BnF Arabe 6139, tablet (37 signs) | no fit, best z 2.1; the tablet's fan on a line and double cross are in no key |
| BnF Arabe 2765, view 112 (33 signs) | no fit, best z 1.8 |
| BnF Arabe 2357, incense cipher (104 signs with values) | no key agrees, best z 2.4 of 85 |
| Al-'Iraqi's own secret alphabet (Casanova's table, p. 55) and Hammer's David alphabet, looked for among the keys | not in the book, best z 2.0 and 2.1 |

## Leads followed up, 23 Dec 2026 (second session)
**The key "of the Epistles of the Brethren of Purity" is in two Princeton manuscripts, and one of them names the source.**
- Garrett 52B f. 30r and Garrett 598Y f. 171v (the catalogue's "171b"; notebook of Abu'l-Tayyib al-Ghazzi, 1010 H / 1601-2) have the same alphabet, letter for letter by eye, apart from slips in a few signs (`images/princeton_ikhwan_key_two_copies.jpg`; Princeton University Library).
  Princeton's catalogue already lists both; that they are the same key was not found stated anywhere.
- Right under it 598Y has: "copied from the treatise of Dhu'l-Nun al-Misri al-Ikhmimi called *Bur' al-asqam* [the title is badly written] on the uncovering of the sciences of the scripts, and in it also ...". So the key seems to come from the book known as
  *Hall al-rumuz wa-bur' al-asqam fi kashf usul al-lughat wa'l-aqlam*, ascribed to Dhu'l-Nun (d. 245 H), said to hold about 200 scripts; the Damascus academy got a copy on film in 1991 (secondary Arabic web sources; the book was not seen). **It is the best candidate for the source behind 2703 and Garrett 52B**, next to al-'Iraqi's lost book. Not shown.
- No passage in this script was found in the Epistles: the Beirut print (four volumes, machine-read text), the *Jami'at al-jami'a* (ed. Tamir, same) and the English edition of the epistle on magic were searched for words about signs, scripts and ciphers. Poor machine text, so a weak test.
  The Paris copies of the Epistles (Arabe 2303-2306, 2309, 6000, 6647-6648) were not opened: the BnF server was over its quota. Casanova's notice of 2309 (JA 1898) mentions no signs.
- No copy with signs was found of the Banu Musa's *Devices*, al-Mas'udi's *Bada'i'* or Hermes' book of stones (three web searches).

**Garrett's row keys cut and compared with 2703** (31 keys of ff. 26r-30v, by script; about one sign in ten is cut wrongly, so they are not published here). Same key in both, by shape and then by eye:
| 2703 | Garrett 52B |
|---|---|
| f. 26r (alchemy) | ff. 27r-27v (alchemy) |
| f. 27v (alchemy) | f. 27v (alchemy) |
| f. 29r (al-talab) | ff. 26v-27r (alchemy) |
| f. 29v ("by Jabir") | f. 27r ("for Jabir b. Hayyan") |
| f. 37v (perfumes) | f. 29r (the Names) |
| f. 38r (the Names) | f. 29r (the Names) |
F. 37r = Garrett f. 28v was seen before. F. 52v of 2703, which has no name, shares about ten signs with the Brethren key; a relative at most.

**Keys tried on unread sign texts**, now 116 alphabets, against random sets of 28 signs:
| Text | Result |
|---|---|
| BnF Arabe 6139, tablet | best 0.688, chance reaches 0.704: no fit |
| BnF Arabe 2765, view 112 | best 0.644, chance reaches 0.647: no fit |
| Berlin or. oct. 3629 f. 1a (`targets/dani1217`) | best 0.702, chance reaches 0.706: no fit |
| Control: the 598Y key against all 116 | the Garrett Brethren key comes first (0.662), but the next is 0.653, so the test is weak |
| Cambridge T-S K24.24 | not a cipher: Coptic numerals, read by Alan Elbaum (`targets/tsk2424`) |
| Cambridge T-S K24.37 | not a cipher: Hebrew turned top to bottom (`targets/tsk2437`) |
| Aix, Roux 35c f. 26v | not tried: already judged ordinary letters (`targets/roux1478`), and Nakala is closed until 4 January 2027 |

**The Nabati line again.** Both readings were searched in 777,686 classical verses (`ar-classical-poetry`), allowing for wrong dots. Best 18.1 and 16.0; shuffled lines reach 17.9 and 18.6. Eight planted verses with about 30% damage were all found. So the verse is not in that corpus, or our reading is worse than 30% wrong.

Still worth trying: the Dhu'l-Nun book, if a copy can be read online; the Paris copies of the Epistles; the three swap verses and the Enoch swap on any short Arabic text in plain letters that makes no sense; the f. 43v word signs on alchemical books with rows of signs.

## Remaining gaps
- f. 5v, the Nabati line (about 45 letters) - blocker: no-key-material; two independent readings agree on most big letters, but it matches no known verse and none of 777,686 classical verses, and Garrett 52B has the Nabati signs without the line
- Garrett 52B, ff. 1v-21r and 41r-45v - blocker: not-attempted; outside this task (another manuscript); only ff. 26r-30v were cut and matched
- f. 36v, four of the 14 pairs - blocker: illegible; the dots of the names are missing or contradict each other in both copies

## Escalation
- [x] siblings: every page of Princeton Garrett 52B looked at, ff. 24r-38r at reading size; Paris 2657, 2673, 2674, 2675, 2676, 2727 by page or notice
- [x] clear-pages: all running text read (`text.md`); it gives no rule for the Nabati line
- [x] known-keys: eight published key verses, abjad and alphabet order tried on the line
- [x] print: Miftah, Ibn 'Adlan, Qalqashandi, two web searches for the names of the pens
- [n/a] key-rebuild: 23 of the 28 letters occur in the line (the three read lines have 20-25), so it is probably a verse of the same kind; a verse nobody has printed cannot be rebuilt from one bad copy
- [ ] retry: a third copy of the work, if one is found (Fihrist work_6693 has a similar title, not opened)
