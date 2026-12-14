# Cipher line on the rear leaf of the Fitzhugh Chronicle, Parker Library MS 96 (catalogue 3805)

Status: attempted, open (13 Dec 2026: 22 signs transcribed from the Parker image; the struck-letter vowel system
identified; no reading under any tested key; see Remaining gaps)

Cambridge, Corpus Christi College, Parker Library MS 96 ("Brompton's Chronicle", the Anonymous or Fitzhugh
Chronicle), copied c. 1425 for William, 4th Lord Fitzhugh, and given to Jervaulx Abbey through abbot John Bromton.
Rear leaf, modern f. 239r (James f. 240, "stuck to the cover"), IIIF canvas 483,
`https://stacks.stanford.edu/image/iiif/vd272wq5988/096_239_R_TC_46` (5800 x 9086). Crops were fetched by IIIF region URLs and not kept.
The cipher is undated; the leaf also carries scribbles of the Jervaulx period and the later names of
R. Gloucestre and Henry Ffytzhugh (Sutton and Visser-Fuchs). Catalogue entry 3805 (vetted 23 Nov 2026).

## The leaf

Top to bottom (James, *Descriptive Catalogue* vol. I, p. 184; Sutton and Visser-Fuchs, "Richard III's Books VI", *The Ricardian* 8 no. 102):

1. `Sunt tria gaudia pax sapiencia copia rerum / Sunt tria tedia mors et inedia ffraus mulierum`.
2. The name `Jeruax` (Jervaulx) twice, one with a stray letter after it.
3. The cipher line (below).
4. A row of Arabic numerals in 15th-century forms with dots: `1 . 2 . 3 4 . 5 . 8 . 7 . 9 . 10` (the sixth figure is
   written like an 8; the last is written `zz`-like). `numerals.txt`.
5. `Who so in Jowthe no vertue hussys / In hage alle honowre hyme reffusys` (James).
6. Names `R. Gloucestr` and `Henry ffytzhugh`.

## Transcription (13 Dec 2026, from IIIF crops at 2-3x native)

`signs.txt` (dots dropped; 22 signs, 15 distinct, measured). With the dots as written:

    Q3 Q2 S . D . Q2 E N . FF . Q4 . Y . G . X . G H A R A Z Y Q3 A R

