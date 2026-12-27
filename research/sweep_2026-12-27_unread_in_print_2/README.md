# Unread in print, second pass sweep (27 December 2026)

Second lane of the search for unread ciphertext in manuscripts and inscriptions to about 1500, working from printed
catalogues. It takes what `research/sweep_2026-12-27_unread_in_print/` left. Made by Claude Opus 5.6 (subagent). Nothing here
is a catalogue entry; rows are leads.

Files: `candidates.json` (rows), `key_leads.json` (bare keys), `build.py` (writes the rows), the search and test scripts.

## Finds

1. **Cryptogram bells of the Jena founder** (2nd half of the 14th c.? or first half of the 15th). Ten bells, 214 letters.
   The modern editors doubt any meaning.

   | bell | letters | text | source |
   |---|---:|---|---|
   | Ammerbach | 17 | RFMFEVFLESLORPART, then a sign of nine dots | DI 39 no. 11 |
   | Großkröbitz | 20 | PRHEMDSPARNFSABHMELN | DI 39 no. 12 |
   | Lehesten (lost) | 25 | DESAVIDANPDVORMAEGMENDAAN | DI 39 no. 13, after Bergner |
   | Oßmaritz | 19 | ABPDRRBEHSLHELHM[.]ANE | DI 39 no. 14 |
   | Ziegenhain (lost) | 21 | LDNHRMRNSVMPIBHDEENSB | DI 39 no. 15, after Bergner |
   | Graitschen | 30 | PRBSLDEMASLRDRSDPNACFHNLHRHIMB | Liebeskind p. 105 |
   | Sulzbach near Apolda | 24 | BFMRSHPLNFDSRAMPDENDEARH | Liebeskind p. 105 |
   | Rodigast | 18 | AMVEN(G?)PIHDERSBBRDS | Liebeskind p. 105 |
   | Vogelgesang | 22 | AEVRHEMSHRNDLNDINEISPM | Liebeskind p. 106 |
   | Gauern | 18 | ESVMMDERMDEBNVSPIR | Liebeskind p. 106 |

   DI 39 = L. and K. Hallof, *Die Inschriften des Landkreises Jena* (1995), cited by number.
   How the letters were obtained: the coordinator read them on about ten pages of the volume's online edition, inschriften.net, in the
   in-app browser, before it was known that the site's robots.txt disallows ClaudeBot. We must not use that site again without permission;
   the letters should be checked against the printed volume. The other five I read from the page image of Liebeskind, *Die Glocken des Neustädter
   Kreises* (1905), with his turned letters set upright. His inverted types were matched to the editors' letters on the
   bells both print (upside-down h = H, turned T-shape = L, his odd H = F).
   The editors call the letters certain and the content "non liquet", think the founder set letters in free order, and
   reject Schlippe's reading of 1975.
   Later literature: C. Freigang, "La cloche comme objet visuel" (De Gruyter, 15 Dec 2026, doi 10.1515/9783689243401-012), read by the
   coordinator, gives no reading of its own; it credits Schlippe (his p. 347: metrical verses) and does not mention that DI 39 rejects him.
   Not opened: Schlippe 1975; Untermann, "Lauftexte und Buchstabensalat" (2014), pp. 169-190.

   **Tests** (`bells2.py`, `bells3.py`, `bells4.py`; 2,000 shuffles inside each bell, 200 for the skeletons):
   - German letter pairs (prints 1470-1610): p = 0.009 read forwards, 0.98 backwards. Editors' five bells alone 0.02,
     Liebeskind's five 0.09.
   - Turned letters the other way: L as T, p < 0.001; H as U, 0.009; F as H, 0.003; T as G, 0.008; D as C, 0.29 (effect gone).
   - The pair DE stands 8 times, 2 expected. Without it p = 0.02; with DE kept as one block in the control, 0.035.
   - Latin (Vulgate, Caesar): p = 0.23, no fit; 0.01 only with L, H and F all changed.
   - Skeletons (longest common letter sequence, any starting point): Ave Maria 0.87, *O rex glorie* 0.33, Magi 0.13,
     evangelists 0.10, INRI 0.51; backwards 0.27 to 0.88. No match. Two of 100 single-bell results were below 0.05 (0.010 and
     0.015), fewer than chance would give.

   - The founder's one readable bell, at (Alt-)Flemmingen, is Latin: Maria, Lucia, Pater noster, Petrus, "a pro nobis",
     "sancta" (facsimile in Bergner's volume on Kreis Naumburg-Land, p. 28, seen). His T there is the round form, so the L-shaped
     letter on the cryptogram bells is not a T.

   My first test, on the letters as I first took them from the 1905 print, had looked stronger (German p = 0.0003 to 0.002,
   Latin 0.01 to 0.05). With the editors' letters most of that goes away. What is left is a weak sign of order, about ten variants
   tried, and no reading.
2. **BL Or. 4698, fragment VI**: Armenian leaf, 12th c., letter square with the owners' names, "no longer decipherable"
   (Conybeare 1913, no. 98, p. 240). Leaf not seen.
3. **Paris, BnF, Grec 143** (Regius 1877, psalter with catena, 12th c.): 29 Greek letters by a later hand, printed by Montfaucon 1708, p. 288,
   who could not read them: ωαν φφπυσρβωτφδβαηδρωηεσθνφφκχ. Shifts, reversals and the numeral reversal give nothing (`mf.py`; p = 0.48
   against shuffled letters). I did not find the line on ff. 1-2 or 223v-226v (Gallica btv1b107214790).

Sinai gr. 97 (1517, "Cryptographica in fine non intellego") also came up here; it is a row of `sweep_2026-12-27_greek_catalogues`, so not of this one.
Addition for it: Pinakes links the Library of Congress images (item 0027107783A-ms; the site answered my script with a bot check), and the
Göttingen catalogue (Ra 1842), by a search summary, still has the end as hard to decipher.

## Not new: Florence, Laurenziana, Plut. 85.7 (11 October 1420)

Bandini (III, 1770, col. 254) left the scribe's secret-letter subscription unread, and I first listed it as a lead. The coordinator opened f. 224v
and read it: ὁ γράψας ἐστὶν τὸ ὄνομα Γιράρδος ἐκ πόλεως Μεθώνης. The cipher signature was already known. A. Gioffreda, *Segno e Testo* 19 (2021), n. 70
(PDF read), lists it with those of Oxford Canon. gr. 87, Paris gr. 2024 and gr. 522, after N. G. Wilson, *Revue d'histoire des textes* 4 (1975), pp. 141-142
(not opened, so whether he prints these words is not checked). Coxe, *Catalogi* III (1854), col. 84 (page image seen), prints the signs of
Canon. gr. 87 with Gaisford's reading, the same sentence plus ἀμήν. The scribe is Gerardos of Patras or Methone: RGK I 80, II 107, III 44
(numbers from Gioffreda). Montfaucon p. 376 no. 1 (Regius 3078 = Paris gr. 2024, f. 194v), "not identified" in Ruelle 1913 (no. 28), is
therefore probably the same signature; I have not worked it out sign by sign. Not opened: RGK, Boter 1989, De Keyser and Speranzi 2011, Harlfinger, Canart.

## Read here: Laurenziana, Plut. 20.48, f. 55 (early 12th c.)

Bandini, *Catalogus codicum Latinorum* I, col. 656 (page image seen), prints without a reading the title "litteris arcanis" of a poem in praise of a
boy: BRCHK DKBCP NP. BNSCXLFP. Each vowel is replaced by the next consonant: *archidiacono Ansculfo*, "to archdeacon Ansculf". All
20 letters fit with no correction. One web search found no earlier reading; the modern literature on the poem was not opened. Manuscript not seen.

## Read here: Poliziano's cipher note, Paris gr. 3069, f. 303v (10 April 1494)

At the end of his excerpts from Ammonius, Poliziano writes: "Exemplar habui a *rgxtglq*. Erat *xyrcuectgqu*." L. Dorez,
"L'hellénisme d'Ange Politien", *Mélanges d'archéologie et d'histoire* 15 (1895), p. 13, prints the letters and says (p. 13-14, note 2) that he could not
read them; he guessed *Lascari* and *incompletum*. I saw the page in the manuscript (Gallica btv1b105159048, view 622): the
letters are clear and Dorez has them right. The first pass listed this item as f. 305v; it is f. 303v (old 325v).

Each letter stands two places later in the alphabet a b c d e f g h i k l m n o p q r s t u x y z:

- *rgxtglq* = **petreio**: "I had the copy from Petreius".
- *xyrcuectgqu* = **tu pascareos**. The third letter should be n and not r: **tu Lascareos**, τοῦ Λασκάρεως, "it was Lascaris's".

The shift gives a name at once in the first word and ten of eleven letters of the second, so the key is not in doubt. The one
change (r for n) is my correction of what looks like Poliziano's slip; his r is plain. Lascaris is presumably Janus Lascaris,
whose book Poliziano also names in clear in the same volume (f. 251v, 1491). Who Petreius was is not settled here; his pupil
Pietro Crinito is a guess. Five web searches found no earlier reading, but the places where one would stand were not opened, so it may be
known: I. Maïer, *Les manuscrits d'Ange Politien* (1965), pp. 227-232; A. Daneloni, *Eikasmos* 22 (2011), pp. 409-434; L. Silvano's Odyssey
edition (2019), pp. xxxvi-lix.

## Tried and not read: Paris gr. 2558, f. 42r (22 signs, row of the BnF Greek sweep)

The secret alphabet printed by Papadopoulos-Kerameus (II, p. 319; `key_leads.json`) does not fit: several signs of the red line are not in
it, and the others give no words. The pattern `abacdedecf ghgdihjifkal` was also looked for, with word breaks ignored, in 9.6 million letters
of Greek from the catalogues used here (titles, opening words, scribes' notes; `pat2558.py`): the whole line is nowhere, and nothing found for
one half fits the other. This only tells that the phrase is not in those texts as spelled there.

## Berlin gr. 173, f. 73r (from print only)

Boll, CCAG VII (1908), pp. 177-178, does not print the signs, so nothing could be read. What his page fixes for the next
reader of the image: the clear frame is ἐπί τε (23 signs) καὶ εἰς πᾶν (13 signs); signs 5-10 carry Μιχαήλ above them in the first
hand, and ἐναντίον stands above the end. Nau's text from Paris gr. 2316 has here ἐνεργεῖν ἐπί τε ἀγάπην καὶ ἔχθραν καὶ δεσμοὺς
καὶ ἐναντίον πρᾶγμα: 25 letters for the first gap (ἀγάπην καὶ ἔχθραν καὶ δεσμούς) and 14 for the second (ἐναντίον πρᾶγμα), so
close to 23 and 13 that a sign-for-letter cipher is likely.

## Doubtful

- Florence, Laurenziana, Plut. 5.32 (Dionysius the Areopagite, 15th c.): after "this book is the priest Manuel's", 15 letters that Montfaucon
  (1708, p. 288) could not read: ψδα σρν απτκϛτυπλ. He gives no shelfmark; Bandini I, p. 58, has the same clear sentence but not the letters.
  Simple systems: nothing (p = 0.16). Too short to test further. The third note on that page, ψεψψφφ (11th c. codex of Basil and Gregory), is shorter still.
- Sinai gr. 444 (Sayings of the Fathers, 11th c.): "cryptographica quaedam" by a later hand (Gardthausen 1886); he does not say unread.

- London, BL Royal 12 E. VII, f. 221 (medical book): recipes with "several words ... in Hebrew characters and other cipher"; Royal 8 D. I, f. 317b
  (flyleaf, 15th c.): recipes for toothache and scurf "in a sort of cipher". The catalogue (Warner and Gilson 1921) knows what both are about,
  so probably easy; no signs printed.
- Cambridge UL, Dd. 4. 59 (Dutch, 1489): the scribe signs with an *r* and a cryptogram (Priebsch, *Deutsche Handschriften in England* I, no. 12);
  not printed there.

- Bell of Dickschied (Heidenrod, Rheingau-Taunus): "Kryptogramm-Glocke" in *Deutsche Inschriften* 43, introduction 4.3.4, called
  beyond interpretation; earlier than the Jena bells. Number of letters not seen; known here only from a
  search summary. Look it up in the printed volume (inschriften.net must not be used, see Hosts).
- Bell of Ledøje (Denmark), by Oluf Kegge: rows of repeated letters (xxxx nnnv... mmmm... pppppp rrr ss gggg aaaa). Filling, not a cipher.

- Gold ring brooches called undeciphered ciphers by a dealer (Les Enluminures 10065, 14th c., `RV NLVA TEMIGOR VGDEI NE`, 20
  letters; 10139, Boxley, Kent, strokes only) and by the V&A (M.50-1975, `IES MI CIN VI DA VI NII LV`, 19 letters, "obscure").

- Ring of Paußnitz (Halle), 12th c., about 10 signs: "NAINE MI XPS" proposed, disputed (Jahresschrift für mitteldeutsche Vorgeschichte).
- Parabita (Apulia), 1430s: three Greek cryptograms called unread (L. Safran), 4 to 8 letters each; article not opened.
- Other Thuringian bells with loose letters: Nennsdorf and Jenalöbnitz (Liebeskind pp. 84-85, he explains them as
  practice from the alphabet and *O rex glorie*), Schorba and Vogelgesang in lower case (p. 100).
- Anhalt (Schubart, *Die Glocken im Herzogtum Anhalt*): unread at Mühlstedt (6 letters), Crüchern and Garitz; short.
- Bern region: small bell with twisted alphabet letters (Archiv Hist. Verein Bern 10); not followed up.

## Read or explained

- **Bald's Leechbook**, BL Royal 12 D. XVII, ff. 30v and 89v (10th c. book): "two cipher notes ... have not been interpreted" (Warner and
  Gilson 1921, from Cockayne, *Leechdoms* II, 1865, p. xxxi, who prints them). They are neumes, as the *Anglo-Saxon Manuscripts in
  Microfiche Facsimile* entry (no. 298) says; the shapes in Cockayne's figure bear it out. Music, no cipher.
- Paris, Coislin 281, f. 41v (Montfaucon 1715, "arcano charactere"): Devreesse 1945 gives ωψχκψέπλώ = στυπτικός, numeral reversal.
- Paris, Coislin 126, f. 86: already solved in this repository. Montfaucon's catalogue of 1715, not opened for that write-up, does not mention the note.
- Milan, Ambrosian Greek catalogue (Martini and Bassi 1906): five cipher notes of scribes or owners (nos. 30, 331, 421, 682, 907), all read
  there or written out beside the cipher.
- BL Royal, one table of contents of the late 12th c. in changed vowels: read in the catalogue.
- Göreme, St Sergius: read by Fournet 2005; only a damaged end is open.
- Oxford, Bodl. 516 f. 63v (doubtful in the first pass): read by Hall and Norris, JThS 62 (2011), according to a search summary; article not opened.
- Saba 583 (1638) and the other cryptographic notes in Papadopoulos-Kerameus II: read by him.
- Lambros, Athos catalogue II: the notes in his index are read except 804.5 (1674), 4616.17 (1618, about 30 letters, a question mark in place of a
  reading) and the two listed under After 1500. Second signature on p. 596: I read
  roughly "Δημήτρυς ... [Ἀν]δρηανος ἔγρα(μ)ψα", he had only parts of it. Not certain.
- epigrafika.ru: 28 Old Russian "cryptograms", all monograms or names.
- Moscow, Synodal catalogue (Gorskij and Nevostruev), five volumes on archive.org searched: a psalter's scribe note in number signs (I, p. 190,
  17th c., read there) and Prince Shakhovskoj's name riddle (II, no. 327, 17th c.). Vol. III,1 with Synodal 708 is not among them.
