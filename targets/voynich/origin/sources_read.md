# Voynich origin dossier: three sources read (15 Dec 2026)

Fetched by curl with a generic User-Agent; PDFs read with `python -I` + pypdf from a separate script folder.
No bot check was passed. Quotes are verbatim from the files fetched; "computed here" marks my own arithmetic.

| # | Source | Obtained |
|---|---|---|
| 1 | Hodgins, Arizona AMS letter report, 17 Feb 2009 | **Full text** (10-page PDF, text layer; the calibration plots are images, their printed range tables are in the text layer) |
| 2 | Brewer & Lewis, *Social History of Medicine* 37(3), 2024, 559-582 | **Abstract only.** Not open access (paywalled; Cloudflare 403 to scripts). Read in full instead: Brewer's CC BY 2022 conference paper (precursor) and Brewer's own summary in The Conversation; plus passages of the article quoted verbatim in a forum review |
| 3 | Ponzi, "The VM Zodiac as a pictorial cycle", stephenbax.net ?p=1755, 17 Feb 2016 | **Full text** of post and all 56 comments from the Wayback Machine, and the **full scoring spreadsheet** (Google Sheets CSV export, 131 rows x 20 features) |

---

## 1. Hodgins 2009, University of Arizona radiocarbon report

**File.** https://www.voynich.nu/papers/Carbon_GH_2009.pdf (HTTP 200, 142,656 bytes, 10 pages). It is a letter, not a
paper: Greg Hodgins (Assistant Research Scientist, NSF-Arizona AMS Laboratory) to Christine McCarthy, Chief Conservator
for Special Collections, Yale University Library, dated **17 February 2009**, "Re: Dating Results for Voynich Manuscript
Parchment Leaves 8, 26, 47 and 68, our reference AA84050, 49, 48, 47 respectively." PDF metadata: produced with Acrobat
PDFMaker from a Word file, source modified 4 Oct 2009, PDF created 8 June 2021. Pages 1-3 letter, p. 4 references,
pp. 5-8 Figures 1-7, p. 9 Tables 1-2, p. 10 blank. Zandbergen's page says the release "was made on request of Rich
Santacoloma" (carbon.html note 2).

### Samples (Table 1, p. 9; taken by Hodgins at Yale on 15 January 2009, p. 1)

| AA number | Description | Sample dry mass (mg) | Sampling location |
|---|---|---|---|
| AA84047 | Leaf #68 | 10.82 | LH edge, 0 cm to 2.5 cm from bottom |
| AA84048 | Leaf #47 | 5.60 | LH edge, 14 cm to 18.7 cm from top |
| AA84049 | Leaf #26 | 5.88 | RH edge, 3.5 cm to 6.7 cm, and 15.3 cm to 19.5 cm from top |
| AA84050 | Leaf #8 | 7.84 | LH edge, 12 cm to 17 cm from top |

What was taken: parchment only (edge slivers; widths are not given). The report says "Leaf", never "folio", and does not
say recto/verso or which panel of the f68 foldout.

### Pretreatment (p. 1)

- Assumption stated: "It was assumed that the parchment leaves had not been given conservation treatments in modern
  times, and therefore it was unlikely that synthetic coatings were on the parchment surfaces."
- Leaf #68 was run twice, with and without solvent extraction: "The results indicated that the solvent extraction was
  necessary, so it was adopted for all subsequent samples."
- Soxhlet extraction in a solvent series "comprised of hexane, ethanol, methanol, and water", "to remove lipids and oils
  that might have accumulated in the parchment from handling".
- Then standard acid-base-acid (ABA) treatment; dried; combusted under vacuum with CuO; CO2 cryogenically purified and
  split for d13C and AMS.
- d13C on a VG-Isotech dual-inlet mass spectrometer, relative to PeeDee Belemnite, "precision greater than ± 0.1‰".
- Graphite by Slota et al. (1987); measured on a "National Electrostatics 3.0 MeV Accelerator Mass Spectrometer"
  against Oxalic Acid I (NIST SRM 4990), "the precision was ± 0.6 percent"; ages by Donahue, Linick and Jull (1990),
  Libby half-life 5568 years, 1-sigma errors "reflect both statistical and experimental errors", corrected for isotope
  fractionation (p. 2).

### Measured values exactly as printed (Table 2, p. 9)

| AA number | Description | Treated sample mass (mg) | Material | d13C (± 0.1‰) | Fraction modern (FM), fractionation-corrected | Radiocarbon age (yrs BP) |
|---|---|---|---|---|---|---|
| AA84047 | Leaf #68 | 3.23 | parchment | -22.4 | 0.9338 ± 0.0041 | 550 ± 35 |
| AA84047 | Leaf #68, no solvent extraction | 2.18 | parchment | -21.4 | 0.9410 ± 0.0041 | 488 ± 35 |
| AA84048 | Leaf #47 | 2.38 | parchment | -23.0 | 0.9389 ± 0.0041 | 506 ± 35 |
| AA84049 | Leaf #26 | 2.05 | parchment | -23.3 | 0.9380 ± 0.0041 | 514 ± 35 |
| AA84050 | Leaf #8 | 3.08 | parchment | -22.6 | 0.9409 ± 0.0044 | 490 ± 37 |

### Calibration (p. 2; Figures 1-7, pp. 5-8)

"Calibrations were carried out using Atmospheric data from Intcal 04 (Reimer et al. 2004) and the software program
OxCal v3.10 (Bronk-Ramsey 2002)." The plot headers read "OxCal v3.10 Bronk Ramsey (2005); cub r:5 sd:12 prob[strat]".
(The reference list cites Bronk Ramsey 1995; the three years 1995/2002/2005 are all in the document.)

| Fig. | Sample | 14C age | 68.2% range(s) | 95.4% range(s) |
|---|---|---|---|---|
| 1 | Leaf #8 / AA84050 | 490 ± 37 BP | 1414-1442 AD (68.2%) | 1327-1342 (3.2%); 1394-1458 (92.2%) |
| 2 | Leaf #26 / AA84049 | 514 ± 35 BP | 1404-1438 (68.2%) | 1321-1349 (12.0%); 1391-1447 (83.4%) |
| 3 | Leaf #47 / AA84048 | 506 ± 35 BP | 1409-1439 (68.2%) | 1324-1345 (7.2%); 1392-1449 (88.2%) |
| 4 | Leaf #68 / AA84047 | 550 ± 35 BP | 1324-1345 (26.1%); 1393-1422 (42.1%) | 1308-1362 (42.5%); 1385-1436 (52.9%) |
| 5 | Leaf #68 / AA84047*, without solvent extraction | 488 ± 35 BP | 1416-1442 (68.2%) | 1329-1339 (1.6%); 1396-1457 (93.8%) |
| 6 | Multiplot of the four leaves (no numbers) | | | |
| 7 | "Voynich Mean (n=4)" | 516 ± 18 BP | 1411-1430 (68.2%) | **1404-1438 (95.4%)** |

Combination method (p. 3): an inverse-variance weighted mean of the four radiocarbon ages, then one calibration, not an
OxCal `Combine`/`R_Combine` with a chi-square test. Formulae printed: μ = Σ(xi/σi²)/Σ(1/σi²); σμ² = 1/Σ(1/σi²).
"The results were 516 ± 18 radiocarbon years BP." Computed here from 550±35, 506±35, 514±35, 490±37: 515.7 ± 17.7,
so the mean uses the solvent-treated Leaf #68 value.

### Conclusion, verbatim (p. 3)

> "It must be kept in mind that this exercise dated parchment, not when it was written on. That said, the clustering of
> the four measurements, and the calculated weighted mean gives strong evidence that the Voynich Manuscript was created
> in the first half of the 15th Century AD."

### Caveats, stated and unstated

Stated in the report:
1. It dates the parchment, "not when it was written on" (p. 3).
2. The average rests on an argument, not a test: "Given the clustering of the dates for the four Soxhlet treated
   samples, and the nature of the object (a book), one can argue that in fact, a single object was measured 4 times."
   (p. 3). If the leaves are different skins of different years, the ±18 is too tight; each leaf alone gives roughly
   1391/1394-1447/1458 as its main 95.4% peak.
3. No modern conservation treatment was assumed, not checked (p. 1).
4. Handling contamination is real and makes dates younger: the unextracted Leaf #68 aliquot came out 62 14C years
   younger (488 vs 550 BP). "This pattern is consistent with the accumulation of more recent carbon, perhaps from
   handling." (p. 2). The solvent test was done on one leaf only.
5. Calibration can be multi-peaked (p. 2); the single leaves all have a secondary 14th-century peak, Leaf #68 as much
   as 42.5% at 1308-1362.

Internal slips in the report (found on reading; not flagged by the author):
- p. 3: "Note that the measurement from solvent treated Leaf #68 was excluded from this average." This must mean the
  aliquot *without* solvent extraction: the arithmetic gives 516 only with the 550 BP value (with 488 it would be 500).
- p. 2: "The measurements on the four leaves are tightly clustered, all falling within one standard deviation."
  Loosely true: 490 and 550 differ by 60 years against single errors of 35-37; they agree within 1 sigma of the
  *difference* (about 51), and each lies within 35 of the mean 516 (550 is 34 away).
- Leaf #68 is the outlier on the old side, and it is the foldout; Table 1 shows it was also the largest sample.
- IntCal04 has since been superseded (IntCal09, 13, 20). Zandbergen says repeating with IntCal04/09/13 "did not have
  any visible impact"; nobody in these sources reports a rerun on IntCal20.
- Not peer reviewed: a letter report. Zandbergen: "I am not aware of a published paper on this topic."

### Comparison with https://www.voynich.nu/extra/carbon.html (page dated "Latest update: 11/06/2025")

Figures given in the task versus the report and versus the page as fetched today:

| Item | Task figure (from carbon.html) | Hodgins report | Difference |
|---|---|---|---|
| f8 FM | 0.9409 ± 0.0044 | 0.9409 ± 0.0044 | none |
| f8 age | 489 BP | **490 ± 37** | 1 year; the page's sigma is **38**, the report's 37 |
| f26 FM / age | 0.9380 ± 0.0041 / 514 | 0.9380 ± 0.0041 / 514 ± 35 | none (page sigma 35) |
| f47 FM / age | 0.9389 ± 0.0041 / 506 | 0.9389 ± 0.0041 / 506 ± 35 | none (page sigma 35) |
| f68 FM / age | 0.9338 ± 0.0041 / 550 | 0.9338 ± 0.0041 / 550 ± 35 | none (page sigma 35) |
| Combined 95% | 1404-1438 | 1404-1438 (95.4%) | none for the headline; see below |

Every difference found:
1. **f8 age: 489 on the page, 490 in the report; sigma 38 on the page, 37 in the report.** The page's ages are
   recomputed by Zandbergen from the rounded FM (computed here: -8033 ln 0.9409 = 489.4; 8033 x 0.0044/0.9409 = 37.6),
   the report's from unrounded lab values.
2. **The page's own combined result is 1404-1435, not 1404-1438.** Its introduction quotes Hodgins's "between 1404 and
   1438 with 95% probability"; its own Excel recalculation gives "The 95% probability interval lies between 1404 and
   1435", and it says "The higher limit deviates somewhat from Hodgins publication".
