# ÖNB Cod. 1134: Villers-la-Ville lectionary in an invented alphabet, with French charms

Outcome: read with known key, in part. Lectionary key verified (fol. 1r, 42v, 83v); charm, recipe and prayer section ff. 85r-89v read in part, 1,254 of 3,567 words (35%), the rest blocked by letter forms the scans do not separate. Full texts in `texts/`.

Catalogue 6116 (OeNB SRU sweep, 8 Dec 2026, `research/sweep_2026-12-08_oenb_sru`). Vienna, Österreichische
Nationalbibliothek, Cod. 1134 (olim Theol. 804, Tengnagel 508; Denis cod. DCCCXLIV). Parchment, 89 ff., 164 x 125 mm,
12th c., Cistercian abbey of Villers-la-Ville (Brabant): "Liber sancte marie de vilari in brabantia" (f. 89v, Latin
letters, 14th c.?). Scan: ÖNB viewer DTL_8053086, IIIF v3 manifest `api.onb.ac.at/iiif/presentation/v3/manifest/DTL_8053086`,
192 canvases, masters 2067-2785 px wide (`tools/fetch.py ... max`). Tabulae codicum I p. 197: "Lectionarius litteris, quas librarius sibi finxit, conscriptus. In fine leguntur quaedam regulae medicinae superstitiosae idiomate gallico scriptae. Formam litterarum codicis exhibet Denisius." (quoted in the catalogue 6116 vetting record, 8 Dec 2026). Canvas n is not folio n: canvas 7 = f. 1r, 179 = f. 85r, 188 = f. 89v.

## Contents

- ff. 1r-85r (canvases 7-179): Gospel lectionary in the invented alphabet, rubrics in red: it opens at Easter ("In die
  sancto pasche secundum Marcum", Mark 16:1-7), reaches Advent by fol. 42v (Luke 3:1-6, Ember Saturday; "Dominica iiii",
  John 1:19), and ends with saints' feasts (fol. 83v, St Peter's Chains, Matthew 16:13-19) and the Assumption (Luke 10:38-42).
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

10. Lectionary spot check (`readings/lectionary_check.txt`): canvases 90 (fol. 42v) and 176 (fol. 83v), ten lines each,
   aligned with the Vulgate: 653 of 658 letter signs match; the five others are the scribe's spellings (abyline, caypha,
   ysaie, penitencie, "verbum domini"), not key failures; no value in alphabet.md changed. New: y, capitals A, B, R and a
   bell-shaped V (also once before "Alii": open), h after c drawn like b, the raised et-shape = er, p-marks for pri/pra/
   prae/per/pro, "ihc" for Iesus. With fol. 1r, about 1,000 letters checked on three pages spread through the book.

## Transcription doubts

Checked against the sign enlarged 3-4x on the master (blue channel, no overlay), the decoded text, and the other
session's independent transcription (readings/sweep_session/) where it covers the line.

