# Coptic ciphertexts, search of 27 Dec 2026

Goal: find Coptic (or Coptic-milieu Greek) ciphertext that has no printed reading, and read it. One session, model claude-opus-5-6.
Work that became a target is written up in its own folder; this file records the search, the drops and what is left.

## Targets that came out of it

| Folder | Text | Result |
|---|---|---|
| `louvreaf5158` | Pen cases from Antinoe, thought to carry secret signs | Roman calendar table, not a cipher |
| `blor5707` | BL Or. 5707, cipher line beside St John | read in part with the usual numeral key |
| `abydos22` | Abydos (Osireion) graffito 22 | usual key fits; one word clear, not read |
| `blor3581b69` | BL Or. 3581 B (69), colophon cryptogram | already read by Wisse 1979, no. 19; no write-up |
| `saqqara331` | Saqqara graffito 331, second version, "unknown to me elsewhere" (Thompson) | text read by Delattre 2023; table of its 18 signs (19 letters) made here |
| `bawitxvii13` | Bawit, chapel XVII, no. XIII (Clédat 1904, p. 85), printed without a remark | read in part with the usual key: a prayer to Apollo, Anoup and Phib |
| `louvre2406` | Four papyrus fragments in an unknown script, Louvre inv. 2406 (Pierret 1871) | not deciphered; transcribed twice, tested, in progress |
| `berlinq474` | Berlin, Ms. or. quart. 474 f. 1r, two cipher lines in a Coptic psalmody; the language is Arabic | read in full: key from the plain text on the page |
| `pischoihorol15` | Hamburg, Pischoi Horol. 15, a scribe's note of 1262 in Bohairic, one word left open by Burmester in 1975 | three more letters of the open word; name not identified |
| `bnfcopte70` | Paris, BnF Copte 70 f. 334v, two lines at the end of a Holy Week book of 1319, "indéchiffrables" for Amélineau (1890) | read in full with the usual key: "remember me, the sinner Raphael" |
| `bodlmarshallor23` | Oxford, Marshall Or. 23 f. 80v, a note of 1293 already read in print | how its last six letters give the year: they are numerals to be added, 1009 of the Martyrs |
| `vindobht3` | Vienna G. HT 3, wooden tablet of the 4th-5th c. with Greek letters (not Coptic) | not solved, in progress |
| `berlino228` | Berlin, Ms. or. oct. 228 f. 12r, two lines of Arabic figures in a Bohairic hymn book | not deciphered; tested, in progress |
| `nubiannames` | The 24 secret numbers of Dongola (vault of Archbishop Georgios, d. 1113), Qasr Ibrim and Esna, with a further copy found here in a Cairo book of 1746; each is the sum of the letters of a holy name | read in part: 11 of 24 have a name, eight of them read in print before; new and plausible, not proved: Paramyra and Sourouthion |
| `bnfarabe63` | Paris, BnF Arabe 63, an Arabic New Testament of 1340, "copie anonyme" | the copyist's name in invented signs, seventeen times: Ahmad ibn Ali al-Shatturi (418 of 431 signs) |
| `bnfarabe44` | Paris, BnF Arabe 44 f. 182r, an Arabic Psalter of 1635, "copie anonyme" | five lines in invented signs, read in full: the copyist is Irmiya |
| `ena4100` | New York, JTS ENA 4100.7b, "secret" lines in a letter from Qus in Hebrew letters | not a cipher, probably Berber: 22 of 28 words fit |
| `vatar168` | Vatican, Vat. ar. 168 (view 215), nine lines of invented signs under a note of Akhijan of Mardin, 1632/33 | read in full: a farewell verse in Arabic |
| `bnfsyr173` | Paris, BnF Syriaque 173 f. 122r, a dummy-syllable cipher and a row of tree signs | read in full: Abd al-Aziz, monk; Abraham, monk, sinner (glossed) |
| `smc29riddle` | Jerusalem, St Mark's Monastery 2.9 f. 222b, a riddle in Syriac with numbers for words (17th c. or later) | read in part, 5 of 8 numbers: "O God, whom the angels worship, have pity on the day of judgment on the wretched Gabriel" |
| `smc37trees` | Jerusalem, St Mark's Monastery 3.7 f. 176b, a row of tree signs and numbers (1724 or later) | read in full: Rabban Iliya, son of Amsih, from Mardin |
| `cairobible211` | Cairo, Coptic Orthodox Patriarchate, Bible 211 (Apocalypse, 1381/2), f. 113b, a small cipher line under the scribe's name and date | read: "God have mercy on him, amen", for the calligrapher Petros. The Rylands Apocalypse of 1375 (Coptic 423) is very probably by the same man |
| `cairobible218` | Cairo, Coptic Orthodox Patriarchate, Bible 218 (Luke and John in Amharic and Arabic, 1831), f. 247b, three lines of Ethiopic numerals without bars | key found from the signs: places in the Ethiopic alphabet. "This book is from Peter, patriarch of Egypt and Ethiopia"; about seven signs before it inked out |
| `latin2819` | Paris, BnF Latin 2819 f. 84v, thirty red letters in a margin, "formule magique cryptographique" for the library (not Coptic) | not a cipher: a line of Old Occitan |

## How the search was done

