# ÖNB Cod. 1134: Villers-la-Ville lectionary in an invented alphabet, with French charms

Status: in progress (lectionary key verified; charm/recipe section read in part, method still workable)

Catalogue 6116 (OeNB SRU sweep, 8 Dec 2026, `research/sweep_2026-12-08_oenb_sru`). Vienna, Österreichische
Nationalbibliothek, Cod. 1134 (olim Theol. 804, Tengnagel 508; Denis cod. DCCCXLIV). Parchment, 89 ff., 164 x 125 mm,
12th c., Cistercian abbey of Villers-la-Ville (Brabant): "Liber sancte marie de vilari in brabantia" (f. 89v, Latin
letters, 14th c.?). Scan: ÖNB viewer DTL_8053086, IIIF v3 manifest `api.onb.ac.at/iiif/presentation/v3/manifest/DTL_8053086`,
192 canvases, masters 2067-2785 px wide (`tools/fetch.py ... max`). Canvas n is not folio n: canvas 7 = f. 1r, 179 = f. 85r, 188 = f. 89v.

## Contents

- ff. 1r-85r (canvases 7-179): Gospel lectionary for Sundays and feasts, from Easter ("In die sancto pasche
  secundum Marcum", Mark 16:1-7) to the Assumption (Luke 10:38-42), rubrics in red, all in the invented alphabet.
- ff. 85r-89v (canvas 179 lower half to 188): another hand, smaller letters, browner ink, same alphabet: medical
  charms and recipes, partly Old French, partly Latin ("Totes fevres garir ..."), and (Denis) excerpts from an
  antiphoner on the last leaves ("Ramus florens et onustus ...").
- Two leaves cut out between ff. 84 and 85: the fragment Lambeck sent to Ludolf (Denis).

## The system

A letter-for-letter substitution of Latin minuscule by invented signs, word division kept, ordinary Latin
abbreviations (macron, -rum, nomina sacra: `ihm` for Ihesum) kept, i written as two dots. Not a diplomatic cipher:
a private book script. Verified tables: `readings/alphabet.md` + `alphabet_sheet.png` (hand 1, checked against the Vulgate on
fol. 1r) and `readings/g2_table.md` + `g2_sheet.png` (hand 2, from secure words on 85r and 88v). Both differ from Denis's plate:
hand 1 in e, g, n, t, x (s has a medial and a final form); hand 2 writes e as a short-stemmed bowl (Denis's d-form), d as
the same bowl with a tall stem, t with the bar at x-height, and uses Z for a and for r after o. Abbreviation marks are
not enciphered (macron, ÷ est, ꝑ per, ꝰ us, ꝝ rum).

## How it went (8 Dec 2026)

1. Canvas 7 transcribed in part by eye before any key was known. The margin "cap. 16", the yellow-washed capitals
   and the repeated incipit "In illo tempore" pointed to a pericope; Luke 16:19 and Luke 6:36 did not fit the word
   lengths; Mark 16:1 did: "Maria Magdalene et Maria Iacobi et Salome emerunt aromata ut venientes ungerent ihm.
   Et valde mane una sabbatorum veniunt ad monumentum orto iam sole". This fixed i = ':', a, e, l, m, n, o, s, t, u.
2. Prior-art search (subagent): Denis 1795 prints the description and an engraved key plate (manuscripta.at ÖNB copy
   only; the BSB copy has a blank where the plate should be). Denis reports that Ludolf (17th c.) and Kollar (18th c.)
   both rebuilt the alphabet; Ludolf's key and the cut fragment are lost; Kollar's transcriptions are unpublished.
   Denis prints only a gapped incipit of the charms. `prior_art.md` has his full text.
3. Denis's plate applied to the second hand: canvas 179, first brown line, reads "Totes fevres garir. a premieres",
   as Denis has it. The second hand writes f as a Y-shaped sign, s as a long s with a bar, e as a reversed d, g as a 9.

4. Lectionary, fol. 1r, all 26 lines aligned with the Vulgate (`readings/lectionary_c007.txt`): Mark 16:1-7, then lection 2
   "Feria ii secundum Lucam", Luke 24:13-16 (Easter Monday), continuing on canvas 8. Variant: "Et dicit illis" for
   Vulgate "Qui dicit illis" (16:6).
5. The ÖNB masters are 2067-2785 px wide (`info.json`); 3196-px fetches are upscales. All reading since uses `img/max/`.
6. Hand-2 sign table built from secure words (`readings/g2_table.md`).
7. Charm pages, read by subagents with the tables (two independent passes on most pages: this session's and the
   "Unsolved ciphers sweep" session's, whose files A-H are in its scratchpad `c1134hi/`):
   - 85r lower block (17 lines, `readings/french_c179_c180.txt`): about 35% of words. "Totes fevres garir. a p(re)miers
     de ... et de nostre dame et des sains et de sa[...] ... ave. In nomine patris et f. et s. s. ... marie ... vii pater et
     ave ... aoure ... vult garir doit ..." then a conjuration with the refrain "et par le vertu de ... le vertu de la gloire
     ... saint esperit". Denis's "premieres" is "p(re)miers".
   - 85v (33 lines, `readings/read_c180_c181.txt`): about 41%: "D[iu] me doint ...", "In n(omin)e p. et f. et s. s. Pater. Si
     dira: Ave. El nom del pere et del [fil]", refrain "en l'onor del P. et del F.", "nostre dame et tos sains et totes
     [saintes]", "le Diu", "l'anme", "ne par noit ne ...", closing counted Paternosters and Aves.
   - 86r (lectionary hand again, `readings/read2_c181.txt`): Latin recipes; L27-33 an electuary "Rx reubarbari, anacardi,
     gariof(ili), cinamomi, piret(ri), cassia, carpobalsami, sagapini, galbani, ammoniaci, mirra, libani, agarici ...".
     Not in the Antidotarium Nicolai (van den Berg 1917 text, scored recipe by recipe: `tools/score2.py`), Sigerist 1923,
     Rose 1894 or Mesue 1513 (`readings/AN_*.txt` are the nearest, NOT matches). Lines 1-26 about 6% read.
   - 86v-87r (`readings/read_c182_c183.txt`, `read2_c182_c183.txt`): Latin recipes, "cum vino" x6, "ana", "pulmo", "sal",
     drams, ounces, i-dot numerals; about 3-4% of words read in two passes, the second with shape classes + language
     model (`tools/classdecode.py`), which did not help.
   - 87v-89v: the other session's passes: 87v Latin recipes (G); 88r French/Picard recipes, about 27 items ("Contra ...
     gote. Pren cire", "Contra ardor de orine", "Contra le rose", "Por la face: blanc puevre, lonc puevre ana, et oile de
     oliue", "si garra", "foilles de sage", "bure de mai") (D, E, H); 88v l.9-32 Adam of St Victor's sequence "Salve mater
     salvatoris" (AH 54 no. 245), about 93% of letters checked; "Ramus florens ..." antiphon 88v l.40 - 89r l.1; 89r l.5-20
     a divine-names list of the Enchiridion type ("Hec sunt nomina ... El, Eloy, Sabaoth, Tetragrammaton ... Agla");
     89r l.21-40 prayers; 89v "O Maria mater pia", a Gaude series, then recipes again; foot of 89v a pen trial and the
     ex libris. Denis's "last two leaves" for the antiphoner is wrong: the Marian Latin starts on 88v.
     The other session's later passes I (88r l.17-41, about 20% of letters) and J (87v l.6-40, about 16-17%) are in
     `readings/sweep_session/`; they add: the Y-fork is final s; in the recipe hand d is a long stroke with a small foot.
8. 89r-89v with liturgical cribs (`readings/read_c187_c188.txt`, cribs in `readings/crib89/`): the "divine names" list
   (89r l.5-22) is not an Enchiridion charm list but Isidore, *Etymologiae* VII.1-5 in Isidore's order (names of God,
   of the Son with "Agla" for Isidore's Aquila, "De spiritu sancto", "De trinitate", the orders of angels), aligned
   letter by letter, about 85% of its words. Corrections to the other session's F: Splendor, Fons, Digitus, petra,
   an-gularis, Eserieie. 89r l.1 is the end of "Ramus florens" (as Denis quotes it). 89r l.22-40 is not Isidore VII.5-6:
   an unidentified Marian/charm text ("medicina dei", "peperisti mundo", "O mater"). 89v: a Gaude series ("Gaude mater
   pietatis ... Gaude virgo castitatis", "Per merita tue pietatis me commendo") not found in AH, Cantus Index or DIAMM;
   recipes from about l.23, shape level only. Read: 89r about 51% of words, 89v about 12%.
9. Hand-2 shape census (`readings/g2_census.md`, `g2_census.csv`, `g2_census_sheet.png`): 397 signs measured on the
   blue channel. Leave-one-out: l/d 87% (width), l/t 81%, t/s 77-82%, o/e 73%, e/d 62-68% (near the base rate). Height
   does not separate e from d (the earlier "e short-stemmed" rule is wrong for this hand); the foot does not mark d here;
   the looped sign on a crossed stem is o; Z after o is r ("mort" twice on 85r, not "mont"). Re-read with the classifier
   as one vote (`readings/read3_c179_c180.txt`): 85r about 65% of words, 85v about 45%.

## Remaining gaps

The charm/recipe section (ff. 85r-89v, about 3,000 words) is read in part: 85r about 65%, 85v about 45%, 86r-88r
under 10-26% of letters, 88v l.9-32 and the Isidore block on 89r by crib, 89r about 51%, 89v about 12%. Each gap and
its blocker:

- **86r-87r, 87v, 88r recipes (most of the unread text).** Not blocked from outside: the ink is legible at 3x on the
  masters. The blocker is the sign table: in hand 2 and the cursive hand-1 recipe pages, l/t/s/f and e/d/o are told
  apart only by small differences in stem height and flag, so most letters stay 3-4-way ambiguous, and recipe Latin
  has no crib. Workable: see Escalation.
- **85v L29-L33, 85r L02 (worn), the trimmed outer edge of 85r and 87r** (line ends cut away): outside blockers
  (physical loss; the ÖNB master is the only image).
- **The black-ink additions on 85v** (later hand): not examined.
- **The rest of the lectionary** (ff. 1v-85r): not transcribed; it is Vulgate text with a printed key (Denis), so it is
  read in principle but not checked page by page.

## Escalation

- Siblings: none known; Kollar's Adversaria (his transcriptions) not located; Ludolf's key and the cut fragment lost (Denis).
- Clear pages / print: Denis 1795 (incipit only); Tentzel 1691 and Baudelot not checked; Bischoff 1954 (MIÖG 62) not
  reached; manuscripta.at lists no other literature.
- Known key: Denis's plate applied and corrected for both hands (readings/alphabet.md, g2_table.md).
- Crib: Vulgate (lectionary, done); "Salve mater salvatoris" (88v, done by the other session); Antidotarium Nicolai and
  three other antidotaries searched for the 86r electuary: no match.
- Retry: three methods on the recipe pages (direct reading; shape classes + Latin LM; a second independent session):
  all under 10%.
- Shape census: done (step 9); it lifts l/t/s to 1-2-way but leaves e/d near chance, so the reading must come from
  language. Liturgical cribs for 89r-89v: Isidore found; Ramus florens, Marian antiphons, Gaude series searched.
- Next: (2) an Old French model in lang/
  (no Old French corpus yet) and a recipe-Latin corpus (Antidotarium Nicolai text in readings/, receptaria) for the
  decoder; (3) rerun the 86r ingredient search on the firm drugs only; (4) Tentzel 1691 and Bischoff 1954.
