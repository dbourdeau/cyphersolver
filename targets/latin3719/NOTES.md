# latin3719: BnF Latin 3719, f. 109r, verses with each vowel moved two letters on

Status: finished (all five coded pieces and the broken-off start read; the BnF catalogue already gives the rule and two of the verses; write-up `docs/latin3719.html`)

Paris, BnF, Latin 3719 (Gallica `btv1b52502489w`, colour), a small composite volume from the abbey of Saint-Martial in Limoges, known for its songs. Its last gathering (ff. 109-116, notice, unit 8) is of the
beginning of the 13th century: ff. 109v-113v and 115v are in the hand of Bernard Itier, the abbey's librarian, with the dates 1207 and 1210. F. 109r (view 227) is a page of
pen trials in two hands of the beginning of the 13th century (notice): verses in clear at the top, three of them Ovid's, then a note naming "Magister Dur[andus]", official of the court of Limoges, then the coded lines, then single letters.
Found on 28 Dec 2026 in the machine-read text of the CoMMA database (`research/comma_pilot_2026-12-28/`), by an AI agent reading the lines that look least like language.

## Result

    Dym g          Cydltg cgll qyglqqyqr            Dum e...   Audite celi que loquor
          Dlxt dqmlnys dn~q mgq                     Dix[i]t dominus domino meo
    Dym tgngq flqrgm dym sgntlq flqrls qdqrgm       Dum teneo florem, dum sentio floris odorem,
    Prgtgltl mqrls ygtgrls qygrgcqrdqr cmqrls       prete[r]iti moris veteris que recordor amoris.
    .Q. mqncchl nlgrl nqn gstls Cd plngylc plgrl    O monachi nigri, non estis ad pinguia pigri.

Translation in `translation.txt`. 147 letters in 29 written words. 82 of the letters are c, g, l, q or y.

**The rule.** Each vowel is written as the second letter after it: a = c, e = g, i = l, o = q, u = y (alphabet a b c d e f g h i k l m n o p q r s t u x y z). Other letters stand for themselves. The cipher does not mark
whether c, g, l or q is a vowel or itself; it is itself in 13 places (listed in `decode.py`), always where the word allows nothing else. y is always u.