3. **Probability level:** the page says "95%"; the report prints 95.4% (2 sigma). The page's own interval is defined
   differently (note 9: "The limits are those where 2.5% of the distribution lies outside"), not OxCal's highest
   probability density range.
4. **Combined uncalibrated value:** the page gives calendar "1434 ± 18" (= 516 BP) and FM "0.9379 ± 0.0021"; the report
   gives only "516 ± 18 radiocarbon years BP" and no combined FM. Consistent (computed here: weighted FM 0.9378 ± 0.0021).
   The page also gives an unweighted mean FM 0.9379 with s.d. 0.0030, and mean/s.d. of the uncalibrated dates as 1435
   and 26; none of these are in the report.
5. **Calibration curve:** the page's figures use IntCal13 (note 3) and it says IntCal04/09/13 give the same result; the
   report used IntCal04 only.
6. **Software:** report OxCal v3.10; page MS Excel (note 7), 5-year curve interpolated to 1-year steps (note 10).
7. **Source of the page's numbers:** the page says its FM table is "as presented by G.Hodgins during the Voynich MS
   centenary event in Villa Mondragone on 11 May 2012", not copied from the report. They match the report to four decimals.
8. **Omitted on the page:** the fifth measurement (Leaf #68 without solvent extraction, 0.9410 ± 0.0041, 488 ± 35) and
   the whole pretreatment (Soxhlet, ABA); all d13C values (-21.4 to -23.3‰); sample masses and edge locations; AA lab
   numbers; the per-leaf calibrated ranges; the 68.2% combined range 1411-1430; the sampling date 15 Jan 2009 and
   report date 17 Feb 2009.
9. **A statement on the page that the report contradicts:** "As it does not include any details about the methodology".
   The report does describe pretreatment, measurement, calibration and the averaging formulae (pp. 1-3).
10. **Per-leaf calibrated ranges:** the page gives none in numbers except a worked example for f26 without measurement
    error ("between 1409 and 1429", curve uncertainty only) and says the single-leaf uncertainty "is some 50-60 years, and in
    the case of fol.68 even spans two centuries"; the report's numbers are in the table above.
11. **Added on the page, not in the report:** why these four leaves (f8 conjugate of f1 with the Tepenec ex libris,
    Herbal A; f26 Herbal B; f47 thick bifolio 42+47, Herbal A; f68 astronomical foldout; the rosettes foldout was refused
    by the library); that ink and pigment were also sampled on f26 and f47; the press conference of 8 Dec 2009 (ORF
    documentary) and its incorrect claim that the ink was shown to be applied soon after; the Vinland map comparison.
12. **Naming:** the report says "Leaf #8" etc.; the page says "Fol. 8". Same leaves.

---

## 2. Brewer & Lewis 2024, "The Voynich Manuscript, Dr Johannes Hartlieb and the Encipherment of Women's Secrets"

**Citation.** Keagan Brewer and Michelle L. Lewis, *Social History of Medicine* 37(3) (August 2024), 559-582, published
online 22 March 2024, DOI 10.1093/shm/hkad099 (Crossref).

**What was obtained: abstract only.** The article is **not open access**. Evidence: academic.oup.com returns a
Cloudflare "Just a moment..." 403 to curl; a WebFetch of the landing page reported "You do not currently have access to
this article", PDF for subscribers only, "All rights reserved"; Crossref licence is OUP "standard publication reuse
rights"; Unpaywall and OpenAlex both say `oa_status: closed`, no repository copy; not in Europe PMC, CORE or Semantic
Scholar; the Wayback capture of the advance-article URL (30 Aug 2024) is itself a bot-check page; the Macquarie research
portal returns 403. Co-author Lewis on voynich.ninja, 16 Apr 2024: "Because of licensing fees, this is behind a
paywall". No page numbers of the article can therefore be given.

**Substitutes read in full (same authors):**
- (A) Keagan Brewer, "'I beg your grace that you suppress this chapter or else allow it to be written in secret
  letters': The emotions of encipherment in late-medieval gynaecology", International Conference on the Voynich
  Manuscript 2022 (Malta), CEUR-WS Vol-3313, paper 3, 8 pp., CC BY 4.0. https://ceur-ws.org/Vol-3313/paper3.pdf .
  Lewis calls the article an expansion of it ("This work expands on what Keagan presented at the Malta Conference").
  It has no Rosettes argument.
- (B) Keagan Brewer, "For 600 years the Voynich manuscript has remained a mystery. Now we think it's partly about sex",
  The Conversation, April 2024.
  https://theconversation.com/for-600-years-the-voynich-manuscript-has-remained-a-mystery-now-we-think-its-partly-about-sex-227157
- (C) Article sentences quoted verbatim by the reviewer "CaryR" on voynich.ninja (post #19, below). Second-hand.

### Abstract (the only part of the article itself that was read)

> "The Voynich manuscript is a famous European enciphered manuscript of the early fifteenth century featuring herbal,
> pharmaceutical, astrological and anatomical illustrations, including hundreds of naked women. Some hold objects
> adjacent to or unambiguously pointed towards their genitalia. This paper therefore investigates the culture of
> self-censorship, erasure and encipherment of women's secrets, with a focus on Dr Johannes Hartlieb (c. 1410-68).
> Hartlieb had enduring apprehensions about the propagation of women's secrets in vernacular Bavarian, which culminated
> in a call for 'secret letters' to hide recipes for abortifacients and contraceptives. Other cases of encipherment
> relating to sexual intercourse and genitalia will be described. On the basis of this evidence, we propose that the
> Rosettes, the largest and most complex illustration in the Voynich manuscript, represents coitus and conception. This
> hypothesis explains many of the illustration's features and establishes a variety of future research possibilities."

### Place, date and milieu: what they claim, and on what

They do **not** claim Hartlieb made the manuscript, and they add no new evidence for place or date. Place and date are
taken over from earlier work; Hartlieb is offered as a witness to attitudes in the right region a generation later.

- **Date:** the radiocarbon date, accepted as given. (B): "Carbon dating provides a 95% probability the skins used to
  make the manuscript come from animals that died between 1404 and 1438." Abstract: "of the early fifteenth century".
- **Hartlieb excluded as author by that date.** (A) p. 2: "Even though the carbon dating of the Voynich manuscript
  almost certainly excludes Dr Johannes Hartlieb (c. 1410-1468) from the possibility of involvement in the manuscript's
  authorship, he nevertheless provides good evidence for the emotions underpinning gynaecological encipherment in the
  southern-German cultural milieu." Lewis, voynich.ninja post #12: they were "seriously considering Johannes Hartlieb as
  being directly involved in producing the Voynich" in 2020; "we are now considering him a good reflection of certain
  attitudes present in the Voynich, but most likely too late to have actually been involved." Brewer to All That's
  Interesting (as reported in a search summary, not opened): "We don't believe he authored the Voynich manuscript."
  Yet (B) words it loosely: Hartlieb "lived around the time and place the Voynich manuscript was made."
- **Place: "southern Germanic or northern Italian cultural areas"**, argued from the manuscript's images and marginalia,
  all of it second-hand. (B): "Certain illustrations (the zodiac symbols, a crown design and a particular shape of castle
  wall called a swallowtail merlon) indicate the manuscript was made in the southern Germanic or northern Italian
  cultural areas." (A) p. 1 gives the list:
  - marginalia: "There are four instances of marginalia in an unknown German dialect. 'rot' and 'r' appear in plant
    roots (4r, 29r), and it seems unlikely that a non-author would make such annotations."
  - Christian context: "maria" with a superscript cross in the f116v charm; the cross on f79v.
  - zodiac: "The Zodiac illustrations bear well-known parallels with southern-German manuscripts", citing as ref. [1]
    stephenbax.net ?p=1755 (the Ponzi study, section 3 below) and ?p=1656, voynich.ninja thread-3456, Koen Gheuens on
    Lauber's Buch der Natur, Pelling on Gemini and the Diebold Lauber workshop, and Cpg 314, Mgf 1191, Cpg 298 f. 143r.
  - crown on f72v1: "resembles crowns of the Holy Roman Emperors and other Austrian royals" (Charlemagne reliquary bust
    c. 1350, Rudolf IV, Friedrich III's burial crown, a 1484 coin of Archduke Sigismund, Dürer's Maximilian I).
  - swallowtail merlons on the Rosettes castle and walls: "tie the manuscript to southern-German or northern-Italian
    contexts, where such merlons predominated", with drawn examples from early 14th-c. Venice (Padua Sem. Vesc. 74),
    1340s Zürich (ZB Rh. 15), St Peter im Schwarzwald 1487, Nuremberg 1493 (Schedel), and one "probably German" 1300s.
- **Milieu:** male-authored vernacular gynaecology and "books of secrets" for south-German and perialpine aristocratic
  households; physicians as authors. This is **context, not manuscript evidence**: Demaitre (the "secrets of women"
  label is Germanic), Monica Green (German gynaecology "uniformly male-oriented"), Eamon ("domestication of secrets").
  (A) p. 2: "The lustfulness of male authors, readers, and/or commissioners may help explain the abundance of naked
  women on the Voynich manuscript."

### The people and texts

- **Johannes Hartlieb (c. 1410-1468)**: "personal physician to Duke Albrecht III of Bavaria-Munich (d. 1460) and then his
  son Siegmund (r. 1460-1467)" ((A) p. 2); doctorate at Padua 1439 (where Michele Savonarola taught until 1440). Works
  used: herbal (Kräuterbuch, 1435-1450), Art of Memory (c. 1430), Bavarian translations of the pseudo-Albertine
  *Secreta mulierum* and the *Trotula* (1460-65, commissioned by Duke Siegmund, a copy later for Emperor Friedrich III),
  the book of forbidden arts, a bath book. (Lewis, forum post #12/#15: the bath book attributed to him is probably
  Jordan Tömlinger's, after Fürbeth 1986.)
- **The key text:** Hartlieb's *Trotula*, chapter on contraception and abortion, Munich BSB Cgm 261 f. 79v: "Most
  gracious lord, I beg your grace that you suppress this chapter or else allow it to be written in secret letters of
  which I have provided many to your noble grace". The chapter is cut from Berlin Mgf 928 and legible in Cgm 261.
  Their own caveat, (A) p. 2: "It seems unlikely a cipher ever eventuated." No Hartlieb cipher survives ((B)).
- **Other cases** ((A) Tables 1-2): erasures in Breslau M 1302 (photocopy, Berlin), Berlin Lat. qu. 674 (Hildegard's
  Lingua ignota, blanks for genital words), Heidelberg Cpg 214 (Speyer 1321), Wolfsthurn Ms 1, Berlin Mgf 928 (Bavaria
  1467-9), Mgf 1069; ciphers in Breslau M 1302 (26 lines), Yale Medical Library 10, BL Royal 12 E VIII, Bodleian Digby
  69, BSB Clm 405 (Alemannic 1389), BL Harley 3, Berlin Lat. fol. 88 (N. Italy, late 14th/early 15th c., 21 lines,
  gynaecological recipes; (B) says they decoded it), Ghent UB 444 (1405), Cambridge Trinity R.15.21 (Foxton, c. 1408),
  Augsburg UB III.2.8° 34. Their own caveat, (A) p. 5: "Most of the ciphers obscure taboo words or phrases; only a few
  obscure entire recipes... None are on the scale of the Voynich manuscript."
- Authorities for the Rosettes reading ((B), (C)): Master Nicholas of Salerno (seven-celled uterus, two orifices),
  al-Rāzī (five small veins in the virgin's vagina), Aristotle (the sun's heat and the embryo), *Secreta mulierum*
  (*clausura*), Hartlieb and other German writers (*schloss*).

### Argued from the manuscript versus argued from context

From the manuscript (their reading of images; no text is read):
- Quire 13 women holding objects. (C), article's opening: the manuscript's "most distinct illustrations depict women
  pointing objects towards their genitalia"; "One woman (fol. 80r), for example, points towards her vagina a phallic
  object whose flared handle indicates it was intended for insertion. There are two depictions of a clyster or enema
  (80v, 82r); an object too small to identify, but oriented towards the vagina (76v); and three rings or straps with
  bulbs, of which one is adjacent to the vagina (79v, 80v, 82r). One woman positions her hand adjacent to her
  genitalia, next to which is an erasure (80v)... Such illustrations would seem out of place if the manuscript's
  primary concern was astrology, alchemy or herbalism."
- The German marginalia, the f116v "maria", zodiac, crown and merlons for place (all second-hand, above).
- Quire 13 read "as anatomical and/or balneological" ((A) p. 5).
- (A) p. 6 notes a mismatch they concede: Hartlieb's abortifacient recipes often use animal parts, "which do not appear
  in the surviving Voynich illustrations."

From context only:
- That gynaecology was a thing people enciphered or erased, hence a motive for the Voynich cipher.
- Hartlieb's attitudes, patrons and "secret letters".
- The whole identification of the Rosettes: medieval anatomy and embryology are mapped onto the drawing; nothing in the
  manuscript labels it.
- Bath culture (Bad Baden, Poggio's letter of 1416).
- Their own hedge, (A) p. 6: "Concerns about taboo subjects need not be the sole motivation for the Voynich
  encipherment". Lewis, post #16: "we are working in probabilities and not certainties with any of this -- unless and
  until the meaning of the text is determined (if there is meaning there)."

### The Rosettes foldout

Thesis (abstract): it "represents coitus and conception". (C): it "represents a scientific understanding of human
coitus and conception". Details from (B) unless marked:
- Nine circles = the seven-chambered uterus plus the two openings of the vagina: "the central circle representing the
  outer opening, and the top-left circle representing the inner opening. The eight outer circles have smooth edges
  since they represent internal anatomy, while the central circle has a shaped edge since it represents external
  anatomy."
- (C): in the centre, "the six protrusions entering it represent a non-realist penis depositing male sperm".
- Five lines from the top-left circle towards the centre = al-Rāzī's five veins of virgins.
- Yellow and blue = male and female "sperm"; the lines and patterns = the pleasure of their motion.
- Projections on the top-right and bottom-right circles = the two horns of the uterus.
- Castles and walls = wordplay: "the German term schloss, which had meanings including 'castle', 'lock', 'female
  genitalia' and 'female pelvis'"; in the article also Latin *clausura*/*claustrum* (C).
- Two suns (far top-left, bottom-right) = Aristotle's solar heat for the embryo.
- Why prefer it: (C) they set aside earlier readings (Sephirothic tree, map of northern Italy or Mexico, utopia, mappa
  mundi, New Jerusalem, sea port, journey, volcano escape) because those subjects "did not cross medieval lines of
  taboo or warrant encipherment. Nor do these interpretations bear any conceptual relationship with women pointing
  objects towards their genitals."
- Conceded: "many features of the illustration are yet to be understood" ((B)).
- **For the dossier:** the Rosettes are read as anatomy, not as a place. The swallowtail merlons are used for region in
  the introduction and then reinterpreted as wordplay; the paper gives no geographic reading of the foldout.

### Reception

- **voynich.ninja thread 4240** (announced by Lewis, 16 Apr 2024; 20 posts): https://www.voynich.ninja/thread-4240.html
  - The one detailed review, by **CaryR**, post #19, 21 Apr 2024, after reading the full paper:
    https://www.voynich.ninja/thread-4240-post-59065.html#pid59065 . Verdict: the research "adds to our understanding
    about medieval censorship of so-called 'womens' secrets'... but in my opinion their interpretation of the Voynich
    imagery remains too speculative and selective." Points: of 14 object-holding nymphs in Q13 only one (f79v) could be
    said to point an object at her genitals; over 200 nymphs hold stars, which the paper does not mention; nudity is
    normal in astrological cycles (Aratea, Vat. gr. 1291); an erasure for censorship makes no sense inside an
    already unreadable text; Hildegard's Lingua ignota is not censorship; in the Rosettes the "open"/"closed" circles are
    not consistently defined, six finialled towers are an odd penis and finials recur in other roundels; the castles sit
    on a "closed chamber" and between roundels, not at the two "openings". Conceded: the top-left rosette as female
    genitals "may be on the right track", with the mandorla parallels more likely religious.
  - That post was thanked by **ReneZ (René Zandbergen)** and **LisaFaginDavis**, among others (the thanks line under
    post #19). This is the only response from either that was found; neither wrote a post in the thread.
  - Koen Gheuens (moderator), post #4: "It's a shame the full article is still locked". Antonio García Jiménez, post
    #6: sceptical, the Rosettes are "most likely... some kind of cosmological representation".
  - Brewer was scheduled to present it at the forum's Voynich Day 2024 (post #1).
- **Language Log**, Victor Mair, "Once again the Voynich manuscript": favourable, from the abstract ("one of the most
  novel theories... that I've ever encountered"; "one that to me makes a lot of sense").
  https://languagelog.ldc.upenn.edu/nll/?p=63603
- **Rare Book Monthly** (Michael Stillman), "Another Theory to Explain the Meaning of the Mysterious Voynich
  Manuscript": misreports it ("The authors named Johannes Hartlieb as the likely creator"), then links CaryR's post as
  "A detailed rebuttal". https://rarebookhub.com/articles/3733
- Press pick-up of The Conversation piece (not opened): ScienceAlert, Phys.org, Artnet, ZME Science, n-tv (forum #18).
- **Zandbergen:** nothing on https://www.voynich.nu/solvers.html (no "Brewer" or "Hartlieb" on the page as fetched).
- **Pelling:** no post on the article found (ciphermysteries.com searches for "Hartlieb" and "Brewer" return only
  older, unrelated posts). **Davis:** no written response found beyond the forum thanks.
- No published review or rejoinder in a journal was found. OpenAlex lists 1 citing work; a 2025 *Cryptologia* article
  (10.1080/01611194.2025.2566408) cites it per a search summary (not opened).

Not checked: the article's footnotes, its figures, and whether it adds place/date evidence beyond (A) and (B).

---

## 3. Ponzi 2016, "The VM Zodiac as a pictorial cycle: a comparative analysis"

**Obtained: full text.** Wayback capture of 12 Dec 2020:
https://web.archive.org/web/20201212121430/https://stephenbax.net/?p=1755 (the availability API also lists a capture
of 14 Feb 2026). Posted by Stephen Bax, 17 Feb 2016, 56 comments; inner title "Parallels for the Voynich Zodiac as an
Image Cycle (by Marco Ponzi)". The archived page carries injected spam strings in the body (Korean "download" phrases,
"Adobe cc free download", "Security Onion", "gp5"); ignored. The spreadsheet linked from the post is still public:
https://docs.google.com/spreadsheets/d/1VYKj_p2Rc_MOfYZRm1IQPMvX_9Dv3zeuvj6yGlRWKuY (CSV export, HTTP 200).

**Origin of the method.** "A few months ago, Johannes Klein proposed a quantitative analysis of the Voynich zodiac
illustrations based on a set of 'binary characters'." Proofread by Darren Worley and Greta Zamparini. "Many of the
sources analyzed have been originally pointed out by Darren Worley."

**Corpus.** "131 different zodiac cycles have been compared." 26 modern nations; "The most represented nations are
Italy (23 zodiac cycles), Iran (21), France (20), Germany (16, 4 of which Hebraic)." Manuscripts mostly, also stone
reliefs, stained glass, metalwork, mosaics, pottery, coins, tapestries. "Many of the objects date to the XV (30%),
XIII (25%) and XIV (15%) Centuries. The average dating is 1300 ca." The spreadsheet has 131 data rows: the Voynich
row (scored 1 on all 20, labelled "Voynich Manuscript, 1404-1438") and 130 comparanda. The post's printed list has 131
entries because Heidelberg Cod. Pal. germ. 148 appears twice (55% as "Biblia pauperum, S. Germany" and 50% as "Bayern,
Germany"); the spreadsheet has it once, at 55%.

### The 20 Boolean features (true = as in the Voynich zodiac; * = also a Warburg Iconographic Database category)

Ten signs only, Pisces to Sagittarius (Capricorn and Aquarius are lost from the manuscript). Count = comparanda scored
1 / comparanda scorable, computed here from the spreadsheet.

| # | Sign - feature | Ponzi's definition | 1s / scored |
|---|---|---|---|
| 1 | Pisces - Cord | "Two fish are present and they are joined mouth-to-mouth by a cord." | 47 / 107 |
| 2 | Aries - Bush | "A bush or small tree is present." | 14 / 119 |
| 3 | Aries - Grazing | "The animal is grazing the plant." | 5 / 121 |
| 4 | Taurus - Manger ("WELL" in the sheet) | bull eating from a cylindrical manger or drinking from a well or bucket. "This is the only feature for which no matching image has been found." | 0 / 118 |
| 5 | Gemini - Male and Female* | "Two persons of opposite sexes." | 23 / 96 |
| 6 | Gemini - Dressed* | "The two persons are dressed." | 68 / 119 |
| 7 | Gemini - Embracing | "affectionate pose (embracing or holding hands)" | 47 / 116 |
| 8 | Cancer - Double | "Two crustaceans appear in the image." | 6 / 124 |
| 9 | Cancer - Lobster | "looks like a lobster, not like a crab" | 45 / 124 |
| 10 | Leo - Tail | "The tail of the animal is between its legs." | 31 / 121 |
| 11 | Leo - No Mane | "no or very little mane" | 40 / 121 |
| 12 | Virgo - Not winged* | | 104 / 119 |
| 13 | Virgo - Standing | | 79 / 113 |
| 14 | Virgo - No scythe | | 97 / 115 |
| 15 | Virgo - Spica* | "The person holds an object" | 76 / 108 |
| 16 | Libra - No person* | "Only a pair of scales." | 49 / 122 |
| 17 | Scorpio - Four legs | | 18 / 124 |
| 18 | Scorpio - Tail loop | "The tail of the animal forms a loop." | 14 / 124 |
| 19 | Sagittarius - Human* | "a person, not a centaur nor a half-centaur or satyr" | 26 / 121 |
| 20 | Sagittarius - Crossbow | "holds a crossbow (instead of the typical bow)" | 9 / 118 |

### Scoring method

"All the zodiac cycles have been compared simply on the basis of the number of matching binary features. Features that
for whatever reason could not be determined have been excluded from the matching percentage." So: score = (features
scored 1) / (features scorable), unweighted, as a percentage; blank cells drop out of the denominator. Checked here:
recomputing every row from the 0/1 cells reproduces the spreadsheet's percentage within 1 point for all 130 rows.
Consequences to keep in mind: the feature set is "largely ad-hoc"; Virgo carries 4 of 20 features and three of them
are true of most European cycles (rows 12-14 above), so a floor of about 15-20% is nearly free; rare features (grazing
Aries, double Cancer, crossbow) weigh the same as common ones; incomplete cycles get a smaller denominator. Ponzi's own
reply to Zandbergen: "however 'quantitative' one tries to be, there always is a certain amount of subjectivity in
visual analysis."

### Closest cycles (shelfmark, region, date as Ponzi gives them)

| Rank | Source | Region | Date | Score | Features scorable |
|---|---|---|---|---|---|
| 1 | Österreichische Nationalbibliothek cod. 1842, Horae canonicae in Polonia scriptae | Breslau (Wroclaw), Poland | 1385-1405 ("1400 ca") | 80% ("80% match?") | **10 of 20**: images of only 5 signs found; "the matching percentage is not as reliable" |
| 2 | Heidelberg, Cod. Pal. germ. 298 (ff. 142-149, "Tierkreiszeichenlehre") | Bavaria, Germany | 1400-1450 | 70% | 20 |
| 3 | Graz MS 286 (Latin breviary) | Seckau, Austria | 1160-1170 | 65% | 20 |
| 4= | Soissons Cathedral stained glass (probably from Braine; heavily restored in the 19th c.) | Northern France | c. 1200 | 60% | 20 |
| 4= | Strasbourg Cathedral reliefs (west front, right portal) | Alsace, France ("historically German-speaking") | c. 1280 | 60% | 20 |
| 6= | Heidelberg, Cod. Pal. germ. 148, Biblia pauperum | S. Germany | 1430-1450 | 55% | 20 |
| 6= | Morgan MS M.280 | Augsburg, Germany | c. 1235-1250 | 55% | 20 |
| 6= | Morgan MS G.73, Psalter | Franconia, Germany | c. 1250 | 55% | 20 |
| 9= | Cod. Bodmer 30 | South Germany | c. 1200 | 53% | 19 |
| 9= | St. Gallen, Cod. Sang. 402 (breviary) | Basel, Switzerland | 1300-1399 | 53% | 19 |
| 9= | Deutscher Kalender, 2° Cod. ms. 578 | S. Germany | 1474-5 | 53% | 19 |
| 12= | Mahzor, Dresden A.46.a | South Germany | 1290 | 50% | 20 |
| 12= | BSB Cgm 7269 | Konstanz ("Switzerland" in the list) | 1463 | 50% | 20 |
| 12= | Notre-Dame de Paris, Portal of the Virgin reliefs | France | 1210-1229 | 50% | 20 |
| 12= | Notre-Dame de Paris, west rose window | France | c. 1220 | 50% | 20 |
| 12= | Thurgau ms Y 24, Burgundian breviary | France | c. 1400 | 50% | 20 |
| 12= | Walters W.37, Book of Hours | Liège, Belgium | 1300-1310 | 50% | 20 |

The four he discusses as "Best matching Zodiac Cycles" are A Cod. Pal. germ. 298 (70%), B Graz 286 (65%), C Soissons
(60%), D Strasbourg (60%); cod. 1842 is listed apart because of its missing signs. Others singled out: Morgan M.700
(Oxford?, 1325-1330, 47%; two goats for Aries, two crabs), BAV Pal. lat. 1369 (S. Germany, 1444, 45%; Zandbergen 1996),
Avallon St-Lazare reliefs (Burgundy, 12th c., 44%; best lizard Scorpio), Berlin Ms. germ. fol. 1191 Regimen sanitatis
(Alsace, probably Strasbourg, 1450-1460, 42%; crossbow Sagittarius and stars), BnF lat. 7351 Liber Albandini (14th c.,
40%). Italian and Islamic cycles: best Italian 45% (Sagra di San Michele reliefs), Mantua De Sphaera 42% (copied from
Basel woodblocks); Horoscope of Prince Iskandar (Iran, 1411) 26%; lowest, the Bardo Roman mosaic, 0%. The full ranked
list with all scores is the CSV below.

### His conclusion on region and date

> "All the best matching cycles (see list below) originate from Germany, France, Austria, Switzerland and (possibly)
> Poland, with dates ranging from 1160 to 1450 ca. This evidence suggests that the Voynich zodiac cycle was copied from
> a source that was produced in Central Europe or in France, or by someone who was deeply familiar with works from that
> area. On the other hand, it is very unlikely that the Voynich zodiac medallions derive from an Italian or Spanish work
> (in particular, Scorpio and Sagittarius are represented differently in all Southern examples). It seems almost
> impossible that the Voynich cycle could derive from an Arabic or Persian zodiac."

- **Region:** Central Europe or France for the *model* of the zodiac; he does not say where the manuscript was made.
  Finer points: "The Crossbow in Sagittarius images has been observed only in works from German-speaking areas."
  "The fully human Sagittarius seems to be absent from late medieval cycles produced in Southern Europe". The
  reptile Scorpio "is typical of Europe, with the exclusion of the Mediterranean regions", and for it "the French
  sources seem to display a more consistent tradition". Lobster Cancer: "about 40% of the examined sources, never in
  non-European sources."
- **Date:** he draws **no date conclusion**. The matches run from 1160 to c. 1450, and he stresses that "many of the
  elements that occur in the Voynich zodiac were already present in Central Europe cycles during the XII Century."
  The spreadsheet simply labels the Voynich row with the radiocarbon range 1404-1438.
- **Second culture:** "the amount of deviation observed in the Voynich zodiac could well be explained as the interaction
  of two different cultures, one of which is the tradition of Central Europe or France. The present study cannot
  suggest any specific candidate for the second culture". Analogy: Ashkenazi mahzorim; "It seems likely that the author
  of the Voynich zodiac... copied the zodiac sequence from a European manuscript to illustrate a text of non-European
  content and language." Possible Eastern touches: goat-like Aries, the Leo.
- **No parallel found:** Taurus at a manger/well; the large stars joined by "tails" to Pisces, Virgo, Scorpio; Virgo's
  chaperon; the lion's triangular tongue.
- **Not covered:** the cycle starting with Pisces, the c. 30 figures round each sign, the split Aries and Taurus pages,
  the month names.
- His view of the most telling signs (reply to Zandbergen): "grazing Aries, Gemini as lovers, lizard-like Scorpio,
  human Sagittarius... the presence of at least two of these hints to the possibility of a close cognate". He
  expects "80 or 90% matches could likely be found somewhere" and flags England as under-searched.

### Commenters' main additions

**Darren Worley**
- 2 May 2016: the **McKell Medical Almanack**, German, parchment, "Alsace, c. 1445", 12 leaves, from the workshop of
  Diebold Lauber, commissioned by a patron in the diocese of Strasbourg (calendar saints Erhard, Gangolf, Udalric,
  Landelinus), sold at auction in 2015 (Bloomsbury; the-saleroom link). Three features matching the Voynich zodiac:
  Leo with a protruding tongue ("I believe this is the first-ever reported example, outside of the VM"), an Aries
  eating from a bush, and a lobster Cancer with three beak-like projections on the head. Not in Ponzi's table.
- 20 and 27 July 2016: the "cross-hairs" pattern of the Pisces frame (f70v2; also f67r2, f67v1, f67r1) recurs in
  **Bodleian MS Digby 46** (Bernardus Silvestris, Experimentarius / Liber fortunae; England, third quarter of the
  14th c.) on ff. 1v, 8v, 25v, 67v, 77r, 78r, 78v, 79r; f. 43v has bottle shapes like the f88r containers. Via Charles
  Burnett's "Sortes regis Amalrici" he suggests transmission from the Crusader States; older (12th-c.) models may match.
  Ponzi agrees Digby 46 "is a very relevant parallel" and adds BL Kings 5 (Netherlands, c. 1400; Velinska).
- 18 Mar 2016: the split Aries and Taurus pages are layout, not iconography: 15 figures each on normal-width pages; the
  copyist "is able to fit in all 30 surrounding figures" only on wide pages; decoration declines through the cycle,
  suggesting a copy made for the copyist's own use.
- 8 Dec 2016: on f69r versus Morgan M.941 (England, 1433): the Voynich diagram has six divisions where the almanac has
  seven planets; perhaps sun plus six, or six bimesters.
- In the post itself he is credited with Cod. Pal. germ. 298, the description of Pal. lat. 1369, Berlin Ms. germ. fol.
  1191, and the Gemini and Scorpio parallels. Spreadsheet "proposed by" column (filled for 28 of
  the 130 comparanda): Worley 7 rows, Zandbergen 5, O'Donovan 4, Velinska 4, Petersen 2, one each for Rideec, Grove,
  Jackson, Bax, Spande, Pelling.

**René Zandbergen**: praises it; asks for a maintained top ten; adds **BAV Vat. lat. 14935** (Ponzi: France, c. 1450;
8 features = 40%). Defends treating the pages as a zodiac against O'Donovan (Sniezynska-Stolot, Schaefer, Brumbaugh,
D'Imperio/Panofsky; a folio with the two missing signs was cut out; each Aries/Taurus page is half a sign by the count
of figures; the "goats" lack beards and upturned tails).

**Marco Ponzi (MarcoP)**: Taurus horns like the Voynich in Cpg 298, Cpg 148, Pal. lat. 1369, Vat. lat. 14935, 2° Cod.
ms. 578; BSB Clm 14456 (St Emmeram, Regensburg, 9th c.) zodiac wheel for Taurus and Leo; Walters W.734 Hyginus
(France, 12th c., f. 10v), a Leo with protruding tongue, curled tail and claws, which Worley calls "the best example
found so far"; Oxford MHS astrolabe 37148 (Cairo? 1227/8), Aries as a goat. His defence of the zodiac reading: it
explains the order and the subjects, and it is falsifiable.

**D.N. O'Donovan**: the main dissent. The series is not a zodiac (ten emblems, doubled goats and bulls); the feature
choice is subjective ("Morey method"); Sephardic, North African, Byzantine and Coptic material is under-sampled; the
Libra scales are of a North African demountable type; the Leo is a spotted, maneless cat with Achaemenid/Hellenistic
ancestry; the month names are later additions. Her own view: made c. 1427-8 in Padua or the Veneto from much older
matter; emblem forms from 10th-c. Fleury/Picardy.

**Koen Gheuens**: likes the sample size; the zodiac reading is assumed, and features such as the duplicate animals were
left out, which would lower European scores. **VViews**: English additions, Morgan M.941 (almanac, 1433, human archer),
Morgan M.700, Bodleian Rawl. D. 939 and Auct. D. inf. 2. 11 (Capricorn as a goat eating a plant, a possible source of
the grazing "Aries"), Ashmole 210; a Taurus-at-manger parallel in Nativity scenes (Très Riches Heures),
https://voynichviews.wordpress.com/2016/12/07/the-voynich-taurus/ . **Don of Tallahassee**: the closest match for each
sign comes from a different source and region, so the cycle may be an amalgam; four-footed Scorpio mostly French and
English. **Derek Vogt**: the twisted, upright Taurus horns (also in Cpg 298). **Sam G** (via Ponzi): Greek-pottery
frames for the Pisces border. **Peter**: more Scorpios (BL Lansdowne 383, Add. 50000).

### The table as CSV (cleaned from the Google Sheets export, fetched 15 Dec 2026)

Header row rebuilt from the sheet's two spaced-out header rows; cell values untouched (1 = feature present as in the
Voynich zodiac, 0 = absent, empty = could not be determined); `notes`, `proposed_by` and `web_link` are Ponzi's.
Row 1 is the Voynich manuscript itself. 131 data rows.

```csv
source,Pisces_cord,Aries_bush,Aries_grazing,Taurus_well,Gemini_male&fem,Gemini_dressed,Gemini_embrace,Cancer_double,Cancer_lobster,Leo_tail,Leo_no.mane,Virgo_no.wings,Virgo_stand,Virgo_no.scythe,Virgo_spica,Libra_no.person,Scorpio_4.legs,Scorpio_tail.loop,Sagitt_human,Sagitt_crossbow,pct,notes,proposed_by,web_link
"Voynich Manuscript, 1404-1438",1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,100%,f70v-73v - Beineke MS 408,,https://www.jasondavies.com/voynich/#f70v2_f70v1/0.5/0.218/3.00
"Oesterreich. Nationalbibl. cod.1842, Breslau(Wroclaw), Poland, 1385-1405",,,,,1,1,1,,,,,1,0,1,1,0,,,1,1,80%,Horae canonicae in Polonia Scriptae - only images of 5 signs are available,,http://stephenbax.net/wp-content/uploads/2015/09/1395poland.jpg
"Heidelberg, ms Cod. Pal. Germ. 298, Bavaria, Germany, 1400-1450",1,0,0,0,1,0,1,0,1,1,0,1,1,1,1,1,1,1,1,1,70%,f142-149,Darren Worley,http://digi.ub.uni-heidelberg.de/diglit/cpg298/0001/thumbs?sid=89066986cf4857fd811293ae9e0dabe7#/current_page
"Graz MS 286, Seckau, Austria, 1160-1170",0,1,1,0,0,1,1,0,1,1,0,1,1,1,0,1,1,1,1,0,65%,"Graz Ms. 286 (Brevier, Chorherrenstift Seckau, 15. Jh.)",,http://143.50.26.142/digbib/handschriften/Ms.0200-0399/Ms.0286/index.html
"Soissons Cathedral stained glass, Northern France, 1200 ca",1,1,1,0,0,0,1,0,1,1,0,1,0,1,1,1,0,1,1,0,60%,,Diane O'Donovan,https://inventaire.picardie.fr/img/55c866a8-4ed1-4b58-b843-9f93ff1cf887
"Strasbourg Cathedral reliefs, Alsace, France, 1280 ca",1,1,1,0,0,1,1,0,1,1,0,1,1,1,1,0,0,0,1,0,60%,Right portal of the western facade of Notre-Dame de Strasbourg - photographs of three of the signs needed - sagittarius on http://ernest.muller.free.fr/,,https://commons.wikimedia.org/wiki/Category:Right_portal_of_the_western_facade_of_Notre-Dame_de_Strasbourg
"Heidelberg, Cod. Pal. germ. 148, Biblia pauperum, S. Germany, 1430-1450",1,0,0,0,1,1,1,0,0,0,0,1,1,1,1,1,0,0,1,1,55%,,Ellie Velinska,http://digi.ub.uni-heidelberg.de/diglit/cpg148/0022
"Morgan MS M.280, Augsburg, Germany, 1235-1250 ca",1,0,0,0,1,1,1,0,1,0,0,1,1,1,0,1,1,1,0,0,55%,,,http://ica.themorgan.org/manuscript/page/19/77018
"Morgan, MS G.73, Psalter, Franconia, Germany, 1250 ca",1,0,0,0,1,1,1,0,1,0,1,1,1,1,0,1,0,0,1,0,55%,,,http://ica.themorgan.org/manuscript/page/2/77062
"Cod. Bodmer 30, South Germany, 1200 ca",1,0,0,0,0,1,,0,1,0,1,1,1,1,0,1,0,1,1,0,53%,"Southern Germany · about 1200 / 13th/14th centuries Calendarium (Prayer calendar), Latin",,http://www.e-codices.unifr.ch/en/list/one/fmb/cb-0030
"Cod. Sang. 402, Basel, Switzerland, 1300-1399",,0,0,0,1,1,1,0,1,1,1,1,1,1,0,1,0,0,0,0,53%,"St. Gallen, Stiftsbibliothek, Cod. Sang. 402: Roman Breviary for Sundays and feast days",,http://www.e-codices.unifr.ch/en/list/one/csg/0402
"Deutscher Kalender, 2° Cod. ms. 578, S. Germany, 1474-5",,0,0,0,1,0,0,0,1,1,0,1,1,1,0,1,0,1,1,1,53%,"Deutscher Kalender, Southern Germany, 1474-1475 – Ludwig-Maximilians University Library – 2° Cod. ms. 578",Darren Worley,https://epub.ub.uni-muenchen.de/14932/
"Mahzor - ms Dresden A.46.a, South Germany, 1290",0,0,0,0,1,1,1,0,1,0,1,1,1,1,1,0,1,0,0,0,50%,,,http://digital.slub-dresden.de/werkansicht/dlf/10947/267/0/?tx_dlf%5Bpointer%5D=20
"Ms BSB Cgm 7269, Konstanz, Switzerland, 1463",0,0,0,0,1,0,1,0,1,0,0,1,1,1,1,1,0,0,1,1,50%,f1-24 - Planeten-Buch -,Rene Zandbergen,http://daten.digitale-sammlungen.de/~db/ausgaben/thumbnailseite.html?fip=193.174.98.30&id=00084539&seite=3
"Notre Dame de Paris, Portal of the Virgin reliefs, France, 1210-1229",1,1,0,0,0,1,1,0,1,1,0,1,1,1,1,0,0,0,0,0,50%,http://1.bp.blogspot.com/-nyEFsotQ-O0/T3caE5PP4WI/AAAAAAAAAME/0HQoi9ebDlo/s1600/Notre_Dame_Paris_zodiaque_vierge.jpg,,aqua-permanens.blogspot.com/2011/01/perotinussederunt-principes-notre-dame.html
"Notre Dame de Paris, West Rose Window stained glass, France, 1220 ca",1,1,0,0,0,1,1,0,1,1,0,1,1,1,1,0,0,0,0,0,50%,Taurus is a XVI century replacement. Other signs might have been heavily restored,,http://cathedrale.gothique.free.fr/Notre-Dame_de_paris.htm
"Thurgau ms Y 24, Burgundian Breviary, France, 1400 ca",1,0,0,0,1,1,1,0,1,1,0,1,1,1,1,0,0,0,0,0,50%,,,http://www.e-codices.unifr.ch/en/thumbs/kbt/y024/Sequence-926
"Walters Manuscript W.37, Book of Hours, Liege, Belgium, 1300-1310",1,0,0,0,1,0,1,0,1,1,0,1,1,1,1,1,0,0,0,0,50%,,,https://www.flickr.com/photos/medmss/albums/72157640123124924
"Mahzor Hungarian Academy of Sciences MS A 384, S. Germany, 1320 ca",1,0,0,,0,1,0,0,0,0,1,1,1,1,1,,1,0,,0,47%,Hebraic manuscript,,http://kaufmann.mtak.hu/en/ms384/ms384-142v.htm
"Klau Library, sefer evronot [906], Germany, 1664",0,0,0,0,,0,1,0,1,0,0,1,1,1,1,0,1,1,1,0,47%,circle arranged according to planetary rulership,,http://www.tabletmag.com/jewish-news-and-politics/65141/about-time#wCZHsMElOtixhYOi.32
"Lund Astronomical Clock, Lund, Sweden, 1424 ca",0,0,0,0,1,1,1,0,1,1,0,1,1,1,0,0,0,0,1,,47%,,Darren Worley,https://upload.wikimedia.org/wikipedia/commons/3/3b/Lund_astronomical_clock.jpg
"Madrid INC 2729 (printed), Spain, 1492",0,0,1,0,,0,1,0,1,1,0,1,1,1,1,1,0,0,0,0,47%,"19. Repertorio de los tiempos [Texto impreso]. Li, Andrés de s. XVI - Planets and signs from p.11 - first printed in Zaragoza in 1494 by Pablo Hurus, a German from Constance, who set up a successful printing business in Aragon",,http://bdh-rd.bne.es/viewer.vm?id=0000177079&page=1&search=astrologia&lang=es&view=main
"Morgan MS M.700, Book of Hours, Oxford?, England, 1325-1330 ca",1,0,0,,0,1,0,1,0,0,1,1,1,1,1,0,0,1,0,0,47%,"Koseleff ""Two Unusual Calendar Cycles""",,http://ica.themorgan.org/manuscript/133201
"Astrol. Sammelhandschrift (Cod. 5327 Han), S.Germany, 1469?",0,0,0,0,1,0,1,0,1,1,0,1,0,1,0,1,0,0,1,1,45%,"Astrologische Sammelhandschrift (Cod. 5327 Han), S.Germany E. Swabia, 1469? – Fugger-Bibliothek",Darren Worley,http://goo.gl/slJKSj
"Rome, BAV, ms Pal lat. 1369, Astrological miscellany, S. Germany, 1444",0,0,0,0,1,1,1,0,1,0,0,1,1,1,1,1,0,0,0,0,45%,,Rene Zandbergen,http://goo.gl/xWQVJH
"Tres Riches Heures du Duc de Berry, France, 1412-16",1,0,0,0,1,0,1,0,0,1,0,1,1,1,1,1,0,0,0,0,45%,The signs appearing in the almond frame of the Zodiac Man page (f14v) were analyzed,J.K. Petersen,https://upload.wikimedia.org/wikipedia/commons/7/76/Anatomical_Man.jpg
"Wellcome Library, London, MS 49, Apocalypse, Germany, 1420-1430",0,0,0,0,0,1,1,0,1,1,0,1,1,1,0,1,0,0,1,0,45%,zodiac man,,http://wellcomeimages.org/indexplus/image/L0051271.html
"Sagra di San Michele, portal reliefs, Piedmont, Italy, 1100-1199",1,0,0,0,0,1,1,0,0,1,0,1,1,1,1,1,0,0,0,0,45%,,,http://www.medioevo.org/artemedievale/Pages/Piemonte/Sacra.html
"Sefer Evronot MS 2540, Central Europe, 1631",0,0,0,0,,0,1,0,1,,0,1,1,1,1,1,1,0,0,0,44%,"Central Europe 1631 - Sefer Evronot - Hebrew ; Ashkenazic semi-cursive script. New York, Jewish Theological Seminary Library, MS 2540. Zodiac ""wheel"" sorted by planet rulership. image 122",,https://it.pinterest.com/pin/518265869597768414/
"Trinity Chapel floor medallions, Canterbury, England, 1200-1299",1,1,0,0,0,,1,0,0,0,,1,1,1,1,0,1,0,0,0,44%,,,http://www.paradoxplace.com/Photo%20Pages/UK/Britain_South_and_West/Canterbury_Cathedral/
"Eglise St-Lazare reliefs, Avallon, Burgundy, France, 1100-1199",,0,0,0,,0,1,0,0,1,0,1,1,1,,0,1,1,0,,44%,,,http://www.paradoxplace.com/Photo%20Pages/France/Burgundy%20Champagne/Avallon/Avallon.htm
"Nat. Lib. of Medicine ms 9409277, Wonders of creation, Iran, 1537-1538",0,,,,0,1,1,,,0,1,1,0,1,1,,0,0,0,0,43%,,,https://ceb.nlm.nih.gov/proj/ttp/flash/qazwini/qazwini.html
"Modena ms Lat.209, De Sphaera, Lombardy, Italy, 1470 ca",0,0,0,0,,0,0,0,1,1,0,1,1,1,1,1,0,0,1,0,42%,"Produced for the Sforza family, Dukes of Milan, possibly by Cristoforo De Predis",Rupert Rideec,http://bibliotecaestense.beniculturali.it/info/img/mss/i-mo-beu-alfa.x.2.14.pdf
"Berlin Regimen Sanitatis Ms.germ.fol.1191, Alsace, France, 1450-1460",1,1,0,0,,,,0,1,0,0,,,,,,0,0,1,1,42%,"a few stars in the illustrations - I considered the zodiac sequence in the initial folios; Gemini, Virgo, Libra missing",Darren Worley,https://www.wdl.org/en/item/7493/view/1/10/
"Amiens Cathedral reliefs, Picardie, France, 1250 ca",1,1,0,0,1,1,0,0,0,0,0,1,1,1,1,0,0,0,0,0,40%,Portal St. Firmin,,https://astrologyandart.wordpress.com/2014/05/04/zodiac-signs-at-amiens-cathedral/
"Bibliothèque de Rennes Métropole MS 1834, Bretagne, France, 1400-1450",0,1,0,0,1,0,0,0,1,0,0,1,1,1,1,0,1,0,0,0,40%,Livre d'heures de Jean de Montauban,,http://www.bibliotheque-rennesmetropole.fr/collections/patrimoine/la-galerie-des-tresors/les-heures-de-montauban/
"BNF ms Latin 7351, Liber Albandini, France, 1300-1399",1,0,0,0,0,0,1,1,1,0,0,0,1,1,1,0,1,0,0,0,40%,ff37 ff,Ellie Velinska,http://gallica.bnf.fr/ark:/12148/btv1b52000980p/f107.item.zoom
"Cambridge ms D 6, MRJ 81, England, 1250 ca",1,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,1,1,0,0,40%,"Calendar; Horae, Psalter etc",Ellie Velinska,http://www.joh.cam.ac.uk/library/special_collections/manuscripts/medieval_manuscripts/medman/D_6.htm
"Iatromathematisches Hausbuch, Pal.Germ 291, Bavaria, Germany, 1477",1,0,0,0,0,0,0,0,1,1,0,1,0,1,0,1,0,0,1,1,40%,"Iatromathematisches Hausbuch, Bavaria, 1477 – Universitätsbibliothek Heidelberg – Cod. Pal. germ. 291 - f1r - f18v",Darren Worley,http://digi.ub.uni-heidelberg.de/diglit/cpg291/0044/image?sid=5b03b9260228027929eb818b7333a671
"Madrid Ms 9267, Ludovici de Angulo De figura, Spain?, 1456",1,0,0,0,0,1,0,0,1,1,0,0,1,1,1,1,0,0,0,0,40%,Ludovici de Angulo natione hispani De figura seu imagine mundi...perfectus fuit ... in civitate Lugdunesi (h. 139r) - written in Lyon? Zodiac and decans from f94v /p.201,,http://bdh-rd.bne.es/viewer.vm?id=0000011835&page=1&search=astrologia&lang=es&view=main
"Missal, Getty Ms 34, Bologna, Italy, 1389-1404",0,0,0,0,1,1,1,0,1,0,0,1,1,1,0,1,0,0,0,0,40%,"Missal Master of the Brussels Initials (Italian, active about 1389 - 1410) Italian, Bologna, Emilia-Romagna, Italy (Place created), between 1389 and 1404 ff1-6",,http://www.getty.edu/art/collection/objects/1506/master-of-the-brussels-initials-missal-italian-between-1389-and-1404/
"Morgan Lib Ms M 103, Psalter, England, 1250 ca",1,0,0,0,,,,,,0,0,1,1,1,0,0,1,1,0,0,40%,"The Morgan Library & Museum - Psalter England, Reading, ca. 1250 MS M.103 ff1-8",,http://ica.themorgan.org/manuscript/thumbs/77043
"Rothschild Mahzor, JTS MS 8892 f5r, Florence, Italy, 1490",1,0,0,0,1,0,1,0,0,0,0,1,1,1,1,1,0,0,0,0,40%,Hebraic mahzor manuscript - zodiac wheel,,http://www.jtslibrarytreasures.org/viewer/zifthumbs.php?image=images/MS-8892_005r&thumbs=rothschild#
"Morgan Book of Hours, MS G.1, Loire, France, 1475 ca",0,0,0,0,0,0,1,0,1,0,0,1,1,1,1,1,1,0,0,0,40%,great scorpio and libra,J.K.Petersen,http://ica.themorgan.org/manuscript/page/1/76958
"British Library, ms Arundel 60, Winchester, S. England, 1073 ca",1,0,0,0,0,1,0,0,0,1,0,1,1,1,1,0,0,1,0,0,40%,sagittarius fighting scorpio,,http://www.bl.uk/catalogues/illuminatedmanuscripts/record.asp?MSID=8761
"History of Science Museum, Abd al-Karim astrolabe, Egypt, 1227-1228",1,0,0,0,,1,1,1,0,0,1,,,,,,0,0,0,,38%,a few signs are unreadable,,http://www.mhs.ox.ac.uk/collections/imu-search-page/record-details/?TitInventoryNo=37148&irn=2110
"Morgan Library MS M.756, Cuerden psalter, Oxford, England, 1270 ca",,0,0,0,1,0,0,0,1,1,0,1,1,1,1,0,0,0,0,0,37%,,,http://ica.themorgan.org/manuscript/page/1/141476
"Otranto Cathedral mosaics, Southern Italy, 1163-1165",0,0,0,0,,0,0,0,0,0,1,1,1,1,1,1,0,1,0,0,37%,,Timothy P. Grove,https://www.lessingimages.com/search.asp?a=1&kc=20202020449F&kw=MOSAIC%2C+OTRANTO&p=1&ipp=
"Fernando Gallego, ceiling of the Salamanca Library, Spain, 1486 ca",,,,,,,,,,0,0,0,1,1,1,1,0,0,0,0,36%,only five signs survive: Leo - Sagittarius,,https://commons.wikimedia.org/wiki/File:El_Cielo_de_Salamanca._Fernando_Gallego..tif
"Met Museum, Brass Inkwell, Iran, 1200-1250",,,,,0,1,0,0,0,0,1,1,0,1,1,0,,,0,0,36%,"Credit Line: Harris Brisbane Dick Fund, 1959 Accession Number: 59.69.2a, b",,http://www.metmuseum.org/collection/the-collection-online/search/451491
"Wooden Ceiling, Chodorow Synagogue, western Ukraine, 1651",0,0,0,0,,1,1,0,1,0,0,,,,,1,1,0,,0,36%,,Darren Worley,http://madaboutjews.tumblr.com/image/55697489318
"BnF, ms Latin 7028, f.54, Italy, 1000-1099",0,0,0,0,0,0,1,0,0,1,1,1,1,1,1,0,0,0,0,0,35%,"incipit:secundum philosophorum deliramenta - Italie, XI siecle BnF, Manuscrits, Latin 7028, zodiac wheel f 54",,http://expositions.bnf.fr/globes/bornes/itz/13/02.htm
"British Library, ms Arundel 251, Germany, 1400-1499",0,0,0,0,0,1,0,0,1,0,0,1,0,1,0,1,0,1,1,0,35%,Zodiac Man diagram,,http://www.bl.uk/catalogues/illuminatedmanuscripts/ILLUMIN.ASP?Size=mid&IllID=3031
"Mantua Astronomical Clock, Mantua, Italy, 1473",1,0,0,0,1,0,0,0,1,0,0,1,0,1,1,1,0,0,0,0,35%,,,http://www.osservatoriogalilei.com/home/index.php/rirorse/censimento-meridiane/405
"Metropolitan Museum, Al-Sufi ms Rogers Fund, 1913, Iran, 1450-1499",1,0,0,0,0,1,0,1,0,0,0,1,1,1,0,1,0,0,0,0,35%,,,http://metmuseum.org/collection/the-collection-online/search/446297
"Ms. Rh. 172, Aurora Consurgens, St. Gall, Switzerland, 1450 ca",0,0,0,0,0,0,1,0,1,0,0,1,0,1,1,1,0,0,1,0,35%,"Manuscript Zürich, Zentralbibliothek, Ms. Rh. 172 Parchment · 100 ff. · 20.4 x 13.9 cm · St. Gall · 15th century - Aurora consurgens",David Jackson,http://www.e-codices.unifr.ch/en/zbz/Ms-Rh-0172/11r-23
"Padua Salone fescos, Veneto, Italy, 1425-40",1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,1,0,0,0,0,35%,"Original frescos by Giotto destroyed by a fire in 1420. Refrescoed by Nicolò Miretto and Stefano da Ferrara, working from 1425 to 1440.",,http://archive.oapd.inaf.it/MOSTRA/G0000SAL.HTM
"Pierpont Morgan Library, MS M. 511, Calendar, Bologna, Italy, 1324-1328",0,1,0,0,1,1,0,0,0,0,0,1,1,1,0,1,0,0,0,0,35%,"duplicated signs: Aires, Taurus...",Ellie Velinska,http://ica.themorgan.org/manuscript/page/1/85704
"Pierpont Morgan Library, MS M. 75, Breviary, Paris, France, 1350 ca",1,0,0,0,0,0,0,0,1,0,0,1,1,1,1,0,1,0,0,0,35%,,,http://ica.themorgan.org/manuscript/thumbs/77086
"S.Miniato marble floor, Florence, Italy, 1207",0,0,0,0,1,1,1,0,0,0,0,1,1,1,1,0,0,0,0,0,35%,mosaic zodiac wheel,,http://www.museumsinflorence.com/musei/san_miniato.html
"Horae BNF NAL 3191, Poitiers, France, 1455-1460",0,0,1,0,,0,0,1,1,0,0,1,1,1,,0,0,0,0,0,33%,"Bibliothèque nationale de France, Département des manuscrits, NAL 3191 Horae ad usum Pictaviensem Auteur : BERNARDUS CLARAEVALLENSIS (s.). . 1455-1460",,http://gallica.bnf.fr/ark:/12148/btv1b6000442d/f9.item
"Rabano Mauro, De Universo manuscript, Montecassino, Italy, 1022-1035",,0,0,0,0,1,,0,0,1,0,1,1,1,1,0,0,0,0,0,33%,zodiac wheel,,http://images.alinari.it/img/480/RVA/RVA-S-008994-0001.jpg
"Tempio Malatestiano reliefs, N. Italy, 1449-57",1,0,0,0,,,1,0,0,0,0,1,1,1,1,0,0,0,0,0,33%,Rimini. Agostino Di Duccio (leo appears in the archway at the entrance of the Zodiac chapel),,http://goo.gl/L1K8XX
"Trivulzio Tapestries, Lombardy, Italy, 1503-9",1,0,0,0,,0,,0,0,1,0,0,1,1,1,1,0,0,0,0,33%,"The so-called Trivulzio tapestries (1503-1509), were created for Gian Giacomo Trivulzio upon drawings by Bramantino. Now in Castello Sforzesco, Milan",,https://it.wikipedia.org/wiki/Arazzi_Trivulzio
"BNF ms Francais 9140, de proprietatibus rerum, Ahun, France, 1480",1,0,0,0,,0,1,0,1,0,0,1,0,1,,1,0,0,0,0,33%,zodiac wheel f169,,http://mandragore.bnf.fr/jsp/feuilleterNoticesImageArk.jsp?id=45472
"Astrological Manuscript, Georgia, 1200 ca",0,0,0,,0,1,1,0,0,0,1,1,0,1,1,0,0,0,0,0,32%,,,https://www.youtube.com/watch?v=6H9C7037kEc&feature=share
"Beit Alpha Synagogue mosaic, Israel, 500-599",0,0,0,0,,1,0,0,0,0,1,1,1,1,0,0,0,0,1,0,32%,,Diane O'Donovan,https://commons.wikimedia.org/wiki/File:Beit_Alpha.jpg
"Bodleian Library, Opp.161, Mahzor, Germany, 1342",0,0,0,0,0,1,0,0,0,0,1,1,,1,0,1,1,0,0,0,32%,zodiac wheel,,https://it.pinterest.com/pin/518265869594870539/
"British Museum, silver pen-box 1891,0623.5, Iran, 1281",,1,0,0,0,1,0,0,0,0,1,1,1,0,1,0,0,0,0,0,32%,zodiac signs in medallions on top of the lid,,http://www.britishmuseum.org/research/collection_online/collection_object_details.aspx?objectId=238901&partId=1
"Morgan Library, Almanac and calendar, MS M.941, England, 1433",1,0,0,0,,0,0,0,0,0,0,1,1,1,1,0,0,0,1,0,32%,zodiac man,,http://ica.themorgan.org/manuscript/page/4/145540
"Basel F.III 15a, De Rerum Natura, Ireland, 800 ca",0,0,0,0,0,1,0,0,0,0,1,1,1,1,1,0,0,0,0,0,30%,zodiac wheel,Diane O'Donovan,https://it.pinterest.com/pin/518265869599539660/
"BNF Arabe 2583, Kitâb al-Mawalid, Egypt, 1480 ca",0,1,0,0,0,1,0,0,0,0,1,1,1,0,1,0,0,0,0,0,30%,from a Persian original,,http://bibliodyssey.blogspot.com/2006/12/persian-zodiac.html
"BnF ms FR 135, France, 1400-1499",0,0,0,0,0,0,1,0,1,0,0,1,1,1,1,0,0,0,0,0,30%,"BnF FR 135, fol. 285. Bartholomeus, Anglicus - diagram of the four elements",,http://nossl.demo.logilab.fr/biblissima/id/Manuscript/Mandragore/823
"BNF ms Gr. 2243, Dynameron, Greece, 1339",1,0,0,0,0,1,0,0,0,0,1,1,0,1,1,0,0,0,0,0,30%,,,http://expositions.bnf.fr/globes/bornes/itz/13/03.htm
"Cod. Sang. 827, Lake Constance, Switzerland, 1425ca",0,0,0,0,0,0,0,0,1,0,0,1,0,1,0,1,0,0,1,1,30%,p17-18,Rene Zandbergen,http://www.e-codices.unifr.ch/en/csg/0827/17/0/Sequence-674
"Morgan Lib MS M.785, Abu Ma'shar, Bruges, Belgium, 1402 ca",1,0,0,0,0,1,0,0,0,1,0,0,1,1,1,0,0,0,0,0,30%,,,http://ica.themorgan.org/manuscript/thumbs/144038
"OS 1033, wood engravings, Basel, Switzerland, 1430",0,0,0,0,0,0,0,0,1,0,0,1,1,1,0,1,0,0,1,0,30%,"Dieter Blume dates to 1430 the Children of the Planets wood engravings in Schweinfurt Bibliothek Otto Schäfer OS 1033: Planetenbuch deutsch, Basel",,http://bildsuche.digitale-sammlungen.de/index.html?c=viewer&bandnummer=bsb00039824&pimage=11
"Paris BNF, ms Latin 7330, Georgius Zothorus,Sicily, Italy, 1230 ca",1,0,0,0,0,1,0,0,0,0,0,1,1,1,1,0,0,0,0,0,30%,,,http://gallica.bnf.fr/ark:/12148/btv1b9068290j
"Royal 19 C.I, South. France, 1300-1325",1,0,0,0,0,0,1,0,1,0,0,1,0,1,1,0,0,0,0,0,30%,"f37 Zodiac wheel - Occitan - Author:Matfre Ermengaud, Title:Breviari d'Amor, Origin:France, S. (Toulouse?), Date:1st quarter of the 14th century, Language:French (Occitan) (Provencal), Script:Gothic - an enciclopedic poem",Stephen Bax,http://www.bl.uk/catalogues/illuminatedmanuscripts/record.asp?MSID=8564&CollID=16&NStart=190301
"Glasgow Univ. Lib. MS Hunter 229, Hunterain Psalter, England, 1170 ca",1,0,0,0,0,1,0,0,0,0,0,1,1,1,1,0,0,0,0,0,30%,double-faced cancer,,http://special.lib.gla.ac.uk/exhibns/psalter/psalterindex.html
"Circular seal with a zodiac, Afghanistan, 1150 ca",,0,0,0,,1,,0,0,0,1,1,0,0,1,1,0,0,0,0,29%,,,http://www.britishmuseum.org/research/collection_online/collection_object_details.aspx?objectId=3236510&partId=1
"Metropolitan Museum, Stonepaste Bowl, Kashan, Iran, 1200-1299",0,,0,0,0,1,0,0,0,1,1,1,0,0,1,0,0,0,0,,28%,,,http://www.metmuseum.org/collection/the-collection-online/search/447958
"San Isidoro reliefs, Northern Spain, 1000-1099",0,,0,0,,1,0,0,0,0,0,1,0,1,1,0,1,0,0,0,28%,Tímpano de la Puerta del Cordero.,,https://es.wikipedia.org/wiki/Bas%C3%ADlica_de_San_Isidoro_de_Le%C3%B3n#T.C3.ADmpano_del_Cordero
"Metropolitan Museum, engraved brass basin, Egypt or Syria, 1300 ca",0,0,0,0,0,1,0,0,0,,1,1,0,1,1,0,0,0,,0,28%,goat like aries,,http://www.metmuseum.org/collection/the-collection-online/search/444553
"Montecassino Cod.132, Rabanus Maurus, De Rerum Naturis, S.Italy, 1032",0,0,0,0,0,1,0,0,0,,1,1,,1,0,0,0,0,1,0,28%,human sagittarius (year with months),,http://goo.gl/xswyB4
"Walters Museum 54523, brass bucket, Iran, 1100-1199",,,,0,,,,0,0,1,1,1,,,,0,0,0,0,0,27%,leo's tongue - see also wikimedia,,http://art.thewalters.org/detail/27211/bucket-with-designs-of-roundels-and-the-zodiac/
"BNF 2754, ""Catalan Atlas"", Northern Spain, 1375",0,0,0,0,,1,0,0,0,0,0,1,1,1,1,0,0,0,0,0,26%,Double page diagram with houses of the moon,,http://gallica.bnf.fr/ark:/12148/btv1b55002481n/f4.item.zoom#
"Dodechedron, BNF Fr 14771, Southern France, 1301-1400",1,0,0,0,,0,0,0,0,0,1,1,0,1,1,0,0,0,0,0,26%,"Dodechedron ou [ livre de sorts ] - Date d'édition : 1301-1400 Type : manuscrit Langue : Provençal ancien Source : Bibliothèque nationale de France, Département des manuscrits, Français 14771",,http://gallica.bnf.fr/ark:/12148/btv1b9061575q/f11.item.r=14771#
"Horoscope of Prince Iskandar, Iran, 1411",0,0,0,0,0,1,0,0,0,,1,1,1,0,1,0,0,0,0,0,26%,"Wellcome Library, London, Or MS PER 474, Slide number 8912 and MS 474",,http://wellcomeimages.org/indexplus/image/L0015229.html
"Leiden Aratea, Lorraine, France, 830-840",,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,0,0,0,0,26%,"Aratea Leiden, Universiteitsbibliotheek, ms Voss. lat. Q79, 830-40 fol.93v",,https://commons.wikimedia.org/wiki/File:Aratea_93v.jpg
"MS. Bodl. Or. 133, Arabic, Iraq, 1390-1450",0,0,0,,0,1,0,0,0,0,1,1,0,0,1,1,0,0,0,0,26%,f2b-f21b - Kitab al-Bulhān (Book of Wonders. p18-p58. Notice the Voynichese type writing on p73-79),,http://bodley30.bodley.ox.ac.uk:8180/luna/servlet/view/search?q=Shelfmark=%22MS.%20Bodl.%20Or.%20133%22
"Albumazar, British Library MS Sloane 3983, Netherlands, 1325-1375",,0,0,0,0,1,0,0,0,0,0,0,1,1,1,,0,0,,,25%,full page illustrations f2v-f24,,http://www.bl.uk/catalogues/illuminatedmanuscripts/record.asp?MSID=7959&CollID=9&NStart=3983
"Ashmolean Mus., Jar with epigraphic band, EA1956.58, Iran, 1200-1250",0,0,0,0,0,1,0,0,0,0,1,1,0,1,1,0,0,0,0,0,25%,,,http://jameelcentre.ashmolean.org/collection/921/object/10920
"BNF ms Arabe 5036, Al-Sufi, Samarqand, Uzbekistan, 1430-1440",1,0,0,0,0,0,0,1,0,0,0,0,1,1,0,1,0,0,0,0,25%,,,http://www.atlascoelestis.com/ulug%20zodiacali.htm
"British Museum, brass pen-box 1884,0704.85, Mosul, Iraq, 1230-1250",0,0,0,0,0,1,0,0,0,0,1,1,0,1,1,0,0,0,0,0,25%,,,http://www.britishmuseum.org/research/collection_online/collection_object_details.aspx?objectId=239043&partId=1
"Bronze Mirror, Louvre Museum, Seljuq, Iran, 1100-1199",,0,0,0,,,0,0,0,0,1,1,1,,,0,,,0,,25%,,,https://commons.wikimedia.org/wiki/File:Magical_mirror_Louvre_AA10.jpg
"Chhatrapati Shivaji Maharaj Vastu Sangrahalaya, Akbar Shield, India, 1581",0,0,0,0,0,1,1,0,0,0,0,1,0,1,0,1,0,0,0,0,25%,,,https://www.flickr.com/photos/301202/15123788970/
"Metropolitan Museum, brass Ewer base, 91.1.530, Iran, 1200-1250",0,0,0,0,0,1,0,0,0,0,1,1,1,0,1,0,0,0,0,0,25%,,,http://www.metmuseum.org/collection/the-collection-online/search/444532
"Michael of Rhodes, Venice, Italy, 1434",0,0,0,0,0,0,0,0,1,0,0,1,1,1,0,0,0,0,1,0,25%,Zodiac Man diagram,,http://brunelleschi.imss.fi.it/michaelofrhodes/manuscript/page_103b.html
"Pierpont Morgan Library, MS. G.14, Book of Hours, Italy, 1475",1,0,0,0,0,0,1,0,0,0,0,0,1,1,1,0,0,0,0,0,25%,,,http://www.britannica.com/topic/zodiac/images-videos/Pisces-illumination-from-a-Book-of-Hours-Italian-1475-in/6939
"Topkapi Sarayi Muzesi. Manuscript. H1703, Turkey, 1600 ca",0,0,0,0,0,1,0,0,0,0,1,1,0,1,1,0,0,0,0,0,25%,,,https://www.pinterest.com/pin/418975571557247612/
"Vaso Vescovali, Herat, Iran, 1200 ca",0,0,0,0,0,1,0,0,0,0,1,1,1,0,1,0,0,0,0,0,25%,"A lidded bowl of high tin bronze, engraved and inlaid with silver. From Khurasan, possibly Herat (modern Afghanistan), around AD 1200",,http://www.jstor.org/stable/20752443
"Walters Ms. W.593, Wonders of creation, Turkey, 1500-1599",0,1,0,0,0,1,0,0,0,0,1,1,0,0,1,0,0,0,0,0,25%,,,http://www.thedigitalwalters.org/Data/WaltersManuscripts/html/W593/description.html
"BNF ms Latin 7331, georgius zothorus, liber astrologiae, France, 1450 ca",1,0,0,0,0,1,0,0,0,1,0,0,1,1,0,0,0,0,0,0,25%,,,http://mandragore.bnf.fr/jsp/AfficheNoticeManArk.jsp?id=1905
"Walters Museum 54.453, brass vase, Khorasan, Iran, 1200 ca",,,,0,0,1,0,0,0,0,1,1,0,0,1,0,0,0,0,,25%,,,http://art.thewalters.org/detail/40304/vase/
"Louvre Museum, metal ewer OA 5548, Iran, 1200 ca",,,,,0,,0,0,0,0,1,1,1,0,,0,0,0,0,,23%,"Aiguière au zodiaque fin du 12e - début du 13e s. Iran, Khurasan",,http://cartelfr.louvre.fr/cartelfr/visite?srv=car_not_frame&idNotice=34124
"Fountain reliefs, Perugia, Central Italy, 1275-8",0,0,0,0,,0,,0,0,0,0,1,1,1,0,1,0,0,0,0,22%,"zodiac sign appear in the top-right corner of the ""labors of the months"" reliefs",,https://it.wikipedia.org/wiki/Fontana_Maggiore
"British Lib, ms Harley 7182, Ptolemy cartography, Florence, Italy, 1450-1475",0,0,0,0,,0,0,0,0,0,0,1,1,1,,1,0,0,0,0,22%,each sign has a gilded star,,https://www.bl.uk/catalogues/illuminatedmanuscripts/record.asp?MSID=6385
"Brooklyn Museum, Copper Jug (Mashraba), Khurasan, Iran, 1200 ca",0,0,0,0,,1,,0,0,0,,1,0,,,1,0,0,0,,21%,Jug (Mashraba) with Human-Headed Inscription and Zodiac Signs,,https://www.brooklynmuseum.org/opencollection/objects/4899/
"Aion Mosaic, Sentinum, Central Italy, 200-250",0,0,0,0,,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,21%,Now in Glyptothek Munich,,https://commons.wikimedia.org/wiki/File:Aion_mosaic_Glyptothek_Munich_W504.jpg
"Berlin Zodiac Dish, Iran, 1563",0,0,0,0,0,1,0,0,0,0,1,1,0,0,1,0,0,0,0,0,20%,"Islamisches Museum, Berlin.",,https://www.pinterest.com/pin/518265869597632931/
"Matenadaran MS 3884, Armenia, 1461-1478",0,0,0,0,0,1,0,0,0,0,0,1,0,1,1,0,0,0,0,0,20%,,Thomas Spande (on Nick Pelling's blog),https://it.pinterest.com/zodiachistory/armenian-art/
"Met Museum, Rogers Fund, Jajarmi ms, Isfahan, Iran, 1340",,0,0,0,0,1,0,0,0,1,0,,,,,,,,,,20%,a single page,,http://www.metmuseum.org/collection/the-collection-online/search/447071
"Phanes Greco-Roman relief, Rome?, Italy, 100-200",0,0,0,0,0,0,1,0,0,0,0,1,1,1,0,0,0,0,0,0,20%,now in Modena,,http://www.tertullian.org/rpearse/mithras/display.php?page=cimrm695
"BAV Reg.lat.1283, Astromagia, Castile, Spain, 1276-84",,,,0,0,0,0,0,0,0,0,0,1,1,0,1,0,0,0,0,18%,Biblioteca Apostolica Vaticana Reg.lat.1283.pt.A - Alfonso X - Libro de Astromagia 1v/7v,Rene Zandbergen,http://digi.vatlib.it/view/MSS_Reg.lat.1283.pt.A/0012/thumbs?sid=df40fcf525beeea6f22714be59cd8761
"Svetitskhoveli Cathedral frescos, Georgia, 1300-1700",0,0,0,0,0,0,0,0,0,0,0,0,,0,1,1,0,0,1,0,16%,"Svetitskhoveli Cathedral, the date of the frescos is not clear",,https://www.pinterest.com/pin/518265869596991806/
"The Brooklin Museum, Divination Bowl, Iran, 1550 ca",0,0,0,0,0,1,0,0,0,0,,1,0,0,1,0,0,0,0,0,16%,,,https://www.khanacademy.org/humanities/art-islam/islamic-art-late-period/a/divination-bowl
"Vat. gr. 1291, Byzantine Ptolemy's Handy Tables, Turkey, 820 ca",1,0,0,0,0,0,1,0,0,0,0,0,0,1,,0,0,0,0,0,16%,written in Costantinople,Rene Zandbergen,http://www.voynich.nu/extra/vatg1291.html
"Alfonso X - Lapidario, Castile, Spain, 1270 ca",1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,15%,Alfonso X - Lapidario - Real Biblioteca del Monasterio del Escorial Ms. h-I-15,,http://www.cervantesvirtual.com/obra/lapidario-del-rey-d-alfonso-x-codice-original/
"Met Museum 91.1.604, Brass inlaid tray, Egypt, 1300 ca",0,0,0,0,0,1,0,0,0,,,1,0,,,0,,,0,0,14%,Accession Number: 91.1.604,,http://www.metmuseum.org/collection/the-collection-online/search/444604
"Sotheby's, brass jug, Mosul, Iraq, 1200-1250",,1,0,,,,,,,,,,,,,0,0,0,0,0,14%,two images: 1) Aries only; 2) Aquarius - Libra,,http://www.sothebys.com/en/auctions/ecatalogue/2013/arts-of-the-islamic-world-l13223/lot.116.html
"Metropolitan Museum, Brass Ewer, 44.15, Khurasan, Iran, 1180-1210",,0,0,0,0,1,0,0,0,0,1,,,,,0,0,0,0,0,13%,,,http://www.metmuseum.org/collection/the-collection-online/search/450513
"Probota Monastery, fresco, Romania, 1532",,0,0,0,,0,1,0,0,0,0,1,,0,0,,0,0,,0,13%,,,http://www.upm.ro/gidni/GIDNI-01/Lds/Lds%2001%2005.pdf
"Victoria & Albert Museum, divination bowl 779-1889, Iran, 1500-1599",0,0,0,,0,1,0,0,0,0,1,,,,,0,0,0,0,0,13%,,,http://collections.vam.ac.uk/item/O295592/divination-bowl-unknown/
"Wellcome Library, MS Persian 373, Iran, 1700 ca",,0,0,0,,,,,,1,0,,,,,0,0,0,,,13%,Images not linkable. Search 373,,http://wellcomeimages.org/
"Met Museum, Flask, Kashan, Iran, 1300-1350",0,,,,0,1,0,0,0,,,,,,,0,,,0,0,11%,,,http://www.metmuseum.org/collection/the-collection-online/search/451466?=&imgNo=1&tabName=label
"BNF Latin 7272, Naples, Italy, 1325-1330",1,0,0,0,0,0,1,0,0,0,0,0,0,0,,0,0,0,0,0,11%,"Andalius de Nigro Januensis, Tractatus de sphaera . : Bibliothèque nationale de France, Département des manuscrits, Latin 7272 Naples 1325-1330 - from f112r",Nick Pelling,http://gallica.bnf.fr/ark:/12148/btv1b8452771j/f193.planchecontact.r=ASTROLOGIE.langFR
"Padua Baptistry frescos, Veneto, Italy, 1375",1,0,0,0,,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,11%,"The Creation of the World, Giusto de Menabuoi",Diane O'Donovan,https://it.wikipedia.org/wiki/Battistero_di_Padova#/media/File:Battistero_5_--.jpg
"Jahangir coins, India, 1618-1625",0,0,0,0,,0,0,0,0,0,,,,,,1,0,0,,,8%,"Nine coins from the reign of Jahangir - India, Mughal period, A.D. 1618-25 Stefano Carboni, ""Following the Stars"" - The Metropolitan Museum of Art",,http://www.metmuseum.org/research/metpublications/Following_the_Stars_Images_of_the_Zodiac_in_Islamic_Art
"Voronet Monastery, fresco, Romania, 1547",,0,0,0,,0,,0,0,0,0,1,,0,0,,0,0,,0,7%,"REPRESENTATIONS OF THE ZODIACAL SIGNS IN THE WESTERN AND ROMANIAN ICONOGRAPHY (2) Antonela Corban,",,http://www.upm.ro/gidni/GIDNI-01/Lds/Lds%2001%2005.pdf
"Bardo Museum Roman Mosaic, Zaghouan, Tunisia, 200-299",0,0,0,0,,,,0,0,,,,,,,0,0,0,0,0,0%,,,http://www.theoi.com/Gallery/Z50.2.html
```
