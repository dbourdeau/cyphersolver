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

## Tested and closed without a reading

- **Inscription of Santa Maria la Nova, Naples** (580 signs, 27 kinds; proposed by others as Coptic or Czech). Index of coincidence times 27 = 1.755, but only
  3 doubled signs where 38.8 are expected, and almost no order between neighbours (0.091 bits; real texts 0.32 to 0.62). The solver reads controls of the same size at 94 to 100% and gives
  this text the score of its own shuffle in 28 languages. Probably without meaning, or transcribed with a quarter or more of the signs wrong.
- **Number cryptograms of the Nubian "wonderful names"** (BL Or. 7029; Qasr Ibrim tomb 91g; Dongola vault, Lajtar and van der Vliet 2017 pp. 72-74): 866 Adonai, 845 Eloi, 1013 Sabaoth, 456 Messias,
  689 Michael, 154 Gabriel, 640 Raphael, 1078 Ourouel; 721 fits Loukas. The others (728, 2439, 1235, 1007, 641, 523, 1722, 484, 1797, 432, 480, 1031, 412, 555, 1870) stay open: a sum has too many solutions without a list of names.
- **Epiphanius 577** (Met 14.1.32) and its sibling 14.1.27 ("real, or a pretended cryptogram", Crum). The plate of 1926 and the Met photographs were viewed: the ink is nearly gone, a few signs a line. Not transcribable.
- **Wadi Sarga 36**, one word (pwafh): no key found.
- **P.Mich. inv. 4297** (unpublished; the record says "Cryptogram or shorthand?" and "Fake?"). Seen at full size, about 18 lines. No stable set of signs: the shapes change from line to line and the ink seems to follow old damage. It looks like imitation writing.
- **P.Duk. inv. 311 verso** ("Cryptograph or tachygraph(?)", 12 lines, 2nd c.). The image shows main signs with small ones beside them, as in Greek shorthand. Not a letter cipher; not read.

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

- **TT 367 (Paser), graffito 8**: Fathy and Magdi, *Journal of Coptic Studies* 25 (2023) 153, fig. 8, printed ϥⲕⲩⲟⲣⲭ? "(cryptographic?)". The figure was seen on 27 Dec 2026 (the user cleared the robot check). It shows seven signs: ϥ, ⲕ, ⲩ,
  a C-shaped sign in a damaged patch, a sign like ⲩ or ⲕ, a three-stroke sign that the print leaves out, and a small raised cross. The usual key begins ⲓⲡⲭ, the shifted key ⲡⲓⲧⲣ if the fourth sign is ⲥ (Peter?), but neither goes on to the end. Unread; too short to prove a reading.
- **Cairo CG 8224 and 8252** (Crum, *Coptic Monuments*, 1902, pp. 57, 62, [Internet Archive](https://archive.org/details/copticmonuments00crum_0)): ostraca with "cryptographic writing", no plate and no decipherment there. No later edition was searched for beyond Delattre 2023, which does not name them.
  CG 8224 has several cipher lines, but Crum prints only two of its signs. Of the one cipher line on CG 8252 he prints three bars, ⲑ, a cross-shaped sign, three bars, then a break: with the usual key ⲉⲁⲧⲉ[ (the cross taken as ⲯ = ⲧ) or ⲉⲁϯⲉ[ (taken as plain ϯ). Too short to test. Photographs from the Cairo museum are needed; 8224 is the better lead.
- **Koptoo** (Munich, database of the Deir el-Bachit ostraca, with cipher entries such as O. DAN kopt 103): offline for security updates since October 2026. Check when it is back.
- Bir Umm Fawakhir 11; BL Or. 4721 (19) (Crum BM 705); Epiphanius 555; Morgan M506 f. 37r; BL Or. 7024 endpaper; P.Berol. 1042 verso (Crum compares it with Epiphanius 555; record 01042 of the Berlin database is another papyrus): images needed.
- **Louvre E 6550** (7th c., Heracleopolis?): five lines in "unknown" writing, each after a cross, beside Greek subscriptions to a contract. Only the back is photographed online. It may be shorthand.
- **Not Coptic, a side lead:** the Arabic military manuscript Gotha 258 ends with a recipe in a second cipher, about 15 signs, that F. Wüstenfeld printed in 1879 and could not decipher (*Nachrichten ... Göttingen*, pp. 349-355 with a plate, [EuDML](https://eudml.org/doc/179873)). Later literature not searched.
- **Not Coptic, a side lead:** the wooden tablet Vienna G. HT 3 (4th-5th c., *PGM* II T 1), 12 and 11 lines of Greek letters that make no connected sense, with a ruled column of signs at the right. The library's record says "Geheimschrift(?)". K. Wessely printed the letters in
  *Mittheilungen aus der Sammlung der Papyrus Erzherzog Rainer* 5 (1889) no. 8 ([Internet Archive](https://archive.org/details/mittheilungenausoste_0)); both sides are online ([ÖNB](https://viewer.onb.ac.at/1020149D)). Worked on the same day, not solved: `targets/vindobht3`. The letter counts speak against a cipher of Greek or Latin prose; probably invented words.
- Bawit, MIFAO 111 (1999), p. 97, no. I, in the usual cipher (Delattre 2023, n. 18): not seen, so not known whether it is deciphered there.
- **Vat. copt. 73, ff. 161-167v** (15th c.): Arabic notes on grammar and on reading cryptograms, with examples (Hebbelynck and van Lantschoot I, p. 544). Not digitised. Vat. copt. 72 f. 51v (five cipher alphabets for Arabic) and 101 f. 243v (a few words not understood) are not digitised either.
- Not reached: Institut catholique, Paris, copte-arabe 1, 3, 4, 10; Mazarine 4479; Lyon 5839; Bollandists 53; the Bohairic books of the Bodleian (almost none digitised); Cambridge, Chester Beatty and Manchester (robot checks or no connection); Borg. copt. 109, most of Vat. ar. and Borg. ar.
- *P.Pesynthios Louvre* (in press, 2026) and Wisse 1979 itself: not seen.

## Sources and access

Persée: page viewer in Chrome (PDF behind a robot check). Louvre collections: robot check, cleared by the user; 51 records of Pesynthios and N 2406 looked through. British Museum and Michigan (APIS): Chrome. HathiTrust and Internet Archive lending search: Chrome. ISAC PDFs: not served to scripts. academia.edu: abstract only.
GA 086 images at Münster are restricted; they were not requested.

## The survey to start from

A. Delattre, "La cryptographie dans l'Égypte byzantine et médiévale", *Acta Orientalia Belgica* 36 (2023) 185-204, is
[open access at the ULB](https://difusion.ulb.ac.be/vufind/Record/ULB-DIPOT:oai:dipot.ulb.ac.be:2013/360924/Holdings) (page images, no text layer). It was found last and should have been first: it showed that two of the texts
worked on here had been read. It also led to `bawitxvii13`. It lists the Theban, Saqqara, Bawit and Abydos texts with their editions, and Wisse's numbers. Check a new Coptic cryptogram against it before anything else.