- `Qn` is a p (or q) whose descender is struck through n times below the bowl. Counts from the crops: 3, 2, 2, 4, 3
  (the same as the catalogue's vetting). Counting the bar at the foot of the bowl as well gives 4, 3, 3, 5, 4.
- `S` a short ſ/l with hooked top; `D` Anglicana round d; `E` a plain e; `N` a 9-shaped sign (con/-us, or the
  numeral 9); `FF` ff with one crossbar.
- `Y` an h/y-like sign with a descender curling left (could be Anglicana y, or the 15th-c. numeral 5).
- `G` the figure-eight Anglicana g (twice; the second begins `gharazy`); `X` a looped sign with a long hairline to
  the right, close to the numeral 4 in the row below. James and Sutton read both `G` and `X` as g.
- `HARAZY` plain letters; `Q3 A R` a struck p followed by `ar` (James and Sutton: `p ar`).

James prints `i p D l a o e d f f . p . g . g g gharazy p ar` (his struck p's do not survive OCR); Sutton and
Visser-Fuchs `p 9.1 a; e d ff. R.g.gg gharazyg ar` (OCR). Neither gives a reading.

## The system

Bischoff (*Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters*, MIÖG 62, 1954, p. 27) cites
Porta and Daniel Schwenter for a schoolboy cipher with "q struck through once to five times (or p)" for the
vowels. The struck signs here are that system: 1-5 strokes = a, e, i, o, u. This reading gives
`i e s/l d e e N ff o Y g X g h a r a z y i a r`, which is not sense in Latin, English or Anglo-French. The plain
`e` and `a` signs show that the consonant signs are not plain letters either, or that the line is not text.

## Attempts (13 Dec 2026)

1. Vowels from the stroke counts (both counting rules), consonants as written, every variant of S (s/l/r), N
   (con/us/g/none), FF (f/ff), Y (y/th/i), X (g/et/and), P-vowels free over all 5^5 values: best Latin
   (la-letters) and English (en-modern) scores are gibberish (`ieldaeconfuyggg...`).
2. Caesar shifts of every non-struck sign over 23- and 26-letter alphabets, vowels fixed: nothing (best
   `iesdeeffoygggharazyiar`, unshifted). Previous/next-consonant rules (the Bonifatian "following letter" family)
   give `iercideeoxfffgzqzyxizq` and similar.
3. Isomorph search (`work/isomorph_search.py`): the 23-sign line as an injective substitution, with and without the
   stroke vowels fixed, FF as one or two letters, X as g or distinct, forward and reversed, over la-gutenberg,
   la-latlib-letters, en-gutenberg and en-1640s-history (about 29M letters): zero hits. The tail `GHARAZYiAR`
   alone has many chance hits (`sinenomine`, `nitatemita`), none supported by the rest.
4. Numeral readings: G/X/Y as the 8, 4 and 5 of the row below, as vowels (Bischoff's "Arabic numerals for the
   vowels") or as alphabet positions (8 = h, 4 = d, 5 = e, 9 = i): no sense.
5. Cribs from the leaf (Jeruax/Joreuall, Henry/William Fitzhugh, Johannes Bromton, the two Latin verses, the English
   couplet): none fits the repeat pattern (positions 15/17/21, 16/22, 10/19, 0/20, 1/4 equal).
6. Literature: web searches for `gharazy`, `harazy`, `gharazi` with cipher/charm: nothing. James, Bischoff and Sutton
   and Visser-Fuchs give no reading; DECODE, Cryptiana and the Lasry index have nothing (catalogue vetting).

### Second pass (13 Dec 2026, later the same day)

7. Bischoff's own entry, no. 137 (p. 16 of the MGH scan): "Ersetzung durch p mit ein- bis fünfmal durchstrichener
   Unterlänge", instruction in Gallus Kemly, examples Harley 2277, Lübeck theol. 76, Clm 14412, Rouen 1151; then
   "im Rahmen eines anderen Systems verwendet (wahrscheinlich mit Buchstabenvertauschung kombiniert): Cambridge,
   Corpus Christi Coll. 96 ... p3 p2 l a p2 e d ff . p4 . g . g g gharazy p3 ar (nach M. R. James); ungedeutet".
   So James read our S as l, D as a, N as d, and Y, G, X all as g; his stroke counts are 3, 2, 2, 4, 3.
8. James's letters with every affine map x -> ax+b (shifts and reversals included) over seven Latin and consonant-only
   alphabets, vowels fixed, D = d/a, N = d/g/r/9: best scores are gibberish (`iehdexippoliiicysyeliys`).
9. Numeral reading of the dotted signs. The row below is not a count: it runs 1 . 2 . 3 4 . 5 . 8 . 7 . 9 . 22
   (no 6; 8 before 7; the last two figures are the row's 2 twice). Bischoff no. 156 and Sloane 351 (no. 150) give
   15th-c. number keys with 1-5 for the vowels and further figures for l, m, n, r (s). If G is the row's 8 and X its
   4, `G . X . G` is `non` under a e i o u l m n r = 1-9, and the line becomes `i e l . d . e e r . ff . o . Y . non
   harazy i ar` (Y = y, or 9 = r, or 5 = u: `ffoy`, `ffor`, `ffou`). Against this: James and the shapes also allow
   three forms of g for Y/G/X (a pen trial of g), the plain `e`, `a` and `r` remain, and no corpus stretch matches
   `ie?de??ffo?non` (0 hits in English, French and Latin; French has `...de la foy` for `ie.de..fo.` only if E = l and
   N = a, which the shapes do not support). Not adopted as a reading.
10. Guesses tested and dropped: `harazy` as heresy or charity (a triad foy / ... / charite after the Latin triads
    above); `ielde(e)r` as yield/elder; the mottoes of Richard of Gloucester (`tant le desieree`, `loyaulte me lie`);
    an anagram of `garde la foy`. None fits letter for letter.
11. The Stanford image hosts (stacks, purl, parker) began resetting connections from curl and from the built-in
    browser after about 30 region requests; the crops already fetched were enough for the comparison above.
12. Independent second attempt (a fresh agent given only the images and the printed transcriptions, not the
    conclusions above). Its transcription agrees with James (`p3 p2 l a p2 e d ff p4 y g g gharazy p3 ar`): two
    detached g before `gharazy`, the sign before them y, and the g signs letters, not numerals (they share the flag of
    the g in `gharazy`; the row's 8 has no flag, its 4 is a loop on crossed legs). It read D as a tall two-compartment
    a and N as a round d, and noted that the lower bars of the fourth struck p are rows of dots. Shifts over 23-, 24-
    and 26-letter alphabets, atbash, the following-consonant system, per/par/pro and minim readings, numerals,
    note-letters and the texts on the leaf: no reading. Its judgement: about 90% that the struck-p vowels with or
    without a simple shift give no text here; about 65-70% that the line is not a message (a pen trial or a
    half-understood demonstration of the struck p, the g written in three forms, nearly all letters with ascenders or
    descenders, a practice row of numerals beneath). This weakens the numeral reading in 9.
13. Third pass (13 Dec 2026). Hill-climbing substitution solver on the consensus transcription (struck-p vowels
    fixed; consonants free; a/e plain or free; whole line or the dotted part only; 300 restarts each; la-letters,
    en-modern, fr-1530-despatches without spaces): only chance fits (`iednecessolutumnonalino`,
    `ieqaeelffortsthanadrian`, `iegtempssouriretatquita`), a different one per language, as expected at this length.
14. Other scribbles lower on the leaf (from the 1500-px full image only: Stanford's hosts also refuse Chrome now):
    two short groups that look like letter trials (`aaa b`, `ff... h`). With the three forms of g, they support the
    pen-trial view.
15. Observation, not a reading: `y . g . g . gh` and the z of `gharazy` are all Middle English spellings or shapes
    of the yogh sound, and the same writer spells `Jowthe` (youth), `hage` (age), `hussys` (uses). If `gharazy`
    is his spelling of a word, `heresy` (gh = h, a = e twice, z = s) is the nearest, and `ie`, `iar` could be
    `ye`, `year`; no sentence follows from it.

## Remaining gaps

- The whole line (22 signs). Blocker: `too-short`. With one vowel system known and the consonant signs neither plain
  nor a shift, 22 signs with 15 distinct cannot fix a substitution, and there is no second text in the same hand.
  `gharazy` may be a *vox magica* rather than cipher; no charm with it was found.

## Escalation

- Siblings: no other cipher on the leaf or in MS 96 (James describes none); the numeral row is a pen trial, not a key.
- Clear pages: none relate to the line.
- Known keys: the Porta/Schwenter struck-letter vowels (applied); Bonifatian following-letter (applied); shifts
  (applied).
- Print: James 1912, Bischoff 1954, Sutton and Visser-Fuchs (all read here; no reading).
- Stanford's IIIF host resets connections after about 30 region requests in a session: fetch few, large crops.
- Not tried: other Parker or Jervaulx books with a similar flyleaf cipher (none known); a charm-word index
  (e.g. the *Index of Middle English charms*) for `gharazy`.

## Session log

### 13 Dec 2026 (Claude Opus 5.5, second pass Claude Fable 5.2)

Goal set by Daniel Bourdeau: solve catalogue 3805. Transcribed from the Parker IIIF image, identified the system
from Bischoff's survey, ran the tests above; no reading. Closed as attempted, open.
