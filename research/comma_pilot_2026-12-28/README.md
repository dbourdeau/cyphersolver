# CoMMA: machine search of about 32,700 medieval manuscripts for cipher (28 Dec 2026)

Status: all seven files searched. Nothing here is a catalogue lead: the ciphers established here are all read or partly read.

CoMMA (Corpus of Multilingual Medieval Archives, Inria; Hugging Face `comma-project/comma-jsonl`, CC-BY 4.0) is
machine-read text (Kraken, `catmus-medieval-1.6.0`) of medieval manuscripts, in seven files of up to 5,000. Small
per-manuscript files from `comma-project/alto-dataset` and page images from the BnF image service were also fetched.

## Result

21 manuscripts with cipher, 16 of them checked on the page image, plus the known St Gallen 552; 5 more are possible.
Most use the vowel cipher (each vowel replaced by the next consonant: a>b, e>f, i>k, o>p, u>x). Latin 6943 moves every
letter on by one, Latin 3719 moves the vowels on by two, Latin 7161 writes words backwards, and Oxford, St John's 17 has several systems on one page. Known
16th-century diplomatic ciphers (e.g. Français 3022) also came up; they are handled elsewhere in the project. The same data are in `finds.json`; readings word
by word for part of them are in `readings/`, checked with `scripts/check_reading.py`.

