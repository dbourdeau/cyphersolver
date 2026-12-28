# Ancient ciphers sweep (2026-12-27)

Lane: writing before about 700 AD that is deliberately disguised (letters, numbers or signs put for others), unread or read in part.
Undeciphered scripts and languages, magic signs without a text, and ordinary shorthand were left out.

**Result (5 rows): a Greek gravestone in Sicily that its editors call senseless, read here, and a group of Babylonian omens written in numbers, unread or partly read (4 rows).**
One more Greek piece, on the Colossus of Memnon, is the best of the doubtful items.

## Finds (`candidates.json`)

### IG XIV 321, Termini Imerese: read here, earlier solution not yet excluded

A small marble plaque, 19 letters: `ΑΠ / ΚΛΞΚΒϘΩ / ΘΖΝΛΩ / ΕΓΕ ϘΒ`. In the ordinary Greek numeral cipher (α and θ, β and η, ι and koppa, κ and π and so on change places) it gives
`ΘΚ / ΠΟΜΠΗΙΣ / ΑΓΝΟΣ / ΕΖΕ ΙΗ`: Θ(εοῖς) Κ(αταχθονίοις). Πομπῆις Ἁγνός ἔζ(ησεν) ἔ(τη) ιη´, "To the gods below. Pompeis Hagnos lived 18 years."

| Check | Result |
|---|---|
| Chance | No exception in 19 letters. None of 200,000 random swap alphabets finds as many Greek words in it (`scripts/perm_test.py`) |
| Is the sign a koppa? | Kaibel (IG XIV) and *Notizie degli Scavi* 1879 p. 20, both from casts, print a koppa in both places. I.Sicily and PHI print Υ; I.Sicily describes it as a lower-case y. No photograph seen: I.Sicily withholds its own |
| Formula in Sicily | ΘΚ at Termini: ISic001152, 001156, 001157. ἔζ(ησεν): ISic001145. ἔ(τη): ISic001307, 002968 |
| Name | Family names in -ις for -ιος before a Greek second name: Πεσκέννις Καλάτιχος (ISic001318), Κοκκῆις Νεικηφόρος (ISic000638), Κορνήλις Ὀνήσιμος (ISic000855), Αὐρῆλις Κλωδιανός (ISic002881). The nominative Πομπῆις itself was not found |
| Date | "4th century" in I.Sicily and PHI, after Brugnone; no reason seen. Most dated ΘΚ stones in I.Sicily are 1st to 3rd century, so it may be older |
| Editors | Kaibel: "interpretari non queo"; line 3 perhaps a name badly copied, line 4 a number of years. I.Sicily: "The text itself makes no sense"; it reports that Brugnone wondered about a dedication "Th. K." and an age at the end, and thought of a mason's exercise |
| Earlier solution | None in I.Sicily, PHI, Kaibel, *Notizie* 1879 and 1880, Gardthausen's cipher chapter (1911) or six web searches |
| Not opened | Brugnone 1974 no. 19 itself, SEG, *Bulletin épigraphique*, Bivona, Manni Piraino, Wisse, Doresse, Menci. A new edition of IG XIV is in progress and may have it |

Written up on 27 Dec 2026: `targets/termini321/`, with both prints read again and a second control.

### Babylonian omens in numbers

| Tablet (British Museum) | What | State |
|---|---|---|
| **BM 30432+** | Astrological omens "with cryptographic use of numbers for signs", and a ruled table of numbers and signs at the foot of the reverse | Unpublished per the Cuneiform Commentaries Project (CCP); no transliteration on eBL; photograph seen |
| BM 92685, BM 92684, BM 41523 | Series of conjunction omens, the condition only in numbers (`3 5 2 1 12 4 30 1`) | Published (Gadd 1967, Hunger 1969); partly read: the planet numbers are known, 5, 1 and 4 30 1 were not found explained |
| BM 54288+54737 | Listed by CCP with this group; the reverse has lines beginning with numerals | Unpublished per CCP; may be plain astronomy |
| BM 40475 | Listed by CCP with this group; mostly ordinary writing, with colophon | Unpublished per CCP; cipher groups not located |

- The help available: BM 30336 (CCP 3.1.u7, edited by Pearce and Jiménez) is a commentary that explains such numbers: 3.20 = king, 27 = Amurru, 10 = death or enemy, 2 = strong, 3.3 = sailor.
- **Not transliterated here.** The photographs are good, but reading Late Babylonian signs from them is beyond what I can do reliably. The rows need a cuneiform reader.
- **Not opened, and could change "unread"**: L. Pearce, *Cuneiform Cryptography* (thesis, Yale 1982), which discusses BM 30432; her article on number-syllabaries (1983); Gadd, JCS 21 (1967); Hunger, AOAT 1 (1969);
  Ossendrijver, *Conceptions of Cyclicity* (2025, open access, but the host refused). What is said of Hunger and Ossendrijver comes from search extracts.
