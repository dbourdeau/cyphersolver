# Munich to Cetto in Paris, 1799 (BayHStA, Gesandtschaft Paris 1447): a Bavarian code rebuilt, and four pages without clear text read in part

Status: **read in part**. The despatches of this volume were deciphered between the lines at the time. Four pages were not: the end of a memoir on Düsseldorf, 565 groups. A key was learned from 48 deciphered images and tested on a despatch kept out; with it 326 of 447 words were sure (0.729). A second key, made **after** the test from 26 more images and not tested itself, gives **337 of 447 (0.754)**, 97 probable, 7 restored, 6 open; only the sure ones are counted. No write-up.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcriptions or the reading against the images.

Added later the same day: `key_2.tsv` tried on two older files. The one test possible **failed** by a little (0.787, bar 0.80); four values are proposed, not validated. See "The same code in 1795-1797?".

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Paris 1447**, "Politischer Schriftwechsel", 1799, 178 images: https://www.gda.bayern.de/mets/199620e0-327d-46ea-955a-d6dd7761f74f . No image is copied here.

| Piece | Date (1799) | Images | Use |
|---|---|---|---|
| despatches | 24 Mar; 26-30 Mar; 6 Apr (no 4); 5 or 15 Apr (no 5) | 33-39, 53-71 | second key only |
| no 6 | 21 Apr | 84-90 | key |
| no 7 and annex | 27 Apr | 91-97 | key |
| no 8 | 3 May | 112-115 | key |
| no 9 and a note | 14 May | 122-128 | key |
| no 10 | 22 May | 129-132 | key |
| annex a to no 13, first part | sent 17 Jun | 133-135 | key |
| **annex a to no 13, end** | sent 17 Jun | **136-137** | **the text read here** |
| nos 11, 12 | 1 and 9 Jun | 138-145 | key |
| nos 13, 14 | 17 and 25 Jun | 154-161 | key |
| no 15 | 4 Jul | 162 | kept out, test |

The despatches are signed "Max. Jos. Electeur" and by Montgelas.

**What the memoir is.** Image 133 has "cotte a:" in its margin, that is, annex a. No 13 has the same "cotte a." beside the sentence "Je Vous envoye à cet effet copie d'un memoire qu'à envoyé mon Conseiller intime de ce pays" (image 155), about the wish of the people of Düsseldorf to see their fortifications demolished like those of Mannheim. So the memoir was sent with no 13; its author is that privy councillor, not named. The link rests on this mark and on the subject.