**What they are.** Two Bible openings: Deuteronomy 32:1 (*Audite caeli quae loquor*) and Psalm 109:1 in the Vulgate (*Dixit Dominus Domino meo*); then a couplet of leonine hexameters on a flower and an old love;
then one hexameter against the Black Monks, that is the Benedictines. Saint-Martial was a Benedictine house, so the jibe is aimed at the monks who owned the book. Who wrote it is not known.
R. Greene, *The Spanish Masquerado* (1589), prints a related couplet as a censure of monks: "O Monachi nigri, non estis ad impia nigri [so printed], / Atra notat vestis, qualis intrnisceus [sic] estis"
(http://www.oxford-shakespeare.com/Greene/Spanish_Masquerado.pdf, p. 14).
The notice refers for the flower verse to Walther, *Proverbia*, no. 6746, and for the monks to nos. 19504-19505, and both verses are known from other manuscripts (archive.org full-text search, 29 Dec 2026, extracts only): L. Hervieux, *Les fabulistes latins*, prints the couplet inside a tale whose hero "uerberatus [est], quia fecit hos uersus, quando in orto rosam tenuit";
Walther, *Proverbia* (1963), and Hilka-Schumann, *Carmina Burana* (1930), print "O monachi nigri, non estis ad impia pigri! Atra notat vestis, quales ...". So the usual text has *impia* and this page *pinguia*. Searches for the coded words (flqrgm, mqncchl) found nothing.

## Earlier knowledge

- **The BnF notice, unit 8** (https://archivesetmanuscrits.bnf.fr/ark:/12148/cc61666m/cd0e2658) quotes *Dum teneo florem dum sentio floris odorem...* and *O monachi nigri non estis ad pinguia pigri* and says that these two
  texts use a cryptography in which a is replaced by c, e by g, i by l, o by q and u by y. So the rule and two of the pieces were known. It does not mention *Dum e*, *Audite celi* or *Dixit dominus*, and gives only the first line of the
  flower couplet. The notice is the text of the printed *Catalogue général des manuscrits latins*, VI (pp. 821-822 as cited there), which was not opened. **Found only during the write-up**, after the reading: the first look at
  the notice stopped at its main page, which lists the two verses without a word on the cipher.
- One of the notice's 100 scanned bibliography cards (Gallica `bpt6k1400305`, image 967; all 100 were read) says "f. 109 - clé d'une cryptographie" and compares the pen trials with those of Latin 3237.
  No written key is visible on either side of the leaf (views 227, 228). The card may mean the coded lines.
- H. Duplès-Agier's edition of Itier's notes, *Chroniques de Saint-Martial de Limoges* (1874, full text searched), quotes f. 109 but none of these lines.
- B. Bischoff's survey of medieval ciphers (MIÖG 62, 1954), p. 4, no. 11c, "through a more distant consonant", has one example, Ainard of Saint-Èvre (10th century): d g l r z. The rule c g l q y is not there, nor in no. 11 a, b, d or e.
- Web searches on the verses, the shelfmark and the cipher found nothing more. DECODE itself was not searched.

## How it was read

An AI agent reading odd lines for the sweep reported the lines as consonant-heavy and regular. The letters c g l q y crowd where vowels belong; each is two places after a vowel, and the rule gave Latin
at once. No key and no plaintext was used. The full page and enlarged native-size crops were then transcribed letter by letter. The notice, seen later, gives the same rule and the same words for the two verses it quotes.

**Second transcription** (`blind_transcription.txt`): a separate AI agent saw only enlarged strips, was told that the words are not normal Latin, and reported shapes. It agrees on the letters except where it says itself
that shapes are hard to separate (r, t and i before l; u and n; the round m), and it read the capital C and Q as E. It did not cover the first two words of line 1. It is of the same model family.

**The same rule elsewhere.** The CoMMA database (32,763 manuscripts) was searched for this rule by letter statistics and by common phrases: nothing else above wrong-key controls.
The BnF notice of Latin 3237, the companion volume with Itier's notes, mentions no cipher on its main page; its images were not paged.

## Transcription doubts

- prgtgltl (line 4) - read: preteiti; checked: image, decode, transcription; no r between g and l at native size, so *preteriti* lacks its second r: the scribe's slip, supplied in brackets.
- dlxt (line 2) - read: dixt; checked: image, decode, transcription; no second l is written, *Dixit* is supplied.
- mgq, mqncchl, cmqrls: the round m - read: m; checked: image, decode, transcription; the blind reader saw c+v or c+m; an uncial m, as the sense wants (meo, monachi, amoris).
- sgntlq (line 3) - read: nt; checked: image, decode, transcription; t looks like c; *sentio*, as in the notice.
- nlgrl (line 5) - read: n; checked: image, decode, transcription; the first letter is smudged; *nigri*, as in the notice.
- ends of lines 3, 4 and 5 - read: m, s, l; checked: image, decode, transcription; rubbed at the edge of the leaf; the rhymes odorem, amoris, pigri fit.
- mark over the s of ygtgrls (line 4) - read: a flourish; checked: image, decode, transcription; no abbreviation is needed.

## Remaining gaps

- the word begun after "Dum" on line 1 - blocker: too-short; the scribe wrote one letter and stopped.

## Escalation

- [x] siblings: ff. 108v (view 226) and 109v (view 228) seen; no other coded line. The machine text of the whole volume was searched with the same key.
- [x] clear-pages: no clear copy of the lines on f. 109.
- [x] known-keys: the common vowel cipher and Ainard's rule do not fit.
- [x] print: BnF notice and its unit 8, its 100 cards, the 1874 edition, Bischoff, web searches.
- [n/a] key-rebuild: every letter has a value.
- [x] retry: all doubtful words read again on native-size crops.