- BM 41523 numerals were read from the photograph only where clear (`7 5 N 1 P 4 30 1`); BM 92684 only for its layout.
- Statistics cannot settle 5, 1 and 4 30 1: they stand in every line, so nothing varies with them.

## Machine tests: what was tested

Greek and Coptic texts were put through the numeral cipher (also with Υ or Ρ read for koppa), atbash, shifts of 1 to 3 and reversed writing, with lines joined and restorations in and out, and scored by a word list and a letter model.
Six random swap alphabets ran beside them; hits no better than theirs were dropped after a look. "Recovered" is the number of real texts (12-24 letters for Greek and Latin) found again after being enciphered.

| Set | Texts tested | Recovered | Real cipher texts found |
|---|---|---|---|
| PHI Greek inscriptions, as released with the Ithaca and Aeneas models (178,551 records) | 159,611 after removing repeats | 493 of 500 | IG XIV 321; Medinet Madi, Memnon 102 and two Theban prayers (all four read, below) |
| Open Greek corpora: ancientgreeklibrary/inscriptions (24 corpora: IG I³, II/III², II/III³, IV², VI, VII², IX, X, XII, XV, Attic Inscriptions Online, Aphrodisias, IOSPE, EDB, EDH Greek and others), I.Sicily, IIP, US Epigraphy | about 32,000 | 472-491 of 500 | IG XIV 321; reversed curse tablets in IG II/III³ 8,1 (read) |
| papyri.info, DDbDP and DCLP editions | 62,054 | in the same run | O.Frange 140 (printed with its solution) |
| Latin inscriptions of the Aeneas release (EDH, EDR, EDCS; 180,205 records): shifts of 1 to 4, atbash, reversed, next letter for vowels | 179,114 | 480 of 500 | none; the hits are abbreviations, dates and letter rows |
| Hebrew and Aramaic of IIP: atbash, albam, shifts, reversed | 663 of 970 | 628 of 663 | none |
| Anagrams of five formula words (`anagram_scan.py`), PHI set | texts up to 400 letters | no control | the Memnon graffito PHI 228018 (Doubtful) |
| The 130 PHI texts of 15 to 250 letters that look least like Greek (`least_greek_list.py`), read by eye | 130 of 1,557 listed | - | the same cipher pieces; the rest are alphabets, magic words, other languages and bad copies |

Limits: only these simple systems were tried. Pieces shorter than about 10 letters, or damaged, can be missed. The PHI release has no apparatus, so it does not say whether an editor solved a text.

## Searched by word or by eye

