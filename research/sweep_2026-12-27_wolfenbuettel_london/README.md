# Wolfenbüttel, London and Trier sweep (27 Dec 2026)

Run by Claude (claude-opus-5-6), one lane of the third wave: end leaves of books dated before 1100 in Wolfenbüttel
(Herzog August Bibliothek, the Weissenburg books first), the British Library (the manuscripts that are back online) and
the St Matthias books of Trier. Looked for: invented signs, letter strings with few vowels, vowels replaced by dots or
by the next consonant, Greek letters or runes used for Latin, numerals used as letters.

**Result: no unread ciphertext found; `candidates.json` is empty.** One known cipher (Sloane 475) was read here more
fully than in the print that was opened. One set of letter crosses not mentioned in its catalogue (Add MS 19725) can be read,
and so can a second line in cipher beside a known one in Trier (Bistumsarchiv 95/132a).

| Place | Books finished | Of | Images fetched for them |
|---|---|---|---|
| Wolfenbüttel | 92 (64 Weissenburg books) | 204 | 1,509 |
| London, British Library | 108 | 366 | 2,189 |
| Trier (St Matthias books) | 12 | 26 | 1,108 |

"Of" is the list of digitised books before 1100 made for this lane: for Wolfenbüttel from the Handschriftenportal, for
London from the BL catalogue (366 codices and leaves; 238 of them were put on a first list from their catalogue text, with
pen trials, alphabets, school and medical books first: 84 of these and 24 others were seen), for Trier the books dated before 1100 in the virtual library of St Matthias.
Each book is in `books_seen.tsv` with the number of images fetched. "Finished" means that the end leaves were seen, not the whole book.

## Method

- Catalogue texts first: Butzmann and the other Wolfenbüttel catalogues (TEI files of the Handschriftenportal), 366 BL records
  and the Trier METS files were searched for Geheimschrift, Runen, Alphabet, Federproben, Neumen, tironisch,
  unleserlich, ungedeutet, cipher, cryptogram, runic, pen trial. Leaves named there were opened first.
- Then pastedowns, flyleaves and the first and last leaves (Wolfenbüttel 4-9 at the front and 6-11 at the back, London 5-8
  and 7-9), about 380 px wide on contact sheets; odd pages were opened at 1,500-1,950 px. A faint or very small line can
  be missed at sheet size.
- Seen whole: Sloane 475 (all 462 images), Trier 564/806, Trier Seminar 100, Trier 1084/115 and Trier Bistumsarchiv 95/132a.
  The sheet script leaves out pages with almost no ink, so a very faint note on an empty page was not seen. For every other book a cipher in the middle
  leaves would not have been seen, unless the catalogue names it.

## Known cipher, fuller reading made here

