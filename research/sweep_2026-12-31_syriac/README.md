# Syriac sweep (31 Dec 2026)

By Claude Code. One row, from a printed catalogue. No Syriac cipher was read. Neither British Library leaf (leads 3851, 3852) was found reproduced.

## Row

- **Vatican, Borg. sir. 63**: A. Scher, *Notice sur les manuscrits syriaques du Musée Borgia* (1909), no. 63: "La date est indiquée d'une manière énigmatique", with the Syriac and no solution. The OCR garbles the Syriac, and the page image could not be fetched. Not on digi.vatlib.it under that number (404). Date of the book unknown, so it may be later than 1400.

## The two British Library leaves

- Hatch, *An Album of Dated Syriac Manuscripts* (1946), full OCR searched (`AnAlbumOfDatedSyriacManuscriptsByW.h.p.Hatch`). He shows Add. 14471 f. **70** and Add. 21580 f. **174**, not ff. 108a and 198b. His notes do not mention secret writing in either.
- Wright on Add. 21580 f. 198b: "Four Syriac verses in praise of the [...], with an Arabic translation, and a signature in secret characters". He prints the verses, not the signature.
- S. Brock, "Early dated manuscripts of the Church of the East", JAAS 21.2 (2007), may treat Add. 14471. No text found.

## Key tables and what the literature says

1. **Alphabet of Bardaisan.** Duval, *Traité de grammaire syriaque* (1881), §14, pp. 12-13 (OCR). Letters whose values add to 10 or 100 change places: ʾ-ṭ, b-ḥ, g-z, d-w, y-ṣ, k-p, l-ʿ, m-s. The last four, q r š t, leave the rule. BnF Syriaque 173 (`targets/bnfsyr173`) gives h-n, q-t, r-š for the rest. This is the numeral reversal that Greek and Slavonic scribes use.
   - Duval compares it to the Hebrew atbaḥ, knows it from 6th-century books, and names it as the only artificial alphabet the Syrians used. Berlin Sachau 70 and 116 (27 December sweep) show that they later had others.
   - He cites Wright pp. 146, 349a, 467a, 744b, 1001b, 1073a, 1182a-b, 1207b; Merx, *Bardesanes von Edessa* (1863), p. 61 n. 1; and Vat. sir. 96, where Assemani found the key. Hatch p. 17 adds Cowper (*Journal of Sacred Literature* n.s. 6, 465) and Land, *Anecdota* II, 13. Merx, Cowper and Land were not opened.
2. **Names in Syriac arithmetical figures**: Duval §14 and his table III; Wright p. 587a and no. 778 (p. 754); Hatch p. 17.
3. **Names in ordinal numbers** (place of the letter in the alphabet): a manuscript of 1364 with Barhebraeus' *Book of Rays* (Wright no. 850), Hatch pl. 144 n. 4.
4. **Backwards writing mixed with Bardaisan**: Wright II, note on f. 1a of a book of 874 (Abraham). Wright reads it.
5. **"The writing of Sqotinos, master of Bardaisan"**: named beside the usual scripts in a treatise on letters in Scher's Mosul catalogue, cod. 111. No table is given.

Every example that Wright prints and that was read here in OCR has his solution beside it, except the signature on Add. 21580 f. 198b.

## Vatican images

`scripts/vat_sheets.py` takes the last six folio pages of each book from digi.vatlib.it. Seen on 31 December: Vat. sir. **13, 19, 21, 104, 110, 111, 112, 137, 138, 142, 143** (11 books, about 60 pages, at 1,000 px). No cipher. Three pages were looked at twice:

- 104 f. 87v, about 18 lines that look like a strange script: ordinary Syriac written upside down.
- 13 f. 338r, a line in large letters under the colophon: ordinary Estrangela.
- 137 f. 161v, red Greek capitals with a name beginning ΑΒΡΑ: plain Greek, badly worn.

At this size a line of a few small signs in a margin could be missed. Pages in the body of the books were not seen.

## Catalogues searched (OCR, archive.org)

Terms: secret, chiffr-, cipher, cryptic, cryptogr-, Bardes-, énigm-; in Latin Bardes-/Bardef-, arcan-, numeral-.

| Work | Result |
| --- | --- |
| Assemani, *Bibliotheca Orientalis* I (`bub_gb_GADajiNWFlkC`) | no cipher note; one place name, Hachel, written with three numeral letters and read by Assemani |
| Wright, British Museum I-III (repeat, with more terms) | as above |
| Scher: Borgia, Mosul, Notre-Dame des Semences, Seert, and one archbishopric (`...ConservesALarcheveche`) | the row above; riddles in verse (énigmes) are a literary genre |
| Rylands (Coakley 1993) | no. 22 f. 157a, "a cryptic note of the date, perhaps 1866": too late, not kept |
| Géhin, Sinai parchments | dealers' notes in letters and signs, one line "pas déchiffrés", on a leaf in Milan (f. 117r): modern, not kept |
| Margoliouth, *Descriptive List* (1899) | nothing |
| Chabot (Jerusalem; Paris), Macler, Nau 1911, Vosté, Brock-Macomber (Cairo), Pigulevskaya (extract) | nothing |
| Merx, *Historia artis grammaticae apud Syros* | nothing on secret alphabets |

The Kirkuk catalogue (Arabic) was downloaded and not searched. `NouveauxManuscritsSyriaquesDuSinai` has no text.

## Left

- From here: Vat. sir. 160, 152, 92, 126, 147, 157, 173, 174, 22, 268, 20, 91, 94 and the rest of the dated books. The site's 10-second rule, shared by several lanes, made one book take up to seven minutes. Also the key page in Vat. sir. 96, and Scher's page for Borg. sir. 63 when the image host opens.
- Not reachable: vhmml.org, gallica.bnf.fr, iiif.archive.org (closed after 403); British Library leaves (no online images found).
