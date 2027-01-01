# mazfouquet1652: Mazarin to the abbé Basile Fouquet, BnF Français 23202, f. 23 (leads 2745, 2915)

Status: read in part, open avenues (two counts for the 52 words of the runs left bare, see the last section: 49, 94.2%, by a criterion fixed beforehand; 50, 96.2%, with a human reader's later look at one accent)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

One letter of two pages in clear French with cipher runs. An old hand deciphered nearly all of f. 23r and about a third
of f. 23v between the lines. The runs left bare are read here, and the last of them gives the place and date:
**d'Espernay ce 5 janvier**, so 5 January 1652.

## Prior work
- The interlinear decipherment on the leaf, and a partial copy of the key at ff. 1-2 (later hand).
- Chéruel, *Lettres du cardinal Mazarin* IV (1883), no. CCXL, p. 591-592, prints an extract from the glosses, up to
  "bon ordre a l'instant", "sans indication de lieu ni de date". From the two days' halt he placed it at Rethel,
  31 December 1651. The bare runs correct this.
- Chéruel, vol. V (table of analysed letters, 5 January 1652, about p. 740), lists a letter "A l'abbé Fouquet", dated Epernay, from Aff. étr., France, t. 887, f. 4. His summary matches this letter: someone at court for important business, a halt at Epernay to wait for the cannon, men wanted for the guards. He did not connect it with no. CCXL.
  So the date and the place were already in print, and a text of the letter is held at the Affaires étrangères. That text was not seen here
  (found in the review of pull request 3141, 22 Dec 2026); it should be compared with the bare runs.
- **S. Tomokiyo, "Cardinal Mazarin and Ciphers"** (Cryptiana, 20 March 2021, modified 12 March 2025,
  http://cryptiana.web.fc2.com/code/mazarin.htm) had already rebuilt this cipher from the interlinear glosses of fr. 23202
  ("Mazarin-Fouquet Cipher (1651-1652)") and published the table. It names f. 23, "(n.d.)", as being in the same cipher
  and says its endorsement may be in another. It gives no reading of f. 23. The leads recorded no Tomokiyo hit because
  only the list unsolved.htm had been searched. The page was found on 22 Dec 2026, after our table and reading were made.
- DECODE R7893 (fr. 23203 f. 3; "The volume has many letters in the same cipher") and R7894-R7897 (ff. 67, 279, 306, 350),
  all created by Tomokiyo, status Decrypted, each linked to a key. R7894-R7897 are in other ciphers. Record pages read 22 Dec
  2026; the attached documents need a login and were not opened. None is f. 23.
- HCPortal, 22 Dec 2026: 1875 cryptograms and 319 keys searched for Mazarin, Fouquet, 23202: nothing.

## System
Letters, one- to three-figure numbers and accents. The same number has different values by accent, and each accented
series runs in alphabetical order: grave 20-55 ce co da de ... vi vo; acute 61-98 dans, en, entre, estre, fait, faire,
il, jour, luy, leur, les, maison, ment, mon, non, on, pour, par; plain 60-142 ba ... ja, li, lu, ma, na, pa, que, qui,
ra, ri, ta, va, vous, votre, voir. Single letters: h = a, d = e, m = y, x = n, p = t, q = s. Names also have numbers.
`key.tsv` gives each value with its source; those marked K rest on the ff. 1-2 copy alone.

## Agreement with Tomokiyo's table
Made independently, compared afterwards: of the 148 signs in both, 142 agree and 6 differ. Three of the six come from the
ff. 1-2 copy (20, 61, 106), and three were ours: 9 (the sign in "Bluet" is the letter g), the letter b (a guess, it is g) and 18 (l). Corrected in
`key.tsv`. His table also gives 9 = a ("a affaire"), 86 = he, 94 = ou and 129 = su, which our reading of f. 23v needs.

## Second reading, blind
A second AI reader (Claude Opus 5.6, separate agent, 22 Dec 2026) had only crops of f. 23 and the frozen table, not this
reading. `second_reading_blind.tsv`, `second_reading_table.tsv`. The 52 words of the bare runs of f. 23: **52 of 52 the
same**; the second reader marked 44 sure and 8 probable (emporter, marché, Mery, sur, ou, affaire, com-, 5). Sure for both
readers: 43. It is the same model as the first reader, so this is not a human check.

## Test
Table frozen before ff. 26r-27r (letter of Sedan, 26 Dec 1651) were opened, then measured once against the old glosses
(`measure/`). Criterion fixed in advance: at least 0.85 and at least best control + 0.30, on runs whose signs are all
in the table. Result: **0.928** on 15 runs, 149 letters; best of 200 permuted tables 0.309. All 50 runs, missing signs
counted as errors: 0.712 (309 of 363 signs in the table). With f. 23 values only: 0.905 on 7 runs, 62 letters.
Limits: the same reader saw cipher and gloss on one image; the ff. 1-2 copy may itself come from these glosses; the
freeze is a local hash, not lodged outside the machine; f. 23 was read before the freeze and is not evidence of the test.
The values marked H were added after the measurement.

## Reading
`f23_bare_runs.tsv` (each bare run, value by value) and `f23_reading.txt` (whole letter).
Independent support: Mazarin entered Epernay on 2 or 3 January 1652 by the chronologies found on the web, which fits a
two-day halt and a letter of the 5th; Novion and Bailleul are named with the presidents "au mortier".
Also read: f. 27r, "M. le mareschal de l'Hospital", bare on the leaf.

## Transcription doubts
- f. 23v l. 11, third figure of 12[.] in the gutter - read: 129 = su, supplied from "Méry su(r) Seine"; checked: image, decode, transcription (second reader)
- f. 23v l. 6, 40 grave - read: 40 grave (pe) where "s'emporter" needs 41 grave (po), taken as a slip; checked: image, decode, transcription
- 35 with a macron, twice - read: me (et me commande; amener), the usual sign is 35 grave; checked: image, decode, transcription; the first of the two (f. 23v l. 14) is disputed: macron, circumflex and grave have all been read (last section)
- the day, 5 - read: the figure 5, though 5 is also the sign for i, since Mazarin reached Epernay on 2 or 3 January; checked: image, decode, transcription; counted as sure since 27 Dec 2026 on KubaFracek's evidence (f. 29r)
- "M. de Gouville" - read: gloss Gouville; 80 = ga in "gardes", so Gauville is possible; checked: image, decode

## Remaining gaps
- "sur", f. 23v l. 11: the last figure of 12[.] is hidden in the binding - blocker: illegible
- "s'emporter", f. 23v l. 6: the sign is 40 grave (pe) where the word needs po; a slip of the writer - blocker: workable; no better image can change it
- Address leaf: `478 10 14 14 18 40 61 71 67 19 70 4 5` (48 struck), about 13 groups without accents, another system - blocker: no-key-material; too short alone
- The other ciphered leaves: canvases 3-112 (to f. 63) looked through on 23 Dec 2026 (last section); every bare run found and read there is in Chéruel's print. The leaves after f. 63 were not looked at; they are other letters, not part of this one - blocker: workable
- The copy at Aff. étr., France 887, f. 4 - blocker: needs-physical-access; not seen

## Escalation
- [x] siblings: ff. 26-27 used for the test and further values; ff. 34v-35r, 50r-52r and 63r-v read with the same table (KubaFracek, 23 Dec 2026); after f. 63 not surveyed
- [x] clear-pages: old decipherment on f. 23; the copy at Aff. étr., France 887, f. 4 not seen
- [x] known-keys: copy of the key at ff. 1-2 and S. Tomokiyo's table
- [x] print: Chéruel IV no. CCXL and V, table of 5 January 1652
- [x] key-rebuild: `key.tsv`
- [x] retry: second reading, 52 of 52 words the same. Address tried with this table: no sense

## Statistical validation (22 Dec 2026, at the write-up)
`docs/_validate.py` on the bare runs of f. 23 (`validation.tsv`, 128 signs of 60 types): **underdetermined**, the text is too short for a table of this size. The evidence is the test on ff. 26-27.

Images: Gallica btv1b9063488m, canvases 3-6, 40-42, 47-49 (not committed). Worked by Claude Opus 5.6 run by Brice Dudout;
second reading by another agent of the same model. A human reader has looked at one accent only (last section).

## Independent transcription, a second test of the table, and the address leaf (2026-12-23, KubaFracek)
Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). Files in `verification_kubafracek/`.
It uses Brice Dudout's transcription, table and test, and through them S. Tomokiyo's table. No human check of the signs yet.

**Transcription.** f. 23r-v, the address leaf, ff. 26r-27r, and also ff. 27v-28r, were transcribed sign by sign from the BnF images
before any file of this folder was opened, except the sign column of `key.tsv` (`blind_transcription.txt`, SHA-256 in
`blind_transcription.sha256`). The order rests on our own record; the hash was not lodged outside the machine. The old glosses stand on the same pages and were seen.
`compare.py` gives `result.txt`:
- bare runs of f. 23: 127 of 129 signs the same. f. 23v l. 18: we read `5 q` (i, s) where the file has 59 (is); the last stroke is
  the straight one of q. The word stays "mois". f. 23v l. 14: the mark over 35 before "co-m(mande)" is a short bar
  running into a heavy grave, neither a clean macron (file) nor a circumflex (ours).
- glossed runs of ff. 26r-27r: 351 of 363 the same. One difference is only 9 for g (a sign our blind file did not separate). The
  other 11 are accents, never figures. On the image 8 go to the file (accents our transcription lost in the tails of the glosses),
  2 to us (f. 26r: 49 has no macron; 56 has a grave), and 1 stays open (61 or 61 acute).

**Second test of the table.** `key.tsv` as it stood, on the glossed runs of ff. 27v-28r, which the earlier work did not use:
0.958 on the 8 runs whose signs are all in the table (68 letters; best of 1000 permuted tables 0.485). On all 21 scored runs,
missing signs counted as errors: 0.582 (347 letters; best permuted 0.130; 98 of 112 signs have a value). The loss is mostly in names absent
from the table. The criterion was not fixed in advance, and the glosses were read by the same reader as the signs.
`new_values.tsv` lists the values these glosses add or confirm; `key.tsv` is unchanged.

**One more bare run read**, f. 28r, last line: "La lettre marquée Q Q est pour" `37m 31g 22 122 x 20g q 47g 110 31g 51g 38g` =
Madame|la|p|ri|n|ce|s|se|pa|la|ti|ne: **Madame la princesse palatine**. Every value but 37m was already in `key.tsv`; 37m = Madame
stands under a gloss higher on the same page and in the ff. 1-2 copy.

**The doubtful words of f. 23v**
- the day, 5: f. 29r opens with the date in cipher, `... 32g 10 76 o 122 d 24`, under the old gloss "10 fevrier": the day is
  written as a plain figure. With the letter dated Epernay, 5 January, in Chéruel's table, we count the 5 as sure.
- su(r): 129 = su is now attested by two glosses on f. 29r, but the last figure of 12[.] stays hidden in the binding. Not sure.
- me: the mark on 35 is described above; the grave would give me, but the mark is not clean. Not sure.
- s'emporter: the image has 40 grave (pe). Still a slip of the writer. Not sure.
So 49 of the 52 words by the count above, 94.2%: **not 95%**. `fraction_read` is left at 0.923 for the maintainers to decide.
- "M. de Gouville": the same signs `80 o 82g` stand on f. 27v under a gloss beginning "gau-", and 80 = ga in "gardes": the cipher spells **Gauville**.

**Address leaf (canvas 42): a proposed reading.** `Pour 478 [48] 10 14 14 18 40 61 71 67 19 70 4 5`. The ten groups after the struck one fit
**a b b e F o u qu e t**, the addressee of the volume (its open addresses read "Pour Monsieur l'abbé Fouquet"). The doubled 14 falls
on bb, and the values are in alphabetical order: 10 a, 14 b, 18 and 19 e, 40 f, 61 o, 67 qu, 70 t, 71 u. Of the 1,814,400 orders of these ten
numbers 2 fit. No ten-unit stretch of the letter's own text fits any ten-group stretch of the address (0 of 5373). The fit was found by eye after the numbers were
known, qu as one group is our choice, and no other text in this system was found, so it is a proposal, not a proven key. 478 (a title such as
"Monsieur l'"?) and the final 4 5 are not read. It is not counted in any share.

**The volume, canvases 3-112 (to f. 63), looked through at small size.** No other leaf was seen in the system of the address. The address on canvas 22
(`58g 119 ...`, with letters and special signs) looks like yet another. Leaves in the main cipher with no old decipherment, or almost none:
ff. 34v-35r (18-20 April 1652), 50r-52r, 63r-v (Sedan, 25 October 1652). They are read in the next section.

## Ff. 34v-35r, 50r-52r, 63r-v read as a test of the table: all four letters are already in print (2026-12-23, KubaFracek)
Same workers and tools as the section above; files in `verification_kubafracek/`. **No new letter text is claimed.** The leaves carry no old decipherment.
Chéruel prints all four letters in clear (how much of the print was seen before our reading was hashed: see Order of work):
- f. 34v, end of the letter of 18 April 1652: *Lettres de Mazarin* V, no. XXXVII, p. 88-89 (from the copy in Aff. étr., France, t. 269).
- f. 35r, 20 April 1652: V, no. XXXVIII, p. 90 (from this original).
- ff. 50r-52r, Gien, 6 April 1652: V, no. XXVIII, p. 69-73 (from the copy in t. 269).
- f. 63r-v, Sedan, 25 October 1652, to the procureur général, Nicolas Fouquet, not to the abbé: *Mémoires sur ... Fouquet* I (1862), p. 208-210, almost whole in modern spelling; the second half also in V, no. CLXXIV, p. 421-422.

**Order of work.** (1) 2139 signs transcribed from the images and hashed (`blind_transcription_f34-63.txt`). (2) `key.tsv` as it stands, then `new_values.tsv`,
then 42 signs guessed from the sense of the words around them (`context_values.tsv`), and the reading (`reading_f34-63.tsv`): hashed in `before_print_f34-63.sha256`.
(3) Only then the printed letters were opened and read. The order rests on our own record.
**One leak between (1) and (2).** After the signs were hashed, and before the guessed values and the reading were written down, vol. V was downloaded and searched
by keyword, to see whether the letters are in print. The search printed about forty single lines. Two of them are from the letter of ff. 50r-52r: "...la distribution d'argent qu'on a
faicte à la canaille, et ou" and "par le moyen des bons bourgeois, la canaille de s'attrouper et de faire". They could have helped with 50r.15 (*distribution*, *canaille*), and so with the values
64 = bu and 72 = di; 64 has no other support than *distribution* and *distribuer*. "canaille" and "sedition" had been read before, since they were among the words searched for. So the transcription is blind to the
print, but the reading of f. 50r l. 15 is not. The headers of the two hashed files say "before the printed text was opened"; they are left as hashed, and this paragraph corrects them. The clear passages between the runs were read with the signs and helped the guesses,
and a language model may have met Chéruel's text in training; neither can be ruled out by a hash.

**Result** (`read_f34-63.py`, `result_f34-63.txt`). Signs with a value: 1982 (92.7%) from the unchanged `key.tsv`, 2014 (94.2%) with `new_values.tsv`. Of 946 cipher words:

| | words | ff. 34v-35r | ff. 50r-52r | f. 63r-v | agree with the print* |
|---|---|---|---|---|---|
| A, `key.tsv` alone | 713 | 72 | 511 | 130 | 743 of 768 |
| B, with `new_values.tsv` | 23 | 4 | 18 | 1 | 24 of 25 |
| C, with a guessed value that fits two or more places | 124 | 6 | 88 | 30 | 126 of 132 |
| D, probable (value from one place, accent missing or settled by sense) | 44 | 8 | 29 | 7 | 44 of 46 |
| E, not read | 42 | 3 | 25 | 14 | - |

*`print_check.py`, `result_print_check.txt`; same word or a spelling variant. It splits elided words, so its totals are higher.
So 736 of 946 words (77.8%) stood without any guess. Looking through the 34 words of A-D that do not agree, we find other wording, word division, titles and numerals, and no
word that shows a wrong value (one sign is off: f. 50r "l'ont pas approuvé" for "n'ont"). All 42 guessed values occur in a word that the print confirms. They are still marked as guesses there, and `key.tsv` is unchanged.
Control for the table: mean log-probability per letter -2.316 for `key.tsv`, best of 1000 permuted tables -2.519, mean -2.909 (trigram model from only 5969 letters of the leaves' own clear text).
The same model could not have settled the guessed values: the chosen one is among the first ten of 162 in only 13 of 42 cases.

**From the print, not from us** (`print_values.tsv`): 62g Garde des sceaux, 34 M. le Prince, 28m Chavigny, 30m comte de Brienne, 40 alone Mme de Chevreuse, 47 M. le Cardinal,
33c quand, 34c quoy, 75a grand, 55m beaucoup, 50m aussi, 54 Paris, 73 do. Most rest on one place.

**Where the leaf differs from the print.** The date "de Gien le six avril" stands in cipher at the end of f. 52r and is not in the printed body. The leaf has "demain de Xaintes" (print "aprez-demain de Saintes"),
"pouvoit faire" ("pourroit faire"), "voyant" ("croyant"), and on f. 63r "ses sujets heureux" (1862 print "ses succès heureux").

**Gaps.** 17 signs in seven places have no counterpart in the print: 15 60m (three times), 15 74m and 74m, 89g, 27, and `15 30 29g 40g` alone in brackets on f. 51v. They may be padding,
which this table has not been shown to have, or words the copies left out. Blocker: too few places, and no gloss. 80a is "ga" in "garnison" but falls on "J'ay" at the head of f. 50r: open.
`full_text_f34-63.txt` gives clear and cipher parts together (words from the print starred), `translation_f34-63.md` an English translation.
`fraction_read` still describes f. 23 only and is not changed.

## The four doubtful words of f. 23v again (27 December 2026, Brice Dudout, with Claude agents)
**Two counts of the 52 words. By the criterion fixed beforehand: 49 (94.2%). With a human reader's look at one accent, made after that measurement: 50 (96.2%).**
The second departs from the criterion and does not replace the first. `fraction_read` holds the first (0.942; decided on review, 28 Dec 2026, because the accent stays disputed) and its source line gives both.

| word | before | now | why |
|---|---|---|---|
| the day, 5 | not counted | counted | **KubaFracek's finding** (his section above, PR #3451): on f. 29r the day stands as a plain figure under an old gloss, and Chéruel V dates the letter 5 January. We only apply it. At the merge of #3451 the maintainers kept 48 of 52 |
| me | not counted | counted only with the human reader | below |
| su(r) | not counted | not counted | last figure hidden in the binding; not readable for a further blind AI reader either |
| s'emporter | not counted | not counted | 40 grave is pe; the sign does not carry po |

**The criterion** was written and hashed before the images were opened in this round (SHA-256 72665149cb167a2b104909608f18c38a0619fd16bd6a70d9cd38b85af7a5b62e). The words and the
earlier opinions on them were known; only the readings of the accent were blind. For "me" it asked four things of 35 before "co-m(mande)", f. 23v l. 14:
- (a) the figures are 35: met; the file, the second reading and KubaFracek's transcription all have 35.
- (b) the accent is not read as a circumflex (35 circumflex = *quelque*): **not met.** A further blind AI reader, shown single signs without text or values, said "circumflex, not sure".
- (c) at least 80% of the control accents right: met, 17 of 17.
- (d) the same sign, 35 grave, has the value me elsewhere without this word: met. It stands under old glosses at f. 26r l. 1 "vous me mandez" (`140 35g 34g x 71`, the same in both transcriptions),
  f. 23r "mes interests" and f. 23v "mes gardes".

So by the criterion "me" stays a gap: 49 of 52.

**The human reader, afterwards.** The accent was shown among three controls whose accents are fixed by old glosses (circumflex, flat bar, grave), with an example of each and "none"; one pass, order shuffled, no values
named. The rule for the answers was hashed before them (SHA-256 063aba0bccb7682595b1e08496018491ac569e00244a85706a2d131345efefde). The reader chose the grave, got the three controls
right, and says the expected reading was not seen before answering. With the grave, 35 = me, and the word can be counted: 50 of 52.

**Against us.** This accent has now been read five times: a macron (this file), "macron or grave" (second reading), a circumflex marked doubtful, then "a short bar running into a heavy grave" (KubaFracek),
"circumflex, not sure" (the further blind reader), a grave (human reader). The human reader is one person, on our side, not an outside check, and the question was asked because the criterion had failed.
A circumflex would give "et quelque co-mmande", which makes no sense here, but sense was not allowed to decide. `f23_bare_runs.tsv` keeps the sign as first transcribed (35m); the reading, me, is the same with a macron or a grave.