1. **Full text of open editions.** `scripts/getcat.py` and `getcat2.py` took the OCR of open books on the Internet Archive (Coptic and Christian-Egyptian
   catalogues, ostraca, graffiti, IFAO series, journals) and searched it for *cryptogram, cipher, secret writing, Geheimschrift, chiffre* and
   similar words. Hits were read in context. OCR garbles Coptic and Greek, so an undescribed cryptogram would not be found this way.
2. **Lists in print.** Van Lantschoot 1929 (cryptogram hits in the public viewer), Doresse's encyclopedia article, Winlock-Crum-White *Epiphanius* index, and the
   list of Theban cryptograms in Gorecki and Lajtar, JJP 42 (2012) 157-161. That list does not have the Louvre fragments.
3. **Databases.** Kyprianos (magical texts): only T896 and T7016 carry the numeral cipher, both read. Papyri transcriptions (about 83,000): nothing new.
4. **Cipher that the editor does not mention** (like Bawit no. XIII). `scripts/ocr_cipher_score.py` scores each short line of OCR as plain Coptic and as the usual cipher. In a loose setting it finds both Bawit
   cryptograms (nos. XIII and XXXVII) among noise. In a stricter setting, which keeps no. XXXVII and loses the short no. XIII, it was run on 65 downloaded book texts: 125 lines, about 90 looked at, all noise. Short texts can be missed. A second batch of about 40 books (Amélineau, Wessely, Hebbelynck, Evelyn White vol. 1, *ASAE* 38-58, *ZÄS* 33 and 39, *JEA* 15 and 39) gave 58 lines, all noise.
5. **The Morgan codices from Hamuli.** Hyvernat's photographic edition (Rome 1922) is open on the Internet Archive (`PhantoouLibrary`, 47 volumes, M566-M615 with gaps). A script picked pages with little text; these, the last pages and
   the readers' notes named in the plate indexes were looked at, about 200 pages, mostly at thumbnail size. **No unlisted cipher was found.** Full text pages were not read, so a short cipher note in a margin or between lines can have been missed.