| Area | Route | Outcome |
|---|---|---|
| Cuneiform | CDLI transliterations (135,254 texts, runs of bare numbers); ORACC cams-gkab, ccpo, blms, hbtin, glass, dcclt (words for cipher; number runs in the first four); eBL records and 6 photographs; web searches on cryptic colophons and names | The group above. The rest are tables, areas, dates. NBC 6197 (reversed writing) is read |
| Egyptian enigmatic writing | Porter and Moss vols. 1-7 and New Kingdom stelae of vol. 8; digital Topographical Bibliography (18 records for "cryptogr", "enigmat"); Klotz, ENiM 16; Diego Espinel on TT 11 | Each text named has a published reading, or is only listed without a drawing: a Saqqara fragment (Gunn, Notebook 6 no. 6), ram-sphinx sides at Karnak (Lacau's papers), the Tiberius gate at Medamud |
| Papyri and ostraca | papyri.info data of 26 Dec 2026: HGV, APIS and DCLP in full for words for cipher; DDbDP (67,981 files) for a shorter list | Items below |
| Magical papyri | Kyprianos database: all 17 manuscripts with cipher writing | Read, except Berlin P. 3289 (Doubtful) |
| Curse tablets | TheDefix (15,228 pieces); Audollent 1904; Wünsch 1897; RIB Online (130 Bath tablets, 11 full-text searches) | Reversed Attic tablets are read (Curbera) |
| Editors' remarks ("sine sensu", "non intellego", "cryptogr") | EDH (79,206 records), I.Sicily, IIP, US Epigraphy; OCR of IG XIV, CIG I-III, IGRR I, Latyshev, Kaibel's *Epigrammata*, Lefebvre, Letronne, Milne, *Sammelbuch* I-II, *Studia Pontica* III, IGLS I | IG XIV: about 90 places, only 321 fits a cipher |
| Coptic in print | *Epiphanius* I-II, Quibell's *Saqqara* 1906-10, Crum's *Coptic Ostraca* and *Short Texts*, Medinet Habu ostraca, Bawit | P.Mon.Epiph. 577 and 555 are in `sweep_2026-12-27_unread_in_print`. Bawit XXXVII is read by Clédat |
| Hebrew, Aramaic, Syriac | Web search, existing leads 3852 and 3864-3889 | Nothing new |

## Doubtful, not made rows

- **Colossus of Memnon, PHI 228018** (Roman period; probably Bernand 1960 no. 97, going by the PHI order): `ΡΠΑΜΣΟΚΗΝΥΜΚΠΚΥΑΝΘΚΩΗΩ`, 22 letters. The first ten are exactly the letters of ΠΡΟΣΚΥΝΗΜΑ, "act of worship",
  the word that opens many graffiti there, and the nearby no. 102 also hides a word as an anagram. The last twelve should hold a name and are unread; twelve letters allow too many answers. Not a row because Bernand's note was not seen and may explain it. **Best lead after IG XIV 321.**
- **Berlin P. 3289** (Coptic; Kyprianos M193; Beltz, AfP 29, 1983, p. 60): lines 1-3 "Cipher (?)". No image found. Also in `sweep_2026-12-27_unread_in_print`.
- **Klysma (Suez), SB I 645**: five lines known from Granger's copy of 1730, printed without explanation. No system tested reads it. `κερεπ` begins three pieces, so it may be a miscopied prayer with Κύριε.
- **Medinet Madi ostraca** with words in cipher (Menchetti, EVO 28, 2005, 237-243): not opened.
- **Added on 28 Dec 2026, Latin inscriptions:** two short groups from Byzantine Numidia, `XIPTDV / ABTNEV` (EDH HD015235 and HD011793; a stamp from Henchir El-Abiod, BCTH 1909, pp. 62-67): shifts, reversals and anagrams give nothing better than chance; open.
  Montilla, Baetica (EDH HD030305, CIL II²/5, 568), `MCXXXII / HERECRYX / MVLYSXIM / PRHERMRY / NVSKHHERGA / PAGESYAEKHHGM`: not solved, may be a bad copy. Weaker: CIL VIII 8415, EDCS-17700899, AE 1951, 11.
- **Gold ring from Limia, Galicia** (CIL II Suppl. 1892, p. 1025, no. III; Fita, BRAH 58, 1911, 404-407, [article](https://www.cervantesvirtual.com/research/lpidas-romanas-de-mosteiro-de-riveira-feligresa-de-ginzo-de-limia-en-la-provincia-de-orense-0/01b03396-82b2-11df-acc7-002185ce6064.pdf)): `ΒΗΩΕΚΟΕΝΒΙΟΔΜ / ΧΟΜΟΚΜΕΝ·ΡΔΕΟΜ`, unread, open.
  The gold ring from Astorga (Fita, BRAH 42, 1903, 144-153) is a magic chant of vowels, not a cipher.
- **Copper Scroll (3Q15)**: seven groups of Greek letters, about 15 in all, unexplained; too short to test.
- **Mainz tablets DTM 14, 28, 29**: unread groups. As written they score above shuffled letters (-2.93 against -3.40) and below real Latin (-2.17); shifted and atbash are worse (`scripts/mainz_tablets_test.py`). Garbled Latin rather than a cipher.
- **O.Mich. III 1102** (inv. 9372, 3rd-2nd century BC): 3 lines Demotic and 2 lines perhaps Greek, "Cryptogram(?)" in the catalogue. The image host refused, so it was not seen. Short.
- Fathy and Magdi, p. 153 no. 7 (Coptic graffito, CIEN 11 no. 27): "may be cryptographic"; short, not seen.
- BKT 10, 28 (P. Berlin 18024, 6th century): "cryptogram, perhaps isopsephism". Printed text is `χμγ ἐλέου βιβλίου` and nine pairs, only κ α, τ β, θ α. Too little text.
- PSI 16 1629 verso, two undeciphered lines: not seen.

## Excluded

- **Medinet Madi, PHI 216102** (temple A, act of worship by one Tkes) and **Memnon 102 = PHI 228023** (Lucius for his wife Apollonarion): in the numeral cipher, read in print (Menci 2010, seen in search extracts; Cassia 2017).
- PHI 222616 and 222617 (Thebes, Christian): prayers in the numeral cipher with the clear text printed beside them.
- CIG 5992: "aenigma litterarum" is nine single letters with points.
- I.Sicily texts called senseless (ISic000244, 001041, 001055, 002978, 003358, 004347): numeral cipher tried by hand, no sense; too short.
- **Bath 14 and Piddington (Brit. 53.35)**, "not Latin": 92 simple systems tried (23 shifts, with and without reversed alphabet, both directions; `scripts/shift_test.py`).
  The best scores are the texts as written or read backwards, above shuffled letters and below real Latin. The control, Latin of the same length and gaps, was recovered 200 times in 200.
  This agrees with the editors' suggestion of Celtic names or language, and rules out only these systems. Bath 18 has a Celtic name (Vindiorix) and was not tested.
- Bath 4, 8, 44, 61, 62, 98, 99: reversed writing, read. Bath 101: garbled copy. 112-116: imitation writing. 123-130: illegible. RIB 706: magic signs.
- P.Duk.inv. 311 V and 673 V, "cryptograph or tachygraph(?)": images seen, Greek shorthand.
- PGM LVII and LXXII (P.Mich. and P.Oslo III 75), PSI 16 1643, Saqqara 141 and 331, P.Mon.Epiph. 616, O.Bachit 21: read.
- O.Frange 140, 484, 654, 798 (Coptic, 8th century, so also past the limit), checked in the DDbDP text: 140 is printed with its solution; 484 is an alphabet exercise;
  the odd line of 654 is the clear phrase before it written backwards (ⲁⲕϫⲁⲩ ⲟⲩⲙⲁϫⲉ ...); ⲋⲑⲭⲉϥⲋ in 798 is ⲇⲁⲩⲉⲓⲇ, the name beside it, in the ordinary numeral cipher.
- P.Oxy. I 90: already a target here (`oxyrhynchus90`).
- TCL 6, 51 colophon (names in numbers): explained in print.
- 4Q363a "Cryptic C": Perrot and Puech, RevQ 35 (2023) 161-173 read it as ordinary palaeo-Hebrew.
- Aramaic bowls in imitation script: no text.

For an earlier lane: **P.Ryl.Copt. 379 verso** was re-edited in *Chronique d'Égypte* 87 (2012) 175-176; its "sense open" should be checked against that.

## Could not be opened

- 403, 405 or bot check: uplopen.com, quod.lib.umich.edu, degruyterbrill.com, escholarship.org, zenodo.org, HAL, academia.edu, trismegistos.org, the EDH site and papyri.info (their data were taken from downloads), the Vienna library search,
  and archive.org's search inside a lending book. There a loop sent five more requests after the first 403, against the one-refusal rule; the host was then left alone.
- robots.txt forbids: the PHI site (the released copy was used instead) and the Campbell Bonner gem database. IGCyr allows its index only.
- No answer: EDCS, defixiones.uni-mainz.de, webdeptos.uma.es, api.smb.museum, in-scription.edel.univ-poitiers.fr, the King's College sites for IRT, IRCyr and Aphrodisias, cdli.earth search.
- The open repositories of IRCyr and Cretan inscriptions hold 15 sample files and no texts. IGLS II-VI are for lending only.
- Books and articles not opened: Hunger, *Kolophone*; Weidner and Gelb on cryptic colophons; Drioton's articles; Roberson 2020; Clère 1938; Bernand, *Colosse de Memnon* (1960).

## What is left

1. Brugnone 1974 no. 19, SEG and *Bulletin épigraphique* for IG XIV 321, then a photograph of the fragment and the cast.
2. Bernand 1960 for the Memnon graffito PHI 228018.
3. Pearce 1982 on BM 30432, 40475 and 54288; then ask an Assyriologist about the table on BM 30432+. Ossendrijver 2025 and Hunger 1969 for 5, 1 and 4 30 1.
4. Beltz 1983 for Berlin P. 3289, and the image of O.Mich. III 1102.

## Scripts

`short_cipher_scan.py` (Greek and Coptic), `short_cipher_scan_latin.py`, `hebrew_scan.py`, `anagram_scan.py`, `least_greek_list.py`, `hidden_cipher_scan.py` (long runs in papyri), `perm_test.py` (IG XIV 321), `papyri_text_cache.py`,
`editor_word_scan.py`, `mainz_tablets_test.py`, `shift_test.py`, `cdli_number_runs.py`, `oracc_lines.py`, `idp_scan.py`, `rib_scan.py`; `build_candidates.py` writes the rows. No downloads or images are kept here.