- BL Or. 2616 and Chester Beatty Armenian 1348: read in their catalogues.
- Schömberg bell (Liebeskind p. 115): only written backwards, read.
- Quellendorf bell (Schubart): called undecipherable in the parish register, read by Schubart.

## After 1500

BL Or. 4698 frag. V (1598, names, clear beside it); Athos 804.5 (1674); Athos 4616.17 (1618); Athos 1988 (1812, name in numbers); Athos 6331
f. 156v (1779); Saba 641 ff. 143-144 (1725, letter of Anthimos of the Morea, no reading given); Saba 415 (1625, a few words
left); alphabets of Kyrillos Loukaris (Papadopoulos-Kerameus IV, 1611-18, key material).

## Searched

Full text searched by word patterns: Lambros I (poor OCR) and II; Papadopoulos-Kerameus I-V; Sakkelion (Athens); Armenian
catalogues of London, Oxford, Vienna, Dublin, Tabriz and Joannissiany; Ethiopic catalogues (Abbadie 1859 and 1912, Zotenberg,
Mondon-Vidailhet; one hit: Abbadie 96, p. 105, two leaves in "écriture secrète, dite des Liqawnt", date not given, paper-age codex, not followed up); the Mazzatinti
volumes that archive.org would give (nothing before 1500); bell books by Bergner, Otte, Liebeskind, Hach, Böckeler,
Schubart; Corpus glossariorum Latinorum II, III, V; Palaeographia Latina I-VI; Traube's Vorlesungen I-III (no unread item); Schönermark 1889; Montfaucon, *Palaeographia Graeca* and *Bibliotheca Coisliniana*; Devreesse, *Coislin*; Gardthausen, *Sinai*; Coxe I and III (Canonici, only for cipher
words and the scribe); the Turin (1749), San Marco (1740), Bern (Sinner) and Lambeck (Vienna) catalogues; and, for cipher words in Latin, English, German and French: Bandini (Greek I-III and five
Latin volumes), Martini and Bassi, Valentinelli (seven scans, some volumes possibly twice), Warner and Gilson (Royal I-II), BL Additions 1848-53, 1854-60, 1876-81, 1888-93 and 1906-10,
Van den Gheyn (ten volumes), Coxe (colleges), Macray (Rawlinson, Digby), Priebsch I-II, six county books of English bells, Vogel and Gardthausen 1909. James's Cambridge
catalogues are covered by `sweep_2026-12-27_leiden_cambridge`. Bergner's and Otte's texts there are bad OCR of blackletter, so their silence means little.