- e / d / o in hand 2 (every page of the charm hand) - read: by context and the census vote; checked: image, decode, transcription; measured separation 62-73%, so a word that turns on one of these letters is marked [?] or {LM} in texts/, never silently fixed. Unresolved in general.
- l / t / s in hand 2 (same pages) - read: by width and top (census rules, 77-87%); checked: image, decode, transcription; doubtful letters bracketed in texts/.
- Y-shaped fork (85r L01 "fevres", 85v L11 "les", 88r "almandes", "pies", "fons") - read: f word-initially, final s word-finally; checked: image, decode, transcription (the other session's pass I found the final-s value independently). 85v L01 word-initial fork narrow as l: "sa" or "la", unresolved.
- Z-sign (85r, 85v, 89r Creator, Mediator, Splendor, Pastor) - read: a, and r after o; checked: image, decode, crib (Isidore). 85r L08/L16 read "mort", earlier "mont".
- 85r L01 "p~m???" - read: p(re)miers; checked: image, decode; Denis 1795 prints "a premieres"; the 4th-5th signs measure as l/t: the ending stays doubtful.
- 85r L11 "v : e" - read: vie {LM}; checked: image (three signs), decode.
- 89r l.8 "Agla" - read: Agla, where Isidore has Aquila; checked: image, decode, crib; the signs are a-g-l-a with no q/u.
- 88v l.9-32 (the sequence) - read: as the crib, Adam of St Victor; checked: image, decode, transcription; about 93% of letters glyph-confirmed by the other session, the rest taken from the crib and marked in texts/f88v_reading.md.
- Bell-shaped capital (lectionary, fol. 83v "Vox", "Venit", "Vos" and "Alii") - read: V, and A before "lii"; checked: image, decode, crib (Vulgate); either one capital serves both or the scribe slipped: unresolved, no effect on the text.
- 89v l.2 "O Maria mater pia", l.4 "Salve mater" (the other session's pass C) - read: left as holes; checked: image, decode, transcription; not confirmed letter by letter here.

## Measured read shares (8 Dec 2026)

`tools/measure.py` counts the tokens of each page's latest reading column: read = letters only (abbreviations
expanded count), part = a letter supplied, a guess or [?], LM = placed by a language model and checked on the image,
unread = [..] or no letter. Denominator = the larger of the reading-column tokens and the transliteration's word groups
(85v, 89r, 89v: the reading passes' own word counts, which are larger). Letters-only read share, then read+part+LM:

| page | file | words | read | read+part+LM |
|---|---|---|---|---|
| 85r lower block (c179) | read4_french.txt | 151 | 69% | 77% |
| 85v (c180) | read4_french.txt | 225 | 52% | 57% |
| 86r (c181) | read4_latin.txt | 302 | 16% | 25% |
| 86v (c182) | read4_latin.txt | 429 | 17% | 23% |
| 87r (c183) | read4_latin.txt | 370 | 6% | 12% |
| 87v (c184) | other session, J/G | (letters 16-17%) | | |
| 88r (c185) | read4_french.txt | 687 | 43% | 53% |
| 88v (c186) l.9-32 | other session, C | (letters about 93%, crib) | | |
| 89r (c187) | read_c187_c188.txt | 330 | 22% | 33% (Isidore block about 85%) |
| 89v (c188) | read_c187_c188.txt + read4_latin.txt | 320 | 12% | 17% |

The figures per text entry in `texts/INDEX.md` are measured with research/reading_audit/v2_score.py and are the ones
the write-up uses.

## Remaining gaps

- Latin recipes 86r-87r, 87v and 89v l.27-41 (most of the unread text) - blocker: illegible; in the recipe hands e, d
  and o are not separable at the resolution of the only images (ÖNB masters 2067-2785 px): measured on 397 signs,
  e/d 62-68% (the base rate is 62%), o/e 73%, and l/t/s 77-87%; recipe Latin has no crib (Antidotarium Nicolai and
  nine other antidotaria and receptaria searched, nearest Potio sancti Pauli is not the recipe); two language models
  (recipe Latin, Old French) ranked candidates and moved the share by under ten points: the letters, not the language,
  are what is missing. A sharper image (new photography of ff. 85-89) is the remedy.
- French charms and recipes 85r, 85v, 88r, the unread words - blocker: illegible; same e/d/o and l/t/s limit in
  hand 2 (census above), no printed text of these charms (the usual fever charms, Petrus super petram, Christus natus
  est and the Seven Sleepers, do not match), fro-1200 model tried.
- 89r l.2-4 and l.22-40 (Marian and charm prose) and 89v l.2-20 (the Gaude series) - blocker: illegible; hand 2 at its
  smallest and faintest, running into the gutter on 89v; no printed source found for either text (Isidore VII.5-6,
  Marian antiphons, Analecta Hymnica via Cantus Index, the Seven and Five Joys, DIAMM searched).
- 85v L29-L33, 85r L02 (worn), the trimmed outer edge of 85r and 87r (line ends cut away) - blocker: illegible; physical
  loss, the ÖNB master is the only image.
- The black-ink additions on 85v (later hand) - blocker: illegible; a few words in a later hand over the charm text,
  too faint on the master to transliterate.

## Escalation

- [x] siblings: no other book in this script known (ÖNB SRU and Primo sweep, 8 Dec 2026); Ludolf's key and the two
  leaves cut out after f. 84 are lost and Kollar's transcriptions unpublished (Denis 1795).
- [x] clear-pages: none; the codex has no gloss or clear copy; the mirror-written Latin margin notes are not a key.
- [x] known-keys: Denis's engraved plate (1795) applied to both hands and corrected (readings/alphabet.md, g2_table.md);
  checked letter by letter against the Vulgate on fol. 1r and two more lectionary pages (readings/lectionary_check.txt).
- [x] print: Vulgate (lectionary); Adam of St Victor, Salve mater salvatoris (88v); Isidore, Etym. VII (89r); Antidotarium
  Nicolai, Sigerist 1923, Rose 1894, Mesue 1513 and the la-recipes corpus (86r); Salmon 1891 and Meyer 1908 Old French
  recipes; Analecta Hymnica, Cantus Index, DIAMM for the 89r-89v Marian pieces. Bischoff 1954 (MIÖG 62)
  read 22 Dec 2026 (MGH PDF): pp. 10-11 nos 42-43 and table p. 24, letter forms taken from Denis 1795, no table for
  the charm hand and no reading of the charms. Tentzel 1691 not reached.
- [x] key-rebuild: hand-2 table rebuilt from secure words, then a measured census of 397 signs with leave-one-out
  rules (readings/g2_census.md); Y-fork = final s, Z after o = r, looped crossed stem = o.
- [x] retry: every page re-read with the corrected tables; shape classes decoded with two new models (lang/ fro-1200,
  la-recipes) and every proposal checked on the image; two independent sessions' passes merged (texts/).