- **London, BL, Sloane MS 475, ff. 110v-114r** (first part of the book, 1st quarter of the 12th c., so a little after
  the limit of this sweep). Magic recipes in plain Latin with the operative words in cipher, some underlined in red.
  Three ways of hiding are mixed, often in one word:

  | System | Signs |
  |---|---|
  | next consonant for a vowel | b = a, f = e, k = i, p = o, x = u (x also stands for itself) |
  | dots for a vowel | one = a, two = e, three = i, four = o; the scribe sometimes mixes up two and three |
  | Greek letters and shapes | ω = o, H = e, θ = t, p = r, c = s, Γ = g, Λ = l, a barred N = n, a joined ɔc = m (sometimes n); k = c in *canis*, *catus* |

  The transcription, word by word with the reading and how sure it is, is in `sloane475_ff110v-114r.tsv`
  (102 rows: 72 sure, 19 probable, 3 doubtful, 5 open, 3 not text). Own transcription from images up to 1,950 px high.
  - 110v-111r, to find a thief by an eye painted on a wall: silver scum ground *cum albugine ovi*, then a nail
    *capitatum de cupresso* struck *cum malleo*, with a charm that ends *facite et cogite apparere furem*.
  - 111v, love charm to be said to the heliotrope: *Adiuro te heliotropia ... ut quamcumque ex te tetigero, sic eam
    fatias exardescere in amore illius, sicut exardescis in amore solis ...*.
  - 111v-112r, to see in an egg what a distant friend is doing: eggs *in illa die a gallinis fuerint posita*, *Adiuro te
    ovum per deum vivum*, then the likeness *hominis sedentis vel ambulantis*.
  - 112v, a child that will understand crows: milk from a crow's skull *in os infantis tribus continuis diebus absque alio
    victu*.
  - 113r, a sleep from which nobody can wake a person; to turn two friends into enemies by feeding halves of an egg to a
    dog and a cat (*cani ... cato*); a peg from a cart (*cavillem de carro*) under the mattress, to bear a son.
  - 113v-114r, *lacertam viridem vivam*, against a wife's unfaithfulness; a pestle (*pistellum*) under the bed against
    intercourse.
  - Open: `d.ı.T:m::` (110v), the charm words on 111r line 7, `cx̄. dcı N:op: Np: pt:c.` (111v line 10), the end of the
    heliotrope charm, and single words marked "open" or "doubtful" in the tsv. The letter rows on 111r and 111v are to be
    copied on tin or on the hand and are probably not text.

  Print. **The cipher is explained** by Katherine Hindley, "Text over Time: The Written Word in English Charms before
  1350", *Incantatio* 7 (2018), pp. 78-79 (opened, open access): she names the three systems and reads four samples (*in illa
  die*, *Adiuro te ouum per deum uiuum*, *testa cornis*, *inimicos*). Heather Taylor, *Anxiety, Ambition and Agency*
  (PhD thesis, Kent, 2024; opened at the passage, p. 158) says of the thief recipe that "a clumsy cipher" makes it
  "difficult to transcribe in full". Lynn Thorndike, *History of Magic* I (1923), pp. 723-726 (opened) describes the charms and
  says of f. 112v only "Unintelligible letters follow". No full transcription was found. **Not opened**: Hindley, *Textual
  Magic* (2023; a search summary of a review says that its ch. 3 speaks of ciphers in magic instructions); Hunt, *Popular Medicine* (1990), p. 82; Chardonnens, *Anglo-Saxon Prognostics* (2007); Gullick (2014);
  Beccaria (1956); Liuzza (2010). Searches with the names of Olsan, Bozoky, Jolly and Rudolf gave nothing on this cipher.
  The rest of the book (ff. 1-231, 462 images, seen on contact sheets) has no other cipher; its rows of magic characters (ff. 133v, 136r, 137r-138v) are
  treated by Hindley as characters without a sound value.

## Letter crosses read here (not a cipher lead)

- **London, BL, Add MS 19725**, f. 128v, foot (book of the last quarter of the 9th c., perhaps eastern France, at Tegernsee perhaps by
  about 1000). Three groups of capitals set out as crosses, the first faint:

  | | 1 | 2 | 3 |
  |---|---|---|---|
  | top | A T | T I | P O |
  | middle | I L H T O | A T H L I | A T H L I |
  | foot | P A | P O | T O |

  Group 2 has exactly the letters of *at Hipolit*, group 3 those of *at H(i)polito*, and group 1 those of *at H(i)polita*, if its last
  letter is read rightly. Proposal: "ad Hippolytum", a play on the name of St Hippolytus. St Pölten, whose patron is Hippolytus, is said to
  have been founded from Tegernsee; that was not checked. The BL record mentions only a pen trial for an initial on this page.
  One web search found nothing. Not opened: Kerff, *Sudhoffs Archiv* 67 (1983), on the recipes of this book, and Bischoff, *Katalog* II, nos 2379-2380.
- The same book, f. 40r, margin (about 1000): *Hos caracteres scrib[is] in carta et super caput pon[e] in lecto*, then a row of letters,
  `O R E B O K L`(?) and `S R A L +`, cut at the edge. Letters to be copied as a charm, not a text in cipher. Probably in Kerff
  (not opened).

## Other secret writing met, all known or readable

- **Trier, Stadtbibliothek, Hs. 564/806 8°**, f. 64v, foot: five lines with each vowel replaced by the next consonant, `nx vukllkh bidbn
  dfn rkhchbn crkst ...` = Old High German "nu uuillih bidan den rihchan crist ..." (the Trier charm against the devil). Known: the library's description cites Laufner,
  *Kurtrierisches Jahrbuch* 5 (1965), and Schützeichel, *Zeitschrift für deutsches Altertum* 94 (1965); neither opened. The description takes it for
  Latin.