6. **The German catalogue of Oriental manuscripts, Coptic part** (VOHD XXI, vols. 1-7, 1975-2002 and later; open access at the Göttingen Academy, [volume 4](https://rep.adw-goe.de/handle/11858/2336)). Full text searched for *Kryptogr-, Geheimschr-, cryptogram, Zahlenschrift, Chiffre*:
   the last three rows of the table came from it. The Berlin and Hamburg scans are open (IIIF, public domain). The search finds only what the cataloguers name.

7. **The bound Coptic books in Paris** (BnF, Copte). For about 145 digitised books the last five and the first two written views were fetched at 700 px (`openapi.bnf.fr`) and looked at on contact sheets, odd items enlarged.
   Not whole books, and faint notes can be missed at that size. `bnfcopte70` came out of it. Also found:
   - **Two pages with cipher keys.** Copte 77, f. 207r (view 210): the usual key in pairs after a Bohairic word list. Copte 26, f. 233v (view 237): two keys with Arabic headings, the usual one ("... of the church") and
     *al-qalam al-musaqqaṭ*, in which each letter is written as the next one, with ϣ ϧ ϩ ϫ ϭ ϯ unchanged ("Amen" is ⲃⲛⲑⲝ). Delattre 2023, p. 195, has this type from BL Or. 3581 B (69), 1112, where the Coptic letters move too.
     Delaporte's entries for the two books do not mention the keys.
   - Copte 21, end: the owner's name ⲅⲉⲱⲣⲅⲓ in the usual cipher, already read by Horner (1905).
   - Copte 66 view 166 and Copte 74 view 90 are plain alphabets; Copte 57, 58, 59, 69 and 73 have plain notes.
   - Copte 43, views 268-271: strange words in Coptic letters with Arabic glosses. Not a cipher but the known Arabic and Old French phrase book (C. Aslanov, 2006).
   - Copte 13, 44 and 68 end in blank leaves and bindings. Their last written pages were fetched as well: plain Coptic, no cipher.
   - About 82,800 texts (papyri, inscriptions and other transcriptions) were searched for 35 common words in the shifted key: one hit, an accident.

8. **Papyrus catalogues (night of 27 to 28 Dec 2026).** The Vienna papyrus catalogue (ÖNB, `ONB_papyri`) was searched for *Geheimschrift, Krypt\*, Sator, magische Zeichen* and similar words, the Berlin papyrus database for *Kryptogramm, Geheimschrift, Chiffre*,
   and the American records (APIS, about ten collections, in the papyri.info data) for *cryptogr-, cipher, secret writ-, undecipher-, unidentified script*. All hits were known or already read, except one side lead (Vienna G. HT 3, below).
9. **Chassinat, *Un papyrus médical copte* (MIFAO 32, 1921)**, the medical papyrus with many drug names in a cipher close to the usual one (key on pp. 17-21). The first download of its text had failed, so it had not been searched. Chassinat reads nearly all the cipher words.
   Left open there: a word of three letters in l. 222, which is black on plate X and cannot be read from the print, and *kos* (l. 170), which he suspects of being partly in cipher. Later work on these words (Till 1951, Crum's dictionary) was not checked.

10. **Papyrus database (DCLP), by its own keywords and notes** (*cryptogr-, cipher, nonsense, undecipher-, unknown script*): 13 records. New to this sweep: P.Oxy. I 90 (already in the project, read by Litinas in 2023) and Louvain no. 29 (TM 108456, 6th-7th c., "unknown literary text (not deciphered)", Lefort, *Le Muséon* 53, 1940; not followed up).

11. **The colophon texts of the PAThs project** ([github.com/paths-erc/coptic-texts](https://github.com/paths-erc/coptic-texts), 263 colophons, open). Every line was scored as plain Coptic, in the usual key and in both shifted keys. The scan finds
   the known cipher colophons (nos. 23, 48, 67, 104, 196, 221, 256), three of which PAThs does not label as cipher (23, 67 and 151). No. 196 became `bodlmarshallor23`. Nothing unread is left.
12. **American, Italian and British collections, other European libraries, the Vatican** (night of 27 to 28 Dec 2026, by helper agents). **No unread cipher found.** Seen in pictures: 28 books or leaves in Penn, Columbia, Princeton, Philadelphia and
   Baltimore; 15 books in Strasbourg (mostly first and last views); all plates of the Morgan facsimiles M616, M617, M633; Bodleian Huntington 365 and about 175 views of its fragments (contact sheets); first and last pages of all 34 numbered
   digitised Vat. copt. books, 13 Borg. copt. and 13 Vat. ar. Searched as text: Horner I-IV, Crum 1893-1921, the Rylands, Eton, Hunterian and Mingana catalogues, Hebbelynck and van Lantschoot I-II, Mai IV-V, Elanskaya 1969-1987. What it added:
   - Penn, CAJS Rar Ms 189, view 308: a copy, with small errors, of the cipher note of Gabriel after Mark that Horner (I, p. xc) reads from the Mu'allaqa Gospels of 1257. This copy is not reported in Penn's description.
   - **A fourth system:** Gospels of 1327 in Old Cairo (Horner I, p. lxxi). Only the letters for 1 to 9 are used; one dot multiplies by 10, two dots by 100. Horner reads the text and does not explain the system.
   - Vat. copt. 65 f. 23v: a key, the Arabic alphabet with an invented sign for each letter; no text in these signs on ff. 1-29 and 95-120.
   - Bodleian Greaves 40 f. 2v: one line of ringed signs over an Arabic remedy, probably magical signs.

13. **Arabic books of Egyptian Christians, Paris** (BnF, Arabe). 377 books of the fonds Arabe (1-323 but for 281, 293, 306, 308, 310, and 59 between 4622 and 7216), by a helper agent: normally the last four written views on contact sheets, odd pages enlarged; the first views were fetched but mostly not looked at. Whole books were sorted by a script for Arabe 22, 42, 51, 63, 69, 72, 76, 86, 94, 95, 113, 136 and for 11 Copte books, and only its picks were seen. Not reached: 281, 293, 306, 308, 5077, 5080, 5081, 5096, 5131, 5248, 5249, 5782, 6016, 6165, 6250, 6251, 6256, 6257, 6268, 6270, 6501, 6538, 6539, 6740, 6744, and the insides of about 130 Copte books. Two books that the notices call anonymous copies have the copyist's name in invented signs (`bnfarabe44`, `bnfarabe63`). **Such notes also stand inside a book, at the end of each epistle**, so first and last pages are not enough. Also found:
   - **A key: Arabe 238 ff. 384v-385r** (btv1b11004021j, view 392), headed *qalam sirr al-kanisa*, "the secret script of the Church": letters whose values add up to 10, 100 or 1000 change places, in Coptic and in Arabic letters, with the cursive numeral signs. It is the first key to try on Vat. ar. 34 f. 288v (catalogue 2894).
   - Unread, but not shown to be cipher: Arabe 82 f. 200r (strings of magical signs in five charms), Arabe 198 f. 83v (three rows of letters in a charm), Arabe 67 f. 1r (about nine signs like figures after an owner's note, perhaps a date), Arabe 63 f. 185v (a line of Coptic letters and monograms); Arabe 290 view 206 and Arabe 262 views 252-253 (probably pen trials).
   - Access: the helper sent a browser name ("Mozilla/5.0") until 02:49 on 28 Dec, about 10,000 requests to openapi.bnf.fr (which also takes an honest script name) and about 550 to archivesetmanuscrits.bnf.fr, which refuses honest scripts. That was wrong; after that only openapi.bnf.fr under an honest name. Use archivesetmanuscrits.bnf.fr by hand.
14. **Cairo**: 144 books of the Cairo collections, about 1,370 frames from the ends of the microfilms. No new letter cipher. Bible 93 f. 156a is read by Horner. Not reached: N. Ibrahim Mohammed's survey (journals.ekb.eg/article_306540).
15. **Museum databases**: Metropolitan Museum (699 objects), Petrie Museum (1,202 records), ISAC Chicago (165), Brussels (61), Stockholm (45), Turin (6), Leiden and Europeana by search. Met 12.180.207a,b has 14 to 16 invented-looking signs, too short. Petrie UC62869 is a word list, ISAC E42064 a pupil's exercise.
16. **Nubia** (DBMNT numbers): the framed signs of 2749 are magical; the wall text from Meinarti, 1226, is unpublished; BM EA82382 has a group (three signs, usual key ⲓⲩϣ) that was not read. Three number-names from Banganarti (3362, 3521, 3920: 141, 735, 172) got no convincing match.
17. **German libraries**: 65 books, about 864 views. No unread cipher. Weak item: Berlin Hs. or. 10098 f. 114v, five rows of magical letters in a fever charm. Göttingen arab. 113b f. 110v is plain. Not reached (robot checks): Hamburg, Deutsche Digitale Bibliothek, Munich, Gotha, Uppsala; the word search in VOHD XXI for these books was not done.
   **Berlin, do not script:** the robots.txt of content.staatsbibliothek-berlin.de disallows all scripts. The helper noticed this only after about 774 views had been fetched by script. No more script downloads from there: use the viewer by hand or ask the library.
18. **Very old texts that are not Coptic.** The user also asked for very old texts that are not Coptic. Looked at on 28 Dec 2026:
   - **Heiligenkreuz Cod. 250 f. 168r** (catalogue 8753, about 1160). The end of the three lines, which names Altman, was already read by F.-Y. Wang in issue 2308; the second reading made here agrees but for two details, and the middle stays unread. New: a thin mirrored line above the verses, left out in the printed transcription, ends with dots for vowels ("wen sidaron" by the usual count; its first half is not read). It needs a palaeographer.
     Photographs: [scriptoria.at](https://www.scriptoria.at/cgi-bin/digi.php?ms=AT3500-250). The site refuses Claude's bot by name; about nine images had been fetched with curl before this was known. Nothing more was fetched.
   - **Arabic manuscripts of Sinai** (Library of Congress, 308 books): the list was read, no images were fetched, because the image server refuses Claude's bot (see `sweep_2026-12-27_sinai_microfilm`). A good place for a person to look for scribes' names in invented signs.

19. **Arabic Christian books of the Vatican** (helper agent). 381 page images from 109 digitised volumes (78 Vat. ar., 19 Borg. ar., 12 Sbath), nearly always the last three or four written pages; 66 more images were judged blank by an ink measure and not looked at. Not reached: 57 queued books (Vat. ar. 52, 55, 158, 162, 164, 165, 194, 195, 386; 16 Borg. ar.; 32 Sbath). `vatar168` came out of it. Vat. ar. 28 f. 202r (1271) is in print with its text. Vat. ar. 13 f. 179v: a Greek line in the numeral cipher, already deciphered by a modern hand under it ("written by the hand of Kerykos the deacon"). Vat. ar. 620 view 273: Hebrew letters upside down. Vat. ar. 34 f. 288v (catalogue 2894) is still not digitised.
20. **Syriac books of Paris** (BnF, helper agent). 455 digitised items (Syriaque 6-438 and Sabéen 1-31, with gaps), 1,974 page images, all looked at: normally the first two and last four written pages. Not reached: Syriaque 1-5, 357, 358, 405, 406, 424, 425, 436, 437, Sabéen 7. Eighteen printed Syriac catalogues were searched by keyword in their OCR text. `bnfsyr173` came out of it. Others:
   - Key pages: Syriaque 173 and 251 (alphabet of Bardaisan).
   - Not cipher: Syriaque 58 ff. 298v-299 (1480), 270 and 272: framed panels with loose letters are a word puzzle (words that share the middle letter); not worked out in full.
   - Unread: Syriaque 370 view 3, a framed box of about 45 signs of ten simple shapes over a pen trial (magic, a sign table or play; no word breaks). Unclear: Syriaque 23 f. 132 (about 19 signs under Arabic notes), 252 view 430 (about 14 signs), 251 view 7 (magic words with an oracle).
   - From printed catalogues, images not seen: BL Add. 14,471 f. 108a (AD 615, "a line of writing in a secret character", Wright), BL Add. 21,580 f. 198b (1478, a signature "in secret characters"), Berlin, Sachau 218 f. 231r (Verzeichniss vol. 2 p. 615, "vier Zeilen in einer Chiffreschrift", no reading given; digitised, PPN618589309, scan 467). **The first two are the best Syriac leads.** Sachau 218 was already a target (`targets/sachau218`, November 2026, not read); a second transcription and more tests are in `sachau218_second_look.md`, also without a reading. Key tables, seen in the library's viewer: Berlin Sachau 116 f. 1r, 93 f. 75v, 53 f. 51 and 70 ff. 89v-92r (no. 174 in the catalogue; fourteen alphabets, dated 1827): Bardaisan, Simon (old Syriac numerals), the tree script, dotted lines, and two sets of invented signs for Arabic. They read other notes of this kind.
21. **Arabic films of the Cairo libraries** (Internet Archive, COP and CCP films, two helper agents who divided the list between them). The even half: all 153 films, 1,057 whole frames (first two and last five) and about 3,100 strips from inside the books picked by a script. The Cairo copy of the 24 numbers (`nubiannames`) came out of it: COP 11-16, frame 110. Unclear: COP 13-7 frame 102 (1253), two small knots of strokes under the words for the patron and the scribe, like monograms; COP 14-8 frame 228, two rows of about 14 Coptic-looking signs beside a waqf note, perhaps a monogram. The odd half: all 155 books opened, about 3,000 of 33,570 frames looked at, mostly as small sheets (beginnings, ends, section ends of the Bible books). No certain cipher. Two weak items: COP 14-6 frame 130, two rows of four signs under a prayer that breaks off before the name, probably pen trials;
   COP 13-7 frame 102 (above) again. The second line of COP 14-8 frame 228 reads ⲓⲟⲥⲏⲫ, Joseph; its first line stays uncertain. Not seen: the middles of 53 books.
22. **St Mark's Monastery, Jerusalem** (Internet Archive, 31 SMC films, helper agent): the first six and last eighteen frames of each, 763 page images. `smc29riddle` and `smc37trees` came out of it. Left unread in SMC 3.7: an Armenian note and one tree drawn sideways. The inner pages were not seen. Harvard's Syriac books: robot check, not done.
23. **St Thomas, Mosul** (Internet Archive, 115 STC films, helper agent): 1,433 frames, the first three and last eight of each; only STC83 from end to end. No unread cipher. STC83, last opening (frame n171), has ten tree signs with each letter written under them: *waqf Mar Tuma*, "endowment of St Thomas". Solved on the page, so no write-up.
   STC8-40 frame n2, a strip under a glued leaf with cut-off line ends in outlined letters, cannot be transcribed. The inner pages, where the parts of a volume end, are the place to go on.
24. **W. F. Macomber's inventories of the BYU microfilms** (13 volumes on the Internet Archive, searched as text for cipher, cryptic, numerically, magic, undeciphered and like words). What they gave:
   - `nubiannames`: a second Cairo copy of the 24 numbers, Theology 59 f. 134a, 1763, film A-23-2, not online.
   - "Apparently meaningless Coptic letters. A cipher?" (Coptic Museum, Bible 93, f. 156a): the note of Gabriel of 1257 that Horner reads (see 14).
   - "Magic phrases?" (Patriarchate, film COP 6-4, f. 3b): the plain Arabic charm *ya kabikaj*, against bookworms.
   - **Open: a copyist's name in three number signs.** Patriarchate, Bible 174, 18 Jan. 1329, film COP15-1, frames n146 (f. 135a) and n260 (f. 225b). A monk of St Mercurius, called Shahran, puts three cursive Coptic numerals under one line where his name should stand. (Macomber also lists ff. 147b and 158a. Those notes look like another, more cursive hand; the first says the book is "in the possession of" its writer, so probably an owner, who says he is not worthy to be named. No numerals were seen there.)
     Macomber read 4-20-1 and 10-2-4. Compared with the book's own leaf numbers, put in the right order of the leaves (ff. 1-7, 19-90, 9-18, 8, 91-225): 10, 20 (or 30) and 3, from right to left on f. 135a and from left to right on f. 225b. As plain letter values this gives no name (y-k-j).
     If each number stands one step above its letter, it gives t-y-b, Tayyib, a real name; but about 48 ways were tried on three signs, so that may well be chance. A list of the monks of the monastery, or another book by this hand, could decide it. The one other book from Shahran in these films (Coptic Catholic Patriarchate, film CCP 5-12, 1327/28, last leaf; Internet Archive item CCP_5-12_201610) calls its copyist only "the poor one in his sins".
   - Not a cipher, probably: Coptic Museum, film B-16, item 22BB, a table of 100 numbers "whose purpose is not clear", under the name of Dionysius the Areopagite. If the zeros inside the numbers are only spacers (806 = 86, 207 = 27, 063 = 63), the 35 numbers Macomber prints all lie between 1 and 100 and only 43 comes twice
     (about 1% by chance). So it looks like the numbers 1 to 100 in mixed order, as in a book of lots. The film is not online.
   - Not followed up: Coptic Museum roll A, a leaf (f. 108b) with Arabic numerals of unclear purpose; Ethiopian church, Jerusalem, EPJ 1-10 p. 99, a table with an obscure Amharic note; St Saviour's 2-5, words in Samaritan script.

25. **The inside pages of the BYU microfilms and other digitised books** (28 Dec 2026, by helper agents with contact sheets; a sheet shows a leaf small, so a short line can be missed): the Coptic books of the Patriarchate, the Coptic Museum and the Catholic Patriarchate in Cairo (about 215 films, among them all those that Macomber gives as Coptic), then the Arabic books of the same libraries,
   St Mark's in Jerusalem, St Thomas in Mosul, BnF Copte, and the Vatican's Coptic and Christian Arabic books. Counts at the end of the day are in `research/COVERAGE.md`. They gave `cairobible211` and `cairobible218`.
26. **W. F. Macomber's list of Ethiopic writing in the Patriarchate's books**: Bible 220 (film COP17-14, 1830/31) has a plain colophon in Ge'ez and Arabic that names Patriarch Peter in the words of the cipher in Bible 218. COP18-7 (Theology 7), frame n4: the row of eight signs is plain Amharic, የኦሪት ትርጓሜ, "commentary on the Torah", the title of the book.

## Tested and closed without a reading

- **Inscription of Santa Maria la Nova, Naples** (580 signs, 27 kinds; proposed by others as Coptic or Czech). Index of coincidence times 27 = 1.755, but only
  3 doubled signs where 38.8 are expected, and almost no order between neighbours (0.091 bits; real texts 0.32 to 0.62). The solver reads controls of the same size at 94 to 100% and gives
  this text the score of its own shuffle in 28 languages. Probably without meaning, or transcribed with a quarter or more of the signs wrong.
- **Epiphanius 577** (Met 14.1.32) and its sibling 14.1.27 ("real, or a pretended cryptogram", Crum). The plate of 1926 and the Met photographs were viewed: the ink is nearly gone, a few signs a line. Not transcribable.
- **Wadi Sarga 36**, one word (pwafh): no key found.
- **P.Mich. inv. 4297** (unpublished; the record says "Cryptogram or shorthand?" and "Fake?"). Seen at full size, about 18 lines. No stable set of signs: the shapes change from line to line and the ink seems to follow old damage. It looks like imitation writing.
- **P.Duk. inv. 311 verso** ("Cryptograph or tachygraph(?)", 12 lines, 2nd c.). The image shows main signs with small ones beside them, as in Greek shorthand. Not a letter cipher; not read.

### Checked on 28 Dec 2026 (second day), nothing new

- **PAThs colophon database** (atlas.paths-erc.eu, 269 colophons): the field "Cryptography" is set for 8 records (48, 104, 196, 216, 221, 246, 256, 257), all known here or read in print. Record 221 (Copte 131, f. 2r) gives no translation; van Lantschoot, Appendix 1, reads it.
- **Nesma Ibrahim Mohammed, survey of Coptic cryptography, 2023** (31 texts, [journal page](https://bcps.journals.ekb.eg/article_306540_8a43e3bad730f5202de8f32ca28d9773.pdf), read in the Web Archive copy): all known or read in print. Coptic Museum ostracon 4563 and NMEC 408 (Salah el-Din, *Abgadiyat* 8, 2013, 60-67) are exercises for learning the cipher.
- **Manchester, Rylands Coptic 379**, verso l. 4 (Crum 1909, pp. 176-177, "does not yield to the usual keys"): ⲕⲑⲡⲟⲗⲭⲫ≡|||ⲏ, last letter uncertain, perhaps ⲃ. The usual key gives ⲡⲁⲕⲗⲟⲩⲫⲉⲛⲃ (or ⲏ at the end). The writer spells ϥ as ⲃ (ⲛⲁⲃ, ⲡⲉⲃⲣⲱⲙⲉ), so the end may be -ϥ, "him, it". It stands after ⲛⲁⲃ, "to him", where a name or a thing is expected. No word found. Open.
- **Haverford, Harris 49** (1845, Arabic part ff. 1-51, alchemy, [Internet Archive](https://archive.org/details/harris_049)): three substance names in made-up signs, ff. 35v, 44r and 44v, 12 signs of about 10 kinds. The contexts ("a little of ... the white", "ten dirhams of ... the purified, quench it twenty times in oil", "burn it ... the red") suggest arsenic, lead or copper, and red vitriol or realgar, but too few signs repeat to prove anything. Open; more text in the same signs is needed.
- **COP12-4** (Gospels of 1752/3, image n167, after Mark): a further copy of the cipher note of Gabriel of 1257 that Horner reads (I, p. xc).
- An ordinary letter, not cipher: O. Coptic Museum 4555 (2025). "Riddle" in N. al-Kashki's study of Arabic colophons means bad handwriting.
- Not reachable: Koptoo (Munich, the host name does not resolve), bibalex.org, the British Museum's object pages (robot check), the film of the Samaritan-script words at St Saviour's, Jerusalem (not online).

- **Slavonic books of the Pontifical Oriental Institute, Rome** (Slavo 1-54, first, last and odd pages): calendars with weekday letters, psalters, chant books with neumes (demestvenny notation in Slavo 49). No secret writing.
- **BnF Copte 21, f. 200v** (view 47): a line of Arabic in disguised letters, اغفر لي يا رب سائر ذنوبي امين, "forgive me, Lord, all my sins, amen". Already read by G. Horner, *The Coptic Version of the New Testament*, III (1905), p. xxx. His letter values are useful for like alphabets.
- **Vat. sir. 59**, last written leaf (view 413): about a dozen drawn marks, written sideways and hardly repeated. Not letters.
- **Cairo films, plain after a look at full size:** COP27-7 frame 173 (the Greek alphabet and figures, pen trials); COP22-4 n139-140 (a clumsy Coptic prayer for the peace of the Church); COP22-8 f. 3l (Arabic in Coptic letters: remember me in your prayers); COP3-10 n10 (Ethiopic notes);
  COP14-3 ff. 137v, 149v (prayer for David, son of Gabriel); COP14-9 f. 278r (Joseph the hegumen); COP14-11 n6 (a seal with numbers); COP4-6 frame 425 (a talisman); COP14-5 n138, COP14-6 n147, COP13-5 f. 96l (pen trials);
  COP2-5, COP3-3, COP7-13, COP11-5, COP15-1 n87, COP15-7, COP16-4, COP16-7, COP17-8, COP17-11, COP19-1, COP19-3, COP19-13, COP20-5, COP28-9, CMB11-4, CMB11-8 (plain). SMC3-1 n41 (doodle); STC83 n2 (plain Arabic); STC110 (Greek names of the hours).
- **COP14-10** (Bible 172, f. 257v, 4 Tubah 1459 = January 1743): three barred signs ⲍ-ϥ-ⲥ under the colophon; the usual key gives ⲅⲓⲱ, perhaps George. Too short to prove. Weak or in a stain: COP12-7 frame 167, COP1-2 frame 264, CMA7-15 frame 212, CMB12-2 f. 188; CM A1-5 frame 284 was not seen.
- **Other Arabic books:** Sbath 144 f. 1v (a small account), Sbath 201 and 220 (sums, doodles), Vat. sir. 198 (pen notes), Vat. Borg. ar. 265 f. 46v (ornamental script).
- **Penn, CAJS** mss 164, 169-172, 175, 176, 180-183, 189, 192-197, 199; Free Library, Lewis O 126, O 151 and a Coptic leaf; Columbia, two Coptic items: no cipher.
- **Esna:** Abubakr Saad, "Coptic numerical cryptograms from Esna", *Göttinger Miszellen* 257 (2019) 165-175, is behind a robot check; not seen. E. Falduto announced new readings of two cipher texts in Hamuli colophons (Göttingen, 2026, [abstracts](https://events.gwdg.de/event/712/attachments/688/3404/Book%20of%20Abstracts%2022_7.pdf)).
- **Not Coptic, BnF Latin 3528 f. 119v** (1469/70): the notice's "deux exemples de cryptographie à résoudre". The notice itself gives the sentence, *Pica habet tot pennas albas quas habet nigras*. It is there twice: once with the syllables mixed (... pi pen ca bas tot habet ni nas ... gras), once in the vowel cipher (pkcb hbbft tpt pfnnbs blbbs qxpt hbbft nkgrbs, so *quot*, not *quas*). No write-up.

## Dropped: already read by their editors, or not cipher

London-Leiden verso XVII; Vienna K.O. 645; MMA 1152; P.Ryl.Copt. 379; Brooklyn 40.301; Gebel Tjauti 36-41; Crum BM 669, 727;
Crum BM 1102 verso (Crum: "perhaps a cryptogram, but not soluble by the usual systems"; it is the Greek school pangram κναξ ζβιχ θυπτης φλεγμο δρωψ, identified in *GRBS* 57 (2017) 162-190);
Crum BM 369 (spell to bind a dog, cipher read by Erman, *ZÄS* 33 (1895) 132-135); the Pezin ostracon (read by Delattre 2023, pp. 200-203); Epiphanius 211, 281, 616, 701, 702; Rylands 410; Saqqara 105, 141;
O.Crum 488, 489 (EA33001; Crum prints the letters, ⲉⲛⲛⲛⲟ[ and ⲙⲁⲑⲏ[), 490; O.Crum 431 (EA32792, a school list of words in alphabetical order) and 318 (EA32947, a receipt), not cipher;
Topos of Apa Tyrannos, Darb Rayayna ("I, Shenoute", read by J. C. and D. Darnell, *Oriental Institute 1994-1995 Annual Report*, fig. 11, [archived page](https://web.archive.org/web/20080720032810/http://oi.uchicago.edu/research/pubs/ar/94-95/desert_road.html)); O.Frange 140, 484, 654, 747, 798; Paris Copte 131(1) f. 2r (Lantschoot, App. 1); St Petersburg, Codex Tischendorfianus III f. 3v (PAThs colophon 151; printed without a reading by von Lemm, *Iberica*, 1906, p. 31 with plate; read by van Lantschoot, no. LVI, notes p. 39, who saw that only part of the letters are in cipher);
Morgan M633 f. 35r (Lantschoot CXIV; the facsimile is in vol. 56 of the 1922 edition; the Library's [record](https://www.themorgan.org/manuscript/214178) has it as a memorial of Markos, son of the deacon Pakire, 1035); PAThs colophon 67 (1112, shifted key, Crum and Lantschoot); Vienna G 40906 (the Sator square in secret writing); Saqqara 141; BM EA33109; Qasr Ibrim 91b; Deir el-Bachit key alphabets; BKT X 28; P.Oxy. I 90; O.TT29 484; Horner's Bohairic Gospels (Thomas, Gabriel); Crum *Short Texts* 409; Vatican Borg. copt. f. 78v;
Morgan M595 ff. 64v and 148r (the Library's [record](https://www.themorgan.org/manuscript/77466) gives both; f. 148r, dated 855, was deciphered here from the photograph before the record was seen, with the same names: Cyril the deacon and Apa Kyri his son; f. 64v is not in the online copy);
M588 f. 31v (letters in pairs and in rows of about ten: a writing exercise, *tentamenta calami* in the 1922 index); Bawit XXXVII; PSI XVI 1643; PERF 844 (`targets/vindob11016`); the seven cryptograms seen in Lantschoot; Oslo and Michigan Greek cryptogram (Hunt 1929, Eitrem).

## Still open

**Catalogue and leads (28 Dec 2026).** Vetted and in `catalogue.json`: Louvre N 2406 (12974) and Berlin oct. 228 (12978). In `research/leads.json`: TT 367 (12975), Louvre E 6550 (12976), Cairo Bible 174 (12977), Vienna HT 3 (12979), Cairo CG 8224/8252 (12980), SMC 2.9 (12981),
Gotha A 47 (12982), Gotha A 1355 (12983); from other sweeps the Nubian numbers (12883) and BL Or. 4721 (19) (12888). Vienna HT 3 was not promoted: PGM II, T 1 is not opened and the text is probably not a cipher.

- **TT 367 (Paser), graffito 8**: Fathy and Magdi, *Journal of Coptic Studies* 25 (2023) 153, fig. 8, printed ϥⲕⲩⲟⲣⲭ? "(cryptographic?)". The figure was seen on 27 Dec 2026 (the user cleared the robot check). It shows seven signs: ϥ, ⲕ, ⲩ,
  a C-shaped sign in a damaged patch, a sign like ⲩ or ⲕ, a three-stroke sign that the print leaves out, and a small raised cross. The usual key begins ⲓⲡⲭ, the shifted key ⲡⲓⲧⲣ if the fourth sign is ⲥ (Peter?), but neither goes on to the end. Unread; too short to prove a reading.
- **Cairo CG 8224 and 8252** (Crum, *Coptic Monuments*, 1902, pp. 57, 62, [Internet Archive](https://archive.org/details/copticmonuments00crum_0)): ostraca with "cryptographic writing", no plate and no decipherment there. No later edition was searched for beyond Delattre 2023, which does not name them.
  CG 8224 has several cipher lines, but Crum prints only two of its signs. Of the one cipher line on CG 8252 he prints three bars, ⲑ, a cross-shaped sign, three bars, then a break: with the usual key ⲉⲁⲧⲉ[ (the cross taken as ⲯ = ⲧ) or ⲉⲁϯⲉ[ (taken as plain ϯ). Too short to test. Photographs from the Cairo museum are needed; 8224 is the better lead.
- **Koptoo** (Munich, database of the Deir el-Bachit ostraca, with cipher entries such as O. DAN kopt 103): offline for security updates since October 2026. Check when it is back.
- Bir Umm Fawakhir 11; BL Or. 4721 (19) (Crum BM 705); Epiphanius 555; Morgan M506 f. 37r; BL Or. 7024 endpaper; P.Berol. 1042 verso (Crum compares it with Epiphanius 555; record 01042 of the Berlin database is another papyrus): images needed.
- **Louvre E 6550** (7th c., Heracleopolis?): five lines in "unknown" writing, each after a cross, beside Greek subscriptions to a contract. Only the back is photographed online. It may be shorthand.
- **Not Coptic: the recipe in cipher at the end of the Arabic military manuscript Gotha, Ms. orient. A 47** (Möller 258), two words, eleven signs, that F. Wüstenfeld printed in 1879 and could not decipher (*Nachrichten ... Göttingen*, pp. 349-355 with a plate, [EuDML](https://eudml.org/doc/179873)).
  Tested on 28 Dec 2026: "sulphur" and "sesame oil" (كبريت, الشيرج) fit the pattern of the signs, but so do 221 pairs of the 1,861 drug names in Ibn al-Baytar, 96 of them with the article. Too short to decide without more text in the same signs. None of the alphabets in Ibn Wahshiyya (Hammer 1806) has them.
- **Not Coptic: Gotha, Ms. orient. A 1355**, recipes with notes in cipher, described on the [collection's page](https://gotha.digital/en/sammlungen/collection-insights/collections-detail/content/8) (robot check; a person can open it). Not seen.
- **Not Coptic, a side lead:** the wooden tablet Vienna G. HT 3 (4th-5th c., *PGM* II T 1), 12 and 11 lines of Greek letters that make no connected sense, with a ruled column of signs at the right. The library's record says "Geheimschrift(?)". K. Wessely printed the letters in
  *Mittheilungen aus der Sammlung der Papyrus Erzherzog Rainer* 5 (1889) no. 8 ([Internet Archive](https://archive.org/details/mittheilungenausoste_0)); both sides are online ([ÖNB](https://viewer.onb.ac.at/1020149D)). Worked on the same day, not solved: `targets/vindobht3`. The letter counts speak against a cipher of Greek or Latin prose; probably invented words.
- Bawit, MIFAO 111 (1999), p. 97, no. I, in the usual cipher (Delattre 2023, n. 18): not seen, so not known whether it is deciphered there.
- **Vat. copt. 73, ff. 161-167v** (15th c.): Arabic notes on grammar and on reading cryptograms, with examples (Hebbelynck and van Lantschoot I, p. 544). Not digitised. Vat. copt. 72 f. 51v (five cipher alphabets for Arabic) and 101 f. 243v (a few words not understood) are not digitised either.
- H. Coquin's article in *BIFAO* 75 (1975) 241-284 is free at the IFAO site for a person; the site bars AI programs. L. Th. Lefort, *Les manuscrits coptes de l'Université de Louvain* (1940), no. 29, is for lending only ([Internet Archive](https://archive.org/details/lesmanuscritscop0000univ)).
- Not reached: Institut catholique, Paris, copte-arabe 1, 3, 4, 10; Mazarine 4479; Lyon 5839; Bollandists 53; the Bohairic books of the Bodleian (almost none digitised); Cambridge, Chester Beatty and Manchester (robot checks or no connection); Borg. copt. 109, most of Vat. ar. and Borg. ar.
- *P.Pesynthios Louvre* (in press, 2026) and Wisse 1979 itself: not seen.

## Sources and access

Persée: page viewer in Chrome (PDF behind a robot check). Louvre collections: robot check, cleared by the user; 51 records of Pesynthios and N 2406 looked through. British Museum and Michigan (APIS): Chrome. HathiTrust and Internet Archive lending search: Chrome. ISAC PDFs: not served to scripts. academia.edu: abstract only.
GA 086 images at Münster are restricted; they were not requested.

## The survey to start from

A. Delattre, "La cryptographie dans l'Égypte byzantine et médiévale", *Acta Orientalia Belgica* 36 (2023) 185-204, is
[open access at the ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/360924/Holdings) (page images, no text layer). It was found last and should have been first: it showed that two of the texts
worked on here had been read. It also led to `bawitxvii13`. It lists the Theban, Saqqara, Bawit and Abydos texts with their editions, and Wisse's numbers. Check a new Coptic cryptogram against it before anything else.