| Manuscript | Date | Where | Text | Image seen | Note |
|---|---|---|---|---|---|
| Paris, BnF, Latin 7299A | c. 1075-1100 | ff. 56v-62v, 83v-84r (views 116-128, 170-171) | `Skext bxtfm prf scrkpsk` = sicut autem prescripsi | yes | many words glossed in clear by a later hand; text edited in Juste 2007, not seen; BnF notice does not mention the cipher; targets/bnfvowels |
| Avranches, BM, 229 | c. 991-1100 | about 25 glosses, text lines 11706-15881 | `cpntrbrxb; mblx̃` = contraria (written contrarua); malum | no | from machine text only |
| Paris, BnF, Latin 17848 | 1440-1460 | view 37, left page; text line 361 | `scbndblxm kntfr dxbs pspnbs` = scandalum inter duas personas | yes | known: solved by Marco Ponzi, Medium, 15 Dec 2023; a recipe in a herbal for setting two people at odds; targets/bnfvowels |
| Paris, BnF, Latin 12711 | 1051-1150 | view 162, right page (numbered 154); text lines 26066, 26075-26076 | `de uplbtklkbus cum pxlpbstks` = de volatilibus cum pulpastis | yes | charter of Charles the Bald: poultry for the monks at Christmas and Easter; a later hand wrote the clear words above; known: the coded words are printed in Tessier, Recueil des actes de Charles II le Chauve II, p. 310; targets/bnfvowels |
| Paris, BnF, Latin 8318 | s. IX | ff. 13v, 18r | `mksfbxrk; spurklknfmp; gf xxprfenb` = misseburi; spurilinemo; geuuorfena (Old High German) | yes | known: H. Tiefenbach, Althochdeutsche Aratorglossen (1977) |
| Paris, BnF, Latin 7497 | s. IX | ff. 117v-120v (views 120-123), margins | `qxpd prfppsktkpnfs plrfs nxmfrp sxnt nps qxbm bpxd grfcps` = quod prepositiones plures numero sunt nos quam apud grecos | yes | running index in the margins of Priscian on prepositions (readings/latin7497.tsv); date of the hand not checked; Cinato, Priscien glose (2015) not checked; BnF notice read, no mention of cipher; targets/bnfvowels |
| Paris, BnF, Latin 13360 | s. IX (the note may be later) | f. 93r (view 193) | `lkbfr sbnctk pftrk cprbfkf bmfn` = liber sancti petri corbeie amen | yes | ownership note of Corbie, under the same words in clear; BnF notice read, no mention of cipher; targets/bnfvowels |
| Paris, BnF, Latin 17868 | c. 950-1050 | f. 17r | `title of a section` = competentes in astrorum industria | yes | known: deciphered by L. Thorndike, History of Magic I (1923), p. 715; same words in clear in Latin 7299A f. 81v; targets/bnfvowels |
| Paris, BnF, Latin 14167 | s. XI | f. 19v (view 22) | `thfpdfrkchp fxlbfrtxs sbcfrdps` = theodericho fulbertus sacerdos | yes | known: the coded address of Fulbert's letter is printed and solved in Levison 1946 and in Behrends's edition of 1976; targets/bnfvowels |
| Berlin, Staatsbibliothek, Phill. 1689 | s. XI (remedies s. XII) | f. 94r; text line 5020 | `sprtfs ut ppssant cokrf ...` = sortes ut possint coire vir et femina (Rose) | no | known: printed and read by V. Rose, 1893, no. 40 |
| Boulogne-sur-Mer, BM, 189 | c. 1000 | text lines 7559-7568 | `undfrs ...; mclxdam` = under ...-cludum (Old English glosses, in part) | no | machine text only; known: edited by Meritt 1959; R. I. Page, Introduction to English Runes, p. 86, describes the code in these glosses |
| Paris, BnF, Latin 13090 | s. XII | f. 43v (view 48) | `six lines under an Easter table` = Aduentum Domini non est celebrare Decembris ... | yes | known verses, in plain Latin elsewhere; no source found that mentions this ciphered copy; BnF notice read, no mention of cipher; targets/bnfvowels |
| Paris, BnF, Latin 5294 | s. XII | last leaf, verso (view 186) | `lkbfr sck skmphprkbnk mfttfnsks cfnpbkk` = liber sancti simphoriani mettensis cenobii | yes | known: ownership note of Saint-Symphorien, Metz, deciphered in Archiv 7 (1839); same words in clear above; targets/bnfvowels |
| Paris, BnF, Latin 1306 | s. XV | text line 135 | `phbnfs; sbuctp` = [i]ohanes; sancto (likely) | no | machine text only |
| Valenciennes, BM, 59 | 806 | f. 181v; text lines 11224-11226 | `es aug x ie legler prib pirp sereptp ... hobere dm prrtpetp (machine text)` = qui legis ora pro scriptore ut mereas habere deum protectorem | no | known: read in J. Mangeart's catalogue of 1860 (his no. 52), with a facsimile; scribe Agambertus |
| Oxford, St John's College, 17 | c. 1110 | f. 5v | `kd nfskup sfgfsf mkcfs ekdsknkof hsbuft` = in merito refert liber discrimine grates | yes | known: Derolez, Runica manuscripta; F. Wallis's online edition lists the cryptograms; the numeral lines carry a reading above them on the page; the sample was read from a small image and three letters do not fit the reading |
| Paris, BnF, Latin 3719 | beginning of s. XIII | f. 109r (view 227) | `Dym tgngq flqrgm dym sgntlq flqrls qdqrgm` = Dum teneo florem dum sentio floris odorem ... O monachi nigri non estis ad pinguia pigri | yes | known: the BnF notice (part 8) gives the rule and two of the verses; the other coded lines are not in it; targets/latin3719 |
| Paris, BnF, Latin 6943 | 30 August 1326 | f. 107v (view 218) | `fu ipd gxku ef boop dxssfouf nkmmfyknp usfdfoufyknp xkhftknp tftp ekf tbcbuk qfsxmuknp nfotkt bxhxtuk` = et hoc fuit de anno currente milleximo trecenteximo vigesimo seso die sabati perultimo mensis augusti | yes | known: solved in Colophons de manuscrits occidentaux V (1979); coded lines printed unsolved by P. Arnauldet, Le Bibliographe moderne 12 (1908), no. 845; targets/latin6943 |
| Paris, BnF, Francais 571 | s. XIV, before c. 1326-1330 | f. 122r (view 247) | `Mkchbxs df brkfpfkl cbnpnnfs df sbknt Gfrk df Vblfnchkfnfs mfscrksk. Prkkfs ppxr lxk. Et kl prkfrb ppxr vpxs b dkfx` = Michaus de Arieoeil canonnes de Saint Geri de Valenchienes m'escrisi. Priies pour lui. Et il priera pour vous a Dieu | yes | known: read by Paulin Paris (Brieoeil) and quoted by Mangeart 1860; a later hand wrote the reading above the lines |
| Munich, BSB, Clm 14499 | s. XIV | f. 1r (image 3), margin, twice | `pbtfr npstfr` = pater noster | yes | pen trial or note beside verses; the coded Pater noster is a stock formula, printed from other manuscripts by Hickes 1705 and Levison 1946; no mention of this copy found |
| Paris, BnF, Latin 7161 | s. XV | f. 88v (view 91) | `anunger taineuda miuit nemon rutecifitnas silecui se iuq retson retap` = pater noster qui es in celis sanctificetur nomen tuum adveniat regnum ... | yes | the whole Lord's Prayer backwards, margin note "pater noster inversum", between a charm against fever and one for a prisoner, among alchemical recipes (corrected 1 Jan 2027: "three times a day" belongs to the prisoner's charm); written up in `targets/backwardspater`; the BnF notice does not mention it; prior-print check of 29 Dec 2026 found nothing |

