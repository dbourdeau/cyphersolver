# iviron496: Athos, Iviron 496 (Lambros 4616), item 17, a signed note of 1618 in shifted Greek letters

Status: finished (key recovered from the ciphertext; write-up `docs/iviron496.html`)

Athos, Monastery of Iviron, codex 496, no. 4616 in Spyridon Lambros, *Catalogue of the Greek Manuscripts on Mount Athos* II (Cambridge 1900), pp. 156-157
([p. 157, archive.org](https://archive.org/details/catalogueofgreek0002spyr/page/n174)). A paper book of many short works, dated by Lambros to the 17th and 16th century (Pinakes, diktyon 24093, dates it 1796; see Doubt on the date of the book). After item 17,
an ascetic discourse of Maximus the Confessor in questions and answers, stands a date in clear and a run of letters. Lambros printed the letters with "(= ;)", a question mark:
he could not read them. Found in the sweep `research/sweep_2026-12-27_greek_catalogues/` (lead 12849), read in the vetting of the same day
(`research/vetting_2026-12-27_oldest/`). **The leaf was not seen; everything here rests on Lambros's print.**

## Result

30 letters, `νεζραφ γζφρεγωγανηγζ γρχξρετνζου`. Every letter is moved twelve places in the alphabet of 24 letters, so α and ν, β and ξ, and so on to μ and ω, change places:

`αρσενι οσ ιερομονατοσ ο εκ βερηασ γθ` = Ἀρσένιος ἱερομόνα[χ]ος ὁ ἐκ Βερήας [γθ], **"Arsenios, hieromonk, from Veria"**.

- 28 of the 30 letters stand in words; 27 of them are exactly what the key gives.
- **One letter is changed:** the key gives ιερομονατος. The χ of ἱερομόναχος needs a cipher κ where Lambros prints η. The two letters look much alike in Greek minuscule.
- **The last two letters, ου, are not explained.** The key gives γθ, no word.
- Whether Arsenios copied the book is open: the note stands at the end of a work, but the text does not say it, and the date of the book is disputed.
- **Doubt on the date of the book (added in review, 28 Dec 2026).** Pinakes ([diktyon 24093](https://pinakes.irht.cnrs.fr/notices/cote/24093/)) names the monk Hierotheos as copyist and gives 1796,
  after Politis and Politi 1994, p. 465 (not opened). If that holds for this part of the book, the notes of 1618 and 1621 were copied from an older book. Lambros gives the 17th and 16th century. The reading does not depend on it.
- Βερήας is taken as the writer's spelling of Βεροίας, of Veria (ancient Beroia) in Macedonia. Nothing else was found on where Arsenios came from.
- Counted by words: 6 with the unexplained end as one, 2 holes (ἱερομόνα[χ]ος and the end). The text counts as read under the rule for texts of fewer than 40 words.

**Date.** The note gives the year 7126 and 25 January, which is January **1618**. Lambros printed "= 1518", a slip of a century: for the note after item 16 he turns the year 7129
into 1621, correctly.

## How it was read

- The sweep tried the usual Greek numeral cipher only; it does not fit.
- The vetting took the "word" νεζραφ into the ciphertext (the lead had read it as "written") and tried all shifts of the alphabet, forwards and reversed.
- **Check 1, probably the same man.** The note after item 16, dated 10 April 1621, is in the usual numeral cipher (the ending -ος of the name is printed in plain letters), and Lambros read it: Ἀρσένιος ἱερο, "Arsenios hiero-". The title breaks off; hieromonk is the likely completion, other words begin the same way. It was not used to find the key.
- **Check 2, other shifts** (`shift_test.py`, Greek letter model of `lang/`): of the 47 shifts, forwards and reversed, the shift of twelve scores best, -3.27 per letter; the next is -4.49.
  With the 30 letters shuffled, 13 of 1,000 shuffles reach -3.27 under their own best shift (seed 1618; 15 to 21 with three other seeds, run by the page's reviewer). So the score alone is weak evidence for so short a text; the words and the name carry the reading.

**Claims review.** A separate AI agent checked the page against these files and the printed page on 27 Dec 2026: letters, key, counts and dates confirmed; its corrections are made. A second AI agent (review of #4522, 28 Dec 2026) recomputed the key, the counts and the date, and added the Pinakes record and the works not opened.

## Earlier work

None found. Lambros 1900 has the question mark, and his index lists cipher notes not read under no. 4616 (seen in the text layer only); his corrections at the end of vol. II (pp. 596-598) add nothing (read in the sweep). Three web searches on 27 Dec 2026 and four on 28 Dec: nothing on this note.
DECODE keywords Iviron and Athos: no records. Tomokiyo's list of unsolved ciphers and Lasry's list: not there. **Not opened:** Van Deun's edition of the Liber asceticus (2000), which uses this
book as ms. B and describes it on pp. xliv-xlv; Politis and Politi 1994, p. 465; Lambros's own article on Greek cryptography (named by Gardthausen, Griechische Palaeographie II, 2nd ed., p. 298-300). An earlier reading is therefore not excluded.

## Remaining gaps

- the last two letters, ου - blocker: needs-physical-access; no image of the leaf is online, and the print may have them wrong
- η for κ in ἱερομόναχος - blocker: needs-physical-access; the leaf would show which letter was written

## Transcription doubts

- η (letter 17) - read: η, so τ; checked: image (the printed page, not the leaf), decode; Lambros prints η, κ is needed for χ; the leaf was not seen.
- ο υ (letters 29-30) - read: ου, so γθ; checked: image (the printed page, not the leaf), decode; Lambros prints ου; may be plain, a slip or a misreading; the leaf was not seen.

## Escalation

- [x] siblings: the other cipher note of the book (item 16, 1621) is read by Lambros and names the same man; no third one is printed for this book.
- [x] clear-pages: the date is in clear before the note; nothing else.
- [x] known-keys: the usual numeral cipher does not fit; atbash and all shifts tried.
- [x] print: see Earlier work.
- [x] key-rebuild: one shift gives all 24 values.
- [x] retry: the last two letters tried as plain letters, in the numeral cipher (λχ) and with the shift (γθ): no word.