- **Trier, Bistumsarchiv, Abt. 95 Nr. 132a** (Bede, *De temporum ratione*, 9th c., from St Eucharius; the front flyleaves are leaves of a
  sacramentary), front flyleaf II verso, two lines added between the prayers (11th or 12th c. according to the library record):
  - dots and strokes for vowels, `D·mn//s G;·r////÷c//s p;·r ·mn÷: s÷t b;·n;·dict//s` = "Domnus Geruuicus per omnia sit benedictus". Known: the
    record gives it as "Somnus Geruuicus ..." in secret writing. The image has a D.
  - just below, the next consonant for a vowel, `Stbt spnkpfs ft frfnb ffrpx spxmbntkb mbndkt` = "Stat sonipes et frena ferox spumantia mandit"
    (Virgil, *Aeneid* 4.135, with *et* for *ac*). The record does not mention this line. No earlier reading found in one web search; not
    opened: Sauerland's handwritten catalogue (ff. 187r-v), Montebaur, Becker. A pen exercise in a well-known system, so not a candidate.
- **BL, Cotton MS Vitellius E XVIII**, f. 16v (11th c., burnt): an Old English and Latin lesson in secret writing: dots, strokes or x's for vowels
  and the next consonant for a vowel, each with an example. In the BL record; read at once.
- **BL, Cotton MS Titus D XXVII**, f. 13v (Winchester, 11th c.): two notes in the next-consonant cipher, `Frbtfr hxmkllimus ft
  mpnbchxs flsknxs mf scrkpskt ...` = "Frater humillimus et monachus Elsinus me scripsit ...", and the owner's note of Ælfwine.
  Opened, and as printed in the BL record.
