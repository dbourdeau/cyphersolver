# moermann1698: two reports from Vienna with a small number cipher, 12 April 1698 and 10 January 1699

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

**Limits**
- Only the sentences with cipher are copied. The clear text, in a hard cursive, was read by an agent; doubtful words remain.
- The senses marked probable rest on context alone and were not tested. 53 and 54 could be exchanged; 54 has a king.
- B stands for two signs, a plain one (the writer, by the slip) and one with a long tail (Bavaria, probable). A few places could be taken either way.
- 2, 3 and 4 (y, x, w) are not seen in a spelled word: their values rest on the order of the key alone. 1, 9 and 10 are seen once each.
- No person has checked the copies.

**Earlier work.** Nothing found in this repository, its issues or its pull requests. DECODE was not consulted; its record 940 has been named as one to look at for a Bavarian key between Vienna and Brussels. *Documentos inéditos* (Adalbert de Baviera and Maura, 2004) and other printed editions were not consulted and may print these reports.
