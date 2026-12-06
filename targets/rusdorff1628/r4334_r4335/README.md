# R4334 and R4335: two Latin letters from London, March and April 1624, in a one-letter shift

Work of 5-6 Dec 2026. Contributor: Brandon Murphy - zoomequipd, working with Claude (Anthropic).

## What these two records are

DECODE lists R4334 and R4335 as "Rusdorff to Oxenstierna, 1628", symbol set "Alphabet", not decrypted. On the images:

| record | image | content |
|---|---|---|
| R4334 | 1 | address leaf: *Illustri et generoso D(omi)no Axelio Oxenstiern Libero Baroni in Kimeta D(omi)no Fiholm et Tidon Equiti Aurato Regni Sueciæ Cancellario*, two seals |
| R4334 | 2 | the letter, 48 lines, dated *Londini 12 Martii 1624*; a list of the cipher words in clear in the left margin and at the foot, in another hand of the time |
| R4335 | 1-2 | a letter of 20 lines dated *Londini 20° Aprilis 1624*, followed on the same page and the next by a copy of a commission of James I for the French marriage treaty, dated Westminster 10 April 1624 |
| R4335 | 3 | address leaf to Axel Oxenstierna, with "Stockholm" |

So both letters are of **1624 and from London**, not 1628 and The Hague. Neither imaged page carries a signature. The
sender is given here as the archive has it (the volume is the Rusdorff bundle of the Oxenstierna collection, E 701);
see "Open points" below.

## The cipher

Most of each letter is plain Latin. The names and the sensitive words are written in ordinary letters that make no
sense as they stand: `Qdfhr`, `Rtdbhæ`, `Knmchmh`. **Each letter stands for the letter after it** in the 23-letter Latin
alphabet (a b c d e f g h i k l m n o p q r s t u x y z), and z stands for a:

    cipher  z a b c d e f g h i k l m n o p q r s t u
    plain   a b c d e f g h i k l m n o p q r s t u x

`Qdfhr` = *Regis*, `Rtdbhæ` = *Sueciæ*, `Knmchmh` = *Londini*, `Dubdkkdmshzl` = *Excellentiam*, `Idmrhmfsnm` =
*Kensington*. The ligature æ is left as it is. Plain y and z do not occur, so cipher x and y are not attested. Capitals
and word division are kept, which is why the cipher gives itself away at the first word.

`decode.py` applies this to the transcriptions and stops with an error if a cipher word holds a letter outside the
alphabet. Over the two records: **223 cipher words, about 1,480 cipher letters, every one decoding to a Latin word
that fits its sentence**; 12 letters are marked doubtful or supplied (list below).

## This was known before: credit

1. **The receiving chancery.** R4334 has, in the margin and at the foot, every cipher word written out in clear, keyed
   by small letters above the line (a. *Sueciæ Regis*, b. *Jacobi Spencij de Wormston* …). The letter was deciphered
   when it arrived.
2. **A later archivist.** Key record R4328 (Chifferklaver låda II, 155) holds a loose note, with a reconstructed key
   table for Oxenstierna's correspondence with Rutgersius in 1625. It says (in Swedish) that the Oxenstierna collection
   holds several letters from Rusdorff to Oxenstierna written in secret writing, and that "the whole secret is given
   away by the first words: `Hkktrsqhrrhld Cnlhmd` (*Illustrissime domine*), from which it appears that instead of the
   right letter the one next before it in the alphabet has been used, and z instead of a". A pencil line in the same
   record reads "Skänkt 1880 av S. Hammarstrand till M. G. Schybergson" (given in 1880 by S. Hammarstrand to
   M. G. Schybergson); that the note itself is Hammarstrand's is my inference from that line.

What is new here is therefore not the method. It is: the two DECODE records identified, dated and read in full, with a
transcription, a decoder and a translation; and the link between the note in R4328 and these records.