- **BL, Royal MS 12 D XVII** (Bald's Leechbook, 10th c.), ff. 30v and 89v: the marginal signs called "cypher" by Cockayne
  (*Leechdoms* II, p. xxxi, opened, no reading) are **neumes**. The ASMMF description (no. 298, opened) says so. Not
  opened: Wright's facsimile, Ker 264, Voigts.
- **BL, Add MS 47967** (Old English Orosius, 10th c.), f. 1r: a line of runes, read here `yrþer / oŋtŋ?ong[g]ong`. Published:
  T. Birkett, "Vine-workers of the Lord", *Anglo-Saxon England* 50 (read only in a page summary), after R. I. Page. Not
  opened: Ker 133, Campbell's facsimile, Bately.
- **BL, Add MS 21917**, f. 71v: `Hbfc Stfphbnxs scrkpskt ...` = "Haec Stephanus scripsit ...". Known; the catalogue cites Madden.
- **BL, Harley MS 1772**, f. 6v: runes, read by Derolez.
- **Wolfenbüttel, 17 Weiss.**, f. 1r: runes, read in Butzmann's catalogue. **74 Weiss.**, f. 119v: "spiritus enim incorruptibilis in omnibus est" in
  uncials mixed with rune shapes, read at once; noted by Butzmann.
- **Wolfenbüttel, 14 Weiss.**, ff. 23v, 38v, 40v: the cipher notes already in the project catalogue (entry 12810). Butzmann reads *ada*
  and *adallandus*. A proposal made here: if the sign like h is a, the red name reads **Audinfridus**. Against it: the sign
  for n must then have two forms, and two searches did not find the name. Förstemann and Glöckner were not checked.
- **Wolfenbüttel, 86 Weiss.**, ff. 216r-218r: Greek prayers with Tironian glosses, known. **24 Weiss.**, f. 223v: Latin
  explicit in Greek letters, plain. **Trier, Seminar 100**, f. 85r: the owner's name Geroardus in Latin and again in Greek letters.

## Doubtful

- **BL, Royal MS 2 A XX** (Royal Prayerbook), f. 49v, foot: a line added below the blood charm, about 35 letters in insular script mixed with Greek shapes, read
  here `(.)reπ?tactoio dionex ocetaτas?.....`, worn at both ends. It looks like garbled Greek, as in the charm above it. E. Kesling, *Early Medieval Europe*
  (author's copy opened), prints the charm but not this line. Not opened: Kesling, *Peritia* 32 (2021), on the Greek of this charm, the first place to look.
- **Wolfenbüttel, 14 Weiss.**, f. 23v: three red signs like ladders, not explained in the catalogue.
- **Wolfenbüttel, 91 Weiss.**, f. 175r, foot: a pen trial that Butzmann prints as `vovo nono meme aolii sacra`; on the image
  the last word of the first line can also be read `aoiu`. Most likely play with syllables; too short to test.
- **Wolfenbüttel, 656 Helmst.**, f. 168v: among pen trials in clear, a row like `Λ ꝛ p q r r` and scattered capitals `G M V N / e / H`. No text.
- **BL, Egerton MS 2831**, f. 1r: three lines in a tall charter hand, badly worn, with a plain alphabet below. Pen
  trials; not read here.
- **Wolfenbüttel, 43 Weiss.**, f. 141r (book of the first half of the 9th c., same scribal school as 14 Weiss.), among pen trials: `globum ze M` and below it
  `Mallbumobum zeplumoa`. It can be pronounced but was not understood; perhaps play with syllables, perhaps Old High German (*ze*). Butzmann mentions pen
  trials on f. 141v only. One web search found nothing. Not opened: Kleiber, *Otfrid von Weissenburg*, pp. 123-128, the first place to look.
- **BL, Harley MS 2886**, f. 3r, foot (canon law, France): one word in Hebrew letters with vowel points, read here פנדציר (about "penedicer"; the
  vowel under the third letter is unsure). Not a cipher. The word was not identified, and the BL record does not mention it. To be shown to a
  Hebraist; it may be a Romance word or a name.
- **Trier, Bistumsarchiv 95/132a**, f. 120v, foot: three lines of Tironian notes with a word or two in clear, under two prayers and Roman numerals. The
  record says only "Schreibübungen". Shorthand, not cipher; not read here.
- **BL, Add MS 47967**, f. 63v, foot: a faint scribble in capitals like a name (Ædel...?). Not read. The alphabet at the head is plain.

## Looked odd, but explained

- Neumes or Tironian notes: 92, 34, 66 Weiss., 532 Helmst.; BL Add 37518 (Tironian lexicon).
- Alphabets and numerals: 2, 91 Weiss.; BL Add 24193, Royal 7 C IV, Royal 8 C III (f. 120r, Hebrew alphabet forwards and backwards), Royal 15 B XXII (Greek numerals), Harley 3095,
  Domitian A IX, Cotton Vespasian D XV.
- Pen trials in clear: 13, 87, 99, 101 Weiss., 156 Extrav. (*adnixique*), 268 Gud. lat.; BL Add 11873, Royal 15 A XVI, Royal 5 E XI.
- Charms in clear: BL Royal 4 A XIV (f. 106v), Harley 3034 (f. 96v), Trier 564/806 (f. 60r).
- Letter crosses and wheels: 14 Weiss. (f. 247r, SALOMON), 2 Weiss. (f. 224r), 70 Gud. lat. (f. 87v, sphere of Pythagoras), Sloane 475 (magic characters).
- Tironian notes, all known as such: 9.8 Aug. 4° (f. 99v, Egyptian days), BL Add 9046 (psalter), Add 21164 (lexicon). Neumes: 4 Weiss. (f. 274v), BL Vespasian B X (ff. 123v-124r),
  Royal 6 A VII (f. 1r), Harley 2674 (f. 187v).
- More alphabets: BL Vespasian B X (f. 122v, the invented alphabet of Aethicus Ister with letter names, a well-known text), Royal 15 B XIX (f. 126r, Greek with numbers), Faustina A X (f. 3r),
  Harley 2805 (f. 1**, 15th c.), Harley 3941/2 (f. 265v), Harley 4978 (f. 151r), Trier 169/25, Trier 95/132a (f. 4r-v, letters with numbers after Bede).
- More pen trials and verses in clear: 33, 34, 35 (ff. 113v-114r, a list of borrowed books), 69, 72, 77 Weiss.; BL Add 17808, Add 18332, Arundel 241, Egerton 873, Harley 863, Harley 2685, Harley 2688,
  Harley 2886 (f. 1v, upside down, Philippians 1:21), Royal 2 E XIII, Stowe 2, Vespasian D XIV.
- Charms: BL Titus D XXVI (f. 79v, against theft, with two rows of characters to copy; in the BL record), Harley 5251 (f. 92v), Trier 564/806 (f. 101r).
- Trier 95/132a, front flyleaf II verso and back flyleaf II recto: "Alta domat dominus gratis beat equa gerentes ..." is the calendar verse whose first letters are the
  month letters A D D G B E G C F A D F.
- 53 Weiss., f. 1r (drawing of the 11th c.): a wheel with single letters in two rings. They are the first letters of the signs of the zodiac (A T G C L V L S S C A P,
  anticlockwise) and of the months. Butzmann calls it a moon cycle. Below it "probatio incausti" in clear.
- BL Vespasian D XX, f. 93r: toothache charm in clear, in print (Storms, no. 52, according to a note in the book; not opened).
- Neumes also in 51 and 53 Weiss. (last leaf), Harley 110, Trier Seminar 40 (f. 1r). Harley 110, ff. 54v-55v: pen trials in clear.
- BL Harley 2674, f. 1r: a cross built of Latin words. Trier Seminar 100, f. 80v: critical signs with their names.

## Hosts

| Host | What happened |
|---|---|
| diglib.hab.de | `/mss/<signature>/facsimile.xml` and the numbered images work and are not in the paths that robots.txt bars. One request per 2 s. From about 03:38 to 03:41 two of our downloaders ran at once, so at double the rate, until the older one was stopped; single large images were also asked for beside the queue until 05:01. |
| bl.digirati.io | IIIF images; needs both sides under 2,000 px. About 04:00 two requests at 2,400 px were answered 403 ("exceeds maxWidth of 2000"). The brief said to stop at the first 403: the queue ran on for about two more minutes before it was stopped. The coordinator then ruled that this message is a size limit, not a refusal, and the work went on at one request per 3 s. At 04:03-04:04 two more requests at 2,000 px got the same answer. After that every request at 1,950 px or less was answered, except one 502 and one 503 (about 04:20), which worked later. |
| searcharchives.bl.uk | Catalogue records; robots.txt allows. |
| zimks68.uni-trier.de/stmatthias | METS and images, no robots.txt (404). Slow, about 8 s an image. |
| digital.ub.uni-duesseldorf.de, digital.ulb.hhu.de | No connection at 03:36 and about 04:14. Essen and Werden books not reached. |
| kar.kent.ac.uk, ojs.folklore.ee, theses.gla.ac.uk, emilykesling.github.io | Theses and articles on single charms; robots.txt read first. All requests answered. |
| handschriftenportal.de | Search and catalogue texts (API). All requests answered. No note was kept of reading its robots.txt first; the next user should read it. |

**User agent.** Until 06:18 the image and catalogue scripts called themselves "Mozilla/5.0", as the brief said; the Handschriftenportal scripts used curl's own name.
At 06:18 the rule was changed to "ClaudeBot/1.0", with a full stop for any host that answers 403 or 429 to it. All queues were stopped and the scripts changed. The first
requests under the new name were answered 200 by diglib.hab.de, bl.digirati.io and zimks68.uni-trier.de (06:18-06:19), and the work went on there under that name.
The other hosts were not asked again, so whether they accept ClaudeBot is not known. The scripts in `scripts/` now send "ClaudeBot/1.0".

**Rights.** The Trier METS file of the Bistumsarchiv book says that images are for personal use, and that publishing or linking them needs the archive's permission.
No image of any library is in this folder.

A mistake in `scripts/sheets.py` left all BL Royal manuscripts off the contact sheets until 05:05. It was corrected and those sheets were
then made and viewed. The next user of the script should compare `books_seen.tsv` with the sheets.

## What is left

- **Wolfenbüttel**: 112 of the 204 books, among them these Weissenburg numbers not seen: 1, 5-9, 11, 12, 27, 38, 39, 41, 52, 54-63, 65-68, 70, 71, 83, 85, 88-90, 94, 95,
  98, 100, 103 (some may be later than 1100 or not digitised; not checked one by one). Of 66 Weiss., 323 and 581 Helmst. only one to four front pages were seen. Then the later part
  of Aug., Helmst., Gud. lat. and the Novi fragments.
- **London**: 154 books of the first list and 104 others. Of Add 11878 and Arundel 213 only the first leaves were seen. Named in the catalogue but not opened: Cotton Caligula A VII (flagged leaf)
  and Domitian A IX, ff. 10r and 11v (runic alphabets, known). Royal 12 E VIII, Royal 8 D I, Harley 2399 and Sloane 1360 were left to the coordinator.
- **Trier**: Seminar 106 (begun, two leaves), Stadtbibliothek 120/1170, 137/50, 152/1230, 180/1247, 188/1187. Six books of the list, now in Berlin, London and Berkeley, gave no
  image list there (the reason was not checked); two more, in Vienna and Wolfenbüttel (1109 Helmst.), were not tried.
- **Düsseldorf** (Essen and Werden books): the servers did not answer.
- **Inner leaves** of every book not named under "Seen whole".
- **For specialists**: the Tironian notes in Trier 95/132a (f. 120v), the Hebrew word in Harley 2886 (f. 3r), the words in 43 Weiss. (f. 141r).
- **Print not opened**: Bischoff, *Geheimschriften* (1954), for Sloane 475 and the Trier lines; Kerff (Add 19725); Kesling, *Peritia* 32 (Royal 2 A XX); Hindley, *Textual Magic* (2023);
  Kleiber (43 Weiss.).