Possible, not established:

| Manuscript | Date | Where | Text | Image seen | Note |
|---|---|---|---|---|---|
| Troyes, BM, 1380 | s. XII | f. 15r, top margin | `tbnt pmft q nxl nf crfkt / mbnbcf q nxl nf crkfnt / dxnf q nkfnt rftkfnt / fpl` = Old French saying on the fool who promises, threatens and gives too much | yes | read 1 Jan 2027, see `comma_deep_2027-01-01/finds.json` |
| Paris, BnF, NAL 241 | s. X-XI | Gallica view 191 | `plxgfntb` = plugenta, gloss to *uernantes* | yes | known: printed with the solution in Steinmeyer and Sievers II (1882) |
| Troyes, BM, 1182 | c. 1250-1300 | margin lines 751-752 | `nxmfrp ... spfcbe` = numero ... specie (?) | no | machine text only (IRHT); may be misread Latin |
| Le Puy-en-Velay, BM, 4 | s. XV | text line 36817 | `Nphb̃nfs df pfrfrhp` = [i]ohannes de pere... (a name) | no | machine text only (IRHT) |
| Paris, BnF, Latin 15105 | s. XV | last leaf, view 233 | `Nfc mbpb tx tfrgf nbsxm pccxlps quf flxfntfs` = Nec mapa tu terge nasum occulosque fluentes | yes | read 1 Jan 2027, pen trial, see `comma_deep_2027-01-01/finds.json` |

Prior art: Latin 3719 (rule and two verses in the BnF notice), Latin 6943 (solved 1979), Latin 5294 (1839), Latin 17868 (1923), the address in Latin 14167 (1946, 1976), Latin 8318, Phill. 1689, Valenciennes 59, Français 571 and
St John's 17 are published as cipher. A wider search on 29 Dec 2026 (Google Books, HathiTrust, web, specialist books; details in `targets/bnfvowels/NOTES.md`) added Latin 17848 (Marco Ponzi 2023), Latin 12711 (coded words in Tessier's edition) and
Boulogne 189 (Meritt 1959; Page, *Introduction to English Runes*, p. 86). Solved on their own page: Latin 7299A (medieval glosses; text edited by Juste 2007) and Latin 13360 (the same words in clear above).
No earlier reading found: Latin 7497 (Cinato, *Priscien glosé*, 2015, not seen, must be checked), Latin 13090 (known verses), Latin 7161 (a prayer backwards, labelled so in the margin), Clm 14499 (a stock formula) and Avranches 229 (single words, machine text only).
That is not proof that there is none. No find of this sweep should be called a first reading.

**Lesson.** Four of these were found in print on 29 Dec 2026 by a second Claude session with one simple method: the archive.org full-text search for the coded string itself (`skmphprkbnk`, `fxlbfrtxs`, `usfdfoufyknp`), which our web searches on
shelfmarks and names had missed. Do this first for every new find. The service often answers with an error or no total: repeat, and do not count that as zero. The BnF notices of the BnF manuscripts in the first table except Latin 1306 were
read in Chrome (they refuse scripts); only that of Latin 3719 mentions cipher, on the separate page for part 8 of the volume, reached from the list at its foot; a first look at the main page missed it.
IRHT-hosted images are not fetched, so Avranches, Boulogne and Latin 1306 rest on machine text.

Written up: `targets/latin3719/`, `targets/latin6943/`, and `targets/bnfvowels/` for the nine BnF manuscripts in the common vowel cipher read on the images (three of them known in print).

## How it works

1. `build_vocab.py`: in how many manuscripts each word occurs, and a letter model.
2. `scan.py`: decodes every line with 11 simple systems and 12 wrong-key controls; also searches cipher words.
3. `odd.py`, `rank.py`: lines that fit the letter model far worse than the rest of their own book, among clean
   neighbours, rich in b f k p x h y z. `rank_runs.py`: runs of five or more such lines.