Search for a printed text (5-6 Dec 2026): four web searches for the letters (Rusdorf, Oxenstierna, London 1624,
Stewart, Spens; Cuhn 1789; *Consilia et negotia* 1725; Oxenstierna's *Skrifter och brefvexling*) found no edition of
either letter. That is a search of what is findable on line, not of the books themselves; Cuhn 1789, Loen 1725 and
the printed Oxenstierna correspondence were not opened. For the commission, the OCR text of Rymer's *Foedera* vol. 17
(1704-35 edition, Internet Archive) was searched: it prints a commission for the same two men on the same marriage,
dated Westminster in May 1624, but in **different words** (*Cum firma & felix Pax & Amicitia sint inter Nos…*). The
text copied in R4335 (*Quum primum et præcipuum humanæ societatis vinculum in Coniugio…*, 10 April) was not found
there. Only the formulas agree (*Sponsalibus per verba de futuro … Matrimonio per verba de præsenti*).

## How far the reading is checked

- **First reading:** three subagents (Claude Sonnet) transcribed the three text pages from enhanced strips.
- **Second reading of the cipher words by other subagents: failed.** They could not tell g from q at their image size,
  and one of them chose by the sense. Their result is not counted as a check.
- **My own reading:** I read every cipher word on the strips and corrected the first reading (mostly g for q; also
  `Gzhtr` *Haius*, `rod` *spe*, `Bzqnkn` *Carolo*, `Czmshrbh` *Dantisci*, `dqqzrrd` *errasse*, `Rd-qdmhrrhln`
  *Serenissimo*). In this hand q has a straight tail and g a looped one, and the two are distinct on the strips. But I
  read with the Latin in view, so **this is not a context-free reading**: no shuffled tile test was made, and where a
  glyph is unclear the sense decided. Each such place has a `(x|y)` mark.
- **The margin list of R4334** is an independent witness of the time for the words it gives (nearly all the cipher words of that letter): it agrees with the
  decode in every word I can read in it. It is in a difficult cursive, and I read it with the decoded text beside it.
- The clear Latin between the cipher words is the first reader's transcription, corrected where I noticed an error
  while checking the cipher words. It was not collated word for word; doubtful words have `[?]`.

Doubtful or supplied cipher letters (12):

| place | written | decoded | note |
|---|---|---|---|
| R4334 l. 20 | `(C\|G)zmshrbh` | *Dantisci* | capital under the reference letter; margin gloss h read as [?Dantisci] |
| R4334 l. 31 | `[b]ztshnmd` | *cautione* | first letter under a blot, supplied from margin gloss u. *Cautione* |
| R4335 1.21 | `Aqhszm(m\|n)hæ` | *Britanniæ* | minims |
| R4335 1.31 | `G(d\|h)mqhdsszl` | *Henriettam* | |
| R4335 1.32, 2.13 | `Kt(c\|e)nthbh`, `Kt(c\|e)nthbn` | *Ludouici*, *Ludouico* | |
| R4335 1.32 | `(Q\|C)dfhr` | *Regis* | capital |
| R4335 2.18 | `ets(t\|h)qn` | *futuro* | |
| R4335 2.19 | `oqærdms(h\|d)` | *præsenti* | |
| R4335 2.20 | `(C\|B)nlh-mzl` | *Dominam* | capital |
| R4335 2.30 | `gt(h\|i)b` | *huic* | |
| R4335 2.33 | `(B\|K)nllhrrzqhh` | *Commissarii* | the capital looks like K on the image; the sense needs B |

## What the letters say

Full text in `r4334_decoded.txt` and `r4335_decoded.txt`; English in `translation.md`.

**12 March 1624.** A first letter: the writer takes up a correspondence he has been invited to, out of zeal for "the
better cause" and admiration for the King of Sweden. He works beside Sir James Spens of Wormiston. Together they have
tripped up Robert Stewart, "leader of eight thousand": Stewart had got letters of undertaking from the King of Great
Britain for eight thousand men for the King of Poland, by fraud, sealed in secret by the authority of the Duke of
Lennox a few days before his death; the King, shown the truth, replaced them with others that are worth nothing. The
writer got hold of the first letters and gave them to Spens to send to Sweden, and advises spreading the story at
Danzig and in Poland. "As for the signs by which the more secret things are to be conveyed, you will find them
explained in Sir Spens's letter." Then, wholly in cipher: *rivalry is growing here between father and son; the father
shrinks from war, the son thinks peace a disgrace to himself. For the son stand the Duke of Buckingham and the
people; for the father only those who cannot stand unless he wins. A few days of the Parliament will show.*

**20 April 1624.** The son's eagerness and the outcry of the people have won; war is decreed by the father, but
without enemy, place or time being named. The treaties with Spain on the Palatinate and the marriage are broken off.
The Earl of Carlisle, James Hay, is about to leave for France to treat for the marriage of Henrietta Maria; the
writer copies his commission (James I appoints Carlisle and Henry, Baron Kensington; Westminster, 10 April 1624).

These fit known events: the Duke of Lennox died in February 1624, Parliament sat from February 1624, the Spanish
treaties were ended that spring, and Carlisle joined Kensington in Paris for the French match. I have not checked the
letters against the historical literature beyond that; one search result (the St Andrews SSNE database) lists a
letter of Spens to Oxenstierna of 10 March 1624 on Stewart's levy, which may be the "Sir Spens's letter" meant here.
Not seen.

## Open points

- **Sender.** No signature on the imaged pages. The archive files the letters under Rusdorff and the note in R4328
  says so too. The writer calls James I *noster Rex*; I have not tried to settle whether that fits Rusdorff.
- **Old or New Style.** The dates are given as written. A later pencil note at the top of R4335 reads "d. 10 Apr.
  1624" against the letter's own "20° Aprilis": either the archivist took 20 April as New Style, or took the date of
  the commission. Not settled.
- **The commission text** differs from the one in Rymer. Whether R4335 copies an earlier draft, another instrument or
  a version made for sending abroad is not known.
- **The clear Latin** wants a word-for-word collation, and the margin list of R4334 a reading by someone at home in
  that cursive.
- **R4333** is a different cipher (German, numbers); see `../r4333/README.md`. Under the one-key rule these two
  letters probably belong in a folder of their own; I have left that to the maintainers.

## Files

- `r4334_transcription.txt`, `r4335_transcription.txt`: line-for-line transcription, cipher words in `{…}`.
- `decode.py`: the decoder (plain Python 3, no other requirements).
- `r4334_decoded.txt`, `r4335_decoded.txt`: its output, decoded words between asterisks.
- `translation.md`: English translation.

Images are DECODE's (public records R4334, R4335; key record R4328 is also open without a login) and are not
committed.
