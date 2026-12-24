# moermann1698: three papers from Vienna with a small number cipher, 12 April 1698, 10 January and 16-17 February 1699

**Source.** Bayerisches Hauptstaatsarchiv, Gesandtschaft Wien 115, images 61-65 and 168-174 (59-60, 170 left and 173 are leaves photographed twice). Reports in German of the Bavarian resident in Vienna, with replies in the margin from Brussels ("brüssel den 25", "brissel den 23"). The slip of 1699 names the writer: Mörman. The same volume holds the letters of `madrid1698`; that cipher is another one.

**System.** The reports are in clear; only names, a few verbs and some telling words are hidden.
- Spelled words: 1-24 are the 24-letter alphabet written backwards (a = 24, z = 1; i = j, u = v). Numbers above 24 inside such a word are nulls (66, 77, 98, 99, 300, 406, 3000 ...).
- Single numbers and capital letters: a list of persons, places and words (`codes.tsv`).

**How it was read.** The alphabet was guessed from one marginal word of 1698, *offendieren*, and the other five spelled words then gave German or Latin words or names. The 1699 report was found afterwards and used as the test. Its slip, a decipherment of the time of part of one page, was seen on a small contact sheet when the pages were found, with the key already fixed, and read only after the test. It confirms *difficultiert* and *courier khomen*, and it fixes nine signs of the list.

**Test** (`verification/`, rule and copies hashed before the run, locally only). Two agents copied the numbers of the 1699 report from 900-pixel images without the key, the subject or each other's copy. The key, unchanged, was run once on each copy, and scored with a letter-pair model of German (*Simplicissimus*, Project Gutenberg 55171).

| copy | key | best of 47 shifted or reversed alphabets | best of 200 shuffled alphabets |
|---|---|---|---|
| A | -3.415 | -4.149 | -3.622 |
| B | -2.912 | -4.180 | -3.988 |

It passes in both. Copy A is much the weaker one: its copyist wrote 45 for 16 and 0 for 8, and few of its words can be read as they stand. The first protocol also asked for 80% of words recognised: by our count copy B just reaches it (12 of 15 runs), copy A does not.

**After the test** the spelled words were copied again from full-size images by an agent that knew the key: 22 runs, all words or names. In that copy 18 replaces the 100, 101 and 108 of the blind copies in *angelangt, garantie, gehn, negster, Hamburg*: the scribe's 8 is a stroke and an open loop. This choice was made knowing the sense.

**Counts** (`verification/COUNTS.txt`), in the sentences copied: 283 enciphered words or signs; 32 spelled, 128 fixed by the slip, 65 probable from context, 58 open.

**February 1699** (images 199-204, added later). Postscripts by Mörmann of 16 and 17 February 1699, on the death of the Electoral Prince; "Ad litteras de dato 16 Febr. 1699" heads the replies in the margin. They are not second photographs of leaves already read: other date, other text. Opposite nearly every line with cipher a pale hand of the time has written the decipherment, partly covered by the later replies in dark ink. So the content was already known in clear.
- *Copies.* Two, made before `key.tsv` and `codes.tsv` were opened, by agents that saw the glosses. The first copyist knew from the brief that the alphabet runs backwards; the second did not. In the figures they differ only in how sure they are of a few (181, 68, 205). In the glosses they differ in seven words; six are settled by the line beside them, the seventh (*heyrath* or *ehevermält*) is not, and is left doubtful.
- *Test* (`verification/feb1699/`, protocol hashed before the key was opened, locally only). The unchanged alphabet gives *uerbleibe* and *zeihl*, as the glosses have it: 14 letters of 14; best of 10,000 shuffled keys 8 of 14. The text is short: two words. Of the signs that already had a sense and are glossed here, 15 of 15 agree, B2 being the Elector and not Bavaria; this was judged knowing both sides.
- *New.* 16 signs fixed by a gloss: six that were probable (France, prince, Elector, England, Holland, die), four that were open (139 intrigue, 52 the Netherlands, 51 the Empire, 26 daughter) and six not met before as signs (72 Hanover, 145 love dearly, 175 ill, 11 count, 10 duke, 77 Savoy). Four more are probable: 181, 205 marriage, 68 Elector Palatine, 70 Bavaria.
- *Effect on the two reports.* Put back in every place by the script, and read through, the new senses contradict no sentence; 139 in "wegen diser 130 139" (January 1699) fits less plainly than elsewhere. Counts now, both reports: 283 enciphered words; 32 spelled, 191 fixed by a decipherment of the time, 13 probable, 47 open. The February letter: 93; 2, 83, 6 and 2. The table of `verification/COUNTS.txt` is the state before this addition; `verification/feb1699/COUNTS.txt` the present one.

**Limits**
- Only the sentences with cipher are copied. The clear text, in a hard cursive, was read by an agent; doubtful words remain.
- The senses marked probable are not certain; see the third column of `codes.tsv`.
- B stands for two signs, a plain one (the writer, by the slip) and one with a long tail (the Elector, by the glosses of February 1699). A few places could be taken either way.
- 2, 3 and 4 (y, x, w) are not seen in a spelled word: their values rest on the order of the key alone. 1, 9 and 10 are seen once each.
- No person has checked the copies.

**Earlier work.** Nothing found in this repository, its issues or its pull requests. DECODE was not consulted; its record 940 has been named as one to look at for a Bavarian key between Vienna and Brussels. *Documentos inéditos* (Adalbert de Baviera and Maura, 2004) and other printed editions were not consulted and may print these reports.