4. `words.py`, `top.py`: single enciphered words, ranked by book against wrong keys. `excess.py`, `early.sh`: books with more
   cipher-like words than wrong keys give. `oddold.py`: odd lines in books before 1200.

`scan.py` looks each word up once instead of once per key. It takes 97-152 seconds a file instead of 491-544, and gave
exactly the same rows on the whole of file 1 (86,842 and 733). `run_all.sh` and `words_all.sh` run everything.
No single list is enough: the word list missed Latin 13090 and the excess list caught it; the ownership notes and the
Fulbert address came from the odd lines.

## What it finds and what it misses

- 2,880 real lines enciphered by script (`recall_synthetic.txt`): a whole line in vowel cipher, shift or atbash is
  recognised 96-99% of the time by the letter model; vowel permutations 7-42%. Three enciphered words in a clear
  line: next-consonant 78-82%, previous-consonant 53-60%, shifts and atbash 21-32%, vowel permutations 1-4%.
- Real cases are harder, because the machine reader garbles unusual words. Reims 1269 f. 12v, Semur 1 f. 78r and
  Latin 974 f. 110v are not decodable from its text, but rank 1st, 2nd and 7th oddest line of their books.
  Latin 2335 f. 106r was not transcribed at all. St Gallen 552 p. 133 was found.
- The `rank.py` cutoff was set to 0.17 so that the Semur line passes; its pass is therefore not independent evidence.
- False alarms, decoding pass, real systems against controls: 40 to 15 at score 25, 90 to 86 at 20, 389 to 491 at 15.
  Only the top is worth reading.
- Not covered: dots for vowels, lines the machine reader skipped, invented signs (these only show as odd runs).
- Keyword search (634 rows): nothing useful.

## Second round: garbled lines (28 Dec 2026)

- `crib.py`, `crib_rank.py`: common phrases in vowel cipher, compared with a weighted edit distance that forgives usual
  misreadings; then ranked by the letter model against wrong keys. All dates, all seven files. Known finds rank near the top.
- `garbled.py`: every shift of the alphabet, the mirrored alphabet and backwards writing, by the letter model alone. All seven
  files. Other shifts are the control. It ranks the Latin 6943 colophon first; a phrase search or word search does not find it.
- Reading by eye of every ranked odd line and odd run before 1200 (8,773 and 15,484 rows, `dump.py`, `chunk.py`), by eleven
  separate readers under `reading_brief.md`. 27 made-up ciphers were hidden in the lists (`test_ciphers.json`): 22 were reported
  (next-letter 8 of 9, scrambled alphabet 8 of 9, invented signs 6 of 9). So about one short cipher in five is
  missed by reading, and one in three if it is in signs.
- No text in invented signs was established. The reports that remained were mostly Greek, upside-down pages, music and tables.

## Third round: from 1200 on, and other vowel keys (28 Dec 2026)

- Reading by eye of all 35,536 ranked odd lines from 1200 on (317 in 16th-century diplomatic volumes left out) and of the best 1,600 odd runs of each file (11,200 of 52,337; 389 left out), under `reading_brief_late.md`
  (`late.py`). 36 made-up ciphers were hidden in the lists (`test_ciphers_late.json`): 30 were reported at first reading, 34 after a second reading of the groups that missed some. This round found Latin 3719.
- `vowelkeys.py`, `vowel_rank.py`: for each book, the best of all vowel-for-consonant keys, against random keys. Nothing above the controls (best real 16, control 17).
- `crib.py` and `crib_rank.py` with `VKEY=cglqy` (the key of Latin 3719) and `VKEY=dglrz` (Ainard of Saint-Èvre, 10th century, Bischoff no. 11c) on all seven files: only misread text.

## Not reviewed

- From 1200 on: 41,137 lower-ranked odd runs were not read.
- Text that the machine reader skipped altogether cannot be found this way (known example: Latin 2335).
- Unsettled lines: Reims 773 `kblllensnlukie`, Reims 839 `dupogyfat dufmpourter`, Metz 1562, Latin 3860 line 14925,
  Latin 7349, Français 2640 line 9714, Latin 974 line 4941, Autun S 11 (9) line 5565, Sainte-Geneviève 208 lines 0-6 and 74-80
  (a repeated name-like formula), Alençon 643 lines 384-810, Orléans 267 lines 90-101.