## Hosts

- **Do not use without permission: inschriften.net** (robots.txt disallows ClaudeBot, seen by the coordinator on 27 Dec). I had sent it two
  requests, both answered by a bot page, the second before the first answer was read; the coordinator opened about ten pages.
- **Do not use: vam.ac.uk** (robots.txt of collections.vam.ac.uk disallows anthropic-ai and ClaudeBot; I read it only after I had used the site
  for one brooch).
- robots.txt was not read before the first request on any host in this pass. Read afterwards: archive.org and de.wikipedia.org allow the paths used;
  openapi.bnf.fr, pinakes.irht.cnrs.fr and api.pageplace.de have none; thelatinlibrary.com's is empty; lesenluminures.com gave no answer.
- Closed after a bot check or 403: journals.ub.uni-heidelberg.de, epigraphy.packhum.org, marco.ox.ac.uk, persee.fr (403 on a PDF),
  gallica.bnf.fr (403 on a search and on robots.txt; the image server openapi.bnf.fr worked), iris.unito.it (403; a second file was asked for before the
  first answer was read).
- in-scription.edel.univ-poitiers.fr: no answer. archive.org full-text search: often HTTP 400; several Mazzatinti files 404 or 500.
- Added later: 403 at tecabml.contentdm.oclc.org, cudl.lib.cam.ac.uk and www.loc.gov (bot check); 503 at portail.biblissima.fr; no answer from
  mss.bmlonline.it. septuaginta.uni-goettingen.de and sinaimanuscripts.library.ucla.edu disallow ClaudeBot and were not opened.
  At www.loc.gov two item pages were asked for in one script, 6 s apart, so the second went out
  before the first 403 was read. Used after reading robots.txt: www.oeaw.ac.at, medieval.bodleian.ox.ac.uk (one page).