Terms of use: the page of the Bavarian State Archives (https://www.gda.bayern.de/footer/nutzungsbedingungen, 404 on 22 and 23 Dec 2026; read in the copy http://web.archive.org/web/20260213074623/https://www.gda.bayern.de/footer/nutzungsbedingungen) puts its digitised items under CC0 or the Public Domain Mark and asks for archive and shelfmark. The German Digital Library gives CC0 for this file. Neither names AI analysis or text mining. The site had no robots.txt (404) on 23 Dec 2026.

## The code

Four-figure groups, 1001 to 3399 in these pages, in no alphabetical order: words, syllables, endings, a few phrases. Some groups stand where the clear text has a stop or nothing (3384, 3242, 3222, 3179, 3010). Strokes under figures are not transcribed; their meaning is not established. It is **not** the code of 1804 in `gravenreuth1804`: 2436 is *à* here and *demande* there, 2494 is *du* here and *n* there.

`key.tsv`: 1,370 groups, 763 with grade A, 607 with grade B (proposed only). The values come from a program that cuts the clear text into pieces, so an ending can stick to the wrong neighbour.

## Test

Protocol, target figures and key were hashed before the measure (local hashes only, `verification/GEL.txt`). Despatch no 15 was kept out of the key.

| Key | Found in place | Share | Best of 200 permuted keys |
|---|---|---|---|
| grade A values | 81 of 84 | **0.964** | 0.179 (mean 0.073) |
| grade A values of three letters or more (added afterwards) | 54 of 56 | 0.964 | 0.090 |

Bar set beforehand: 0.80, 0.30 above the control, 60 groups. The program that measures was hashed with the key, before the clear text of no 15 was typed. Limits: whoever copied the figures of no 15 saw its clear text on the same image; the key was made by the program without it.

## Second key, after the test

`key_2.tsv` is a separate file, made after the measure above, which was not repeated: **no test score is claimed for it**. `key.tsv`, the test and its hashed files are unchanged. The rules were written before the new images were copied (`verification/suite/PROTOCOLE-2.md`): same program, same grades, same status rule.

- Images 33-39 and 53-71, about 8,270 groups, were copied once by four agents who saw neither the first key nor the four pages.
- 1,588 groups: 940 grade A, 648 grade B (first key: 763 and 607). 215 values rose from B to A, 87 fell from A to B.
- On the four pages 22 probable words and one open word became sure, and 12 sure words fell to probable, among them *tout* (three times: the group also stands for *toute*), *grand* and *situation*. All changes: `verification/suite/changes.tsv`.
- Seven groups of the four pages that had no value now have one. Two of them fit three words restored before: 3278 (*euple*, in *peuple*) and 3326 (*bras*, in *braconniers* and *braquer*). Five words open before are now filled: 3159 *connoître* (A, two places); 2367 *adopte*, so *adoptoit* (A, two places; the ending is B); 2525 *éclat*, so *a éclaté*; 3174 *non seulement*, which the *mais encore* two lines below calls for; 2608 *liens*, so *liés*, the weakest. The last three rest on one place each and stay probable.

## The same code in 1795-1797? (added 23 Dec 2026)

Both files below carry clear text of the time: nothing here is a new reading. `key.tsv`, `key_2.tsv` and the reading of the four pages are unchanged. Folder: `verification/montgelas74/`.

**Montgelas papers (BayHStA, NL Montgelas Maximilian 74, catalogue 584).** Two enciphered sheets with the clear text between the lines, to Montgelas while he served the duke of Zweibrücken. Two readers copied them from 2776-pixel images without seeing the key; their figures agree on all 194 groups. The key, the bar (0.80, 0.30 above the control, 60 groups) and the rule were hashed before the copies; the short program that applies the 1799 measure to these files was written after them.

| Sheet | Grade A values of `key_2.tsv` found in place | Share | Best of 200 permuted keys | Result |
|---|---|---|---|---|
| B (image 5, 124 groups: Madame de Forbach struck off the list of émigrés) | 63 of 80 | **0.787** | 0.163 | **test failed**, just under the bar |
| A (image 4, 70 groups: Bischoffwerder and the king of Prussia) | 2 of 24 | 0.083 | 0.250 | not this key |

Sheet B is far above chance, so the same code, or a close relative, is likely, but the bar set beforehand was missed. Seen afterwards, and not a test: copies A and B have "leste" in line 2; with "liste" the count is 66 of 80 (0.825). The page does not settle it (next paragraph), and **the result stays 0.787**. `proposed_values.tsv` lists four groups that neither key has (1645 *cinquante*, 2604 *mille*, 1539 *vend*, 1233 *Mlle*) and one change (3113 *livre*). They rest on one place each, were cut by hand by someone who knew the key, and are **proposed, not validated**; they are not merged into `key_2.tsv`. None of them occurs in the four pages read above.

**The clear text, copied again.** Another agent made a second copy of the clear text of both sheets (`copies/clear_2/`); a third reader then looked at the disputed words on strips of the image, without being told what the copies say (`copies/clear_3/`), though the list of places showed where to look. All differences: `clear_text_disagreements.tsv`. Sheet A: one, *dela* written as one word. Sheet B: "leste" or "liste" stays open (the second copy has *liste*; the third reader finds *e* probable, no dot, *i* not excluded), as does the name *John* (second copy *Gohr*); the endings of *conseillerois* and *voudrois* are probably *-ois*, not *-ais*. The measure was not run again on these copies.

**Gesandtschaft Paris 255 (Dec 1796 - Dec 1797, 280 images).** Letters of Duke Max Joseph of Zweibrücken to Cetto. Counted on 900-pixel images, one pass: 154 images have figures with clear text between the lines, 1 more has a short line without it (image 261, 6 groups), 121 are all in clear, 2 are blank, and 2 have bare figures only: images 90-91, Cetto's no 28 to the duke, about 52 groups. No clear copy of no 28 was noticed in the volume. At 900 pixels the figures cannot be copied: two blind readers agreed on 13 of 155, 71 of 236 and 81 of 309 groups. So no value was taken from this volume and no 28 was not tried. Larger images are needed.

## The four pages

Two readers copied the figures; the second did not see the first copy, the key or the clear text. They agree on 563 of 565 groups; the two differences (2673 or 2672, 3312 or 3342) are on corrected figures and the words there are counted as probable. Both readers are Claude agents.

- Reading, with the second key: `reading/annex_a_end.md`; working translation: `reading/annex_a_end_en.md`; every word with its groups and key values: `verification/suite/lecture-2.tsv`. The first reading, with the tested key: `verification/lecture_1.md` and `verification/lecture.tsv`.
- A word is sure only if all its groups have a grade A value that fits it. Elided words (l', d') count as words; *non seulement*, one group, counts as one. The division into words and the probable words were made by one reader who knew the context; nobody has repeated that step, and whoever filled the open words had seen the first reading.
- 12 groups (12 places) are in neither key. Seven words are restored around them (Windeck, spéculation, lucrative, ouvriers, indignation, écoutent, humanité).
- Open: 1189, 1967, 1762, 1424, 2261 (a country beside Berg). In "cesser la [2310]e des contributions" 2310 is *vous* everywhere else, which does not fit.

**What it says.** The people of Berg have been patient; soldiers sent to enforce payment in Windeck were met with respect. The rebuilding of the fortifications of Düsseldorf is another matter: the workmen's discontent broke out so seriously that the French general there turned cannon on the town. The writer asks for Berg to be brought inside the line of demarcation, or else for the works to be demolished and the requisitions ended. No 9 of 14 May (images 125-126) has the same two requests in clear text of the time, which fits.

## Prior art (23 Dec 2026)

No edition, key or decipherment of these four pages was found. Searched: this repository (catalogue, targets, pull requests and issues; nothing on Paris 1447; 584 and 2007 are other Bavarian files); DECODE, public search, "Cetto", 0 records; the web, four queries. D. Neri-Ultsch, *Anton Freiherr von Cetto (1756-1847)* (1993), was searched later the same day in the machine-read text of the Bavarian State Library's copy (bsb00026808), with no key or decipherment noticed; it cites a letter of Max IV Joseph to Cetto of 17 June 1799, the day annex a was sent, under **BayHStA, MA 2079**, on negotiating the freeing of Düsseldorf. **Not opened:** MA 2079, E. Weis's *Montgelas*, and the archives of the duchy of Berg; the memoir may survive in clear there. So no claim is made that the text is unknown.

For the two files of 1795-1797: this repository, pull requests and issues have only the catalogue entry 584. DECODE, public search without login (23 Dec 2026): "Montgelas", "Cetto", "Zweibr" and "Bayerisches" gave 0 records each; it was not searched by shelfmark. In open access, Neri-Ultsch's biography of Cetto (above; its list of sources has Nachlass Montgelas 39, 61, 62, 79 and 131, not 74) was searched and read in part; no edition of these sheets or of Cetto's letters of 1795-1797, and no key, was noticed. P. Bailleu, *Preußen und Frankreich*, vol. 1, and the *Politische Correspondenz Karl Friedrichs von Baden*, vols 1-2, were searched by word only ("Cetto", "Forbach"): a passing mention or an extract, nothing on these sheets. **Not read:** E. Weis, *Montgelas* (no open copy found); H. Ammerich, "Anton Freiherr von Cetto", *Pfälzer Lebensbilder* 3 (1977); Adalbert Prinz von Bayern, *Der Herzog und die Tänzerin* (1966), on the Forbach family; the perspectivia.net copy of Neri-Ultsch (the site did not answer). So no claim is made that these texts are unpublished.

## Files

`verification/PROTOCOLE.md` (protocol, French), `verification/paires/` (figures and clear text line by line; one reading, not repeated), `verification/outils/` (`apprendre.py` makes the key, `mesure.py` the test, `lecture.py` the word count). All three replay from the folder. `verification/suite/` has the same for the second key (`apprendre2.py`, `lecture2.py`, which call the first programs).
