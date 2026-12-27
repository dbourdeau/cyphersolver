# Sinai microfilm sweep (27 Dec 2026)

Aim: find notes in cipher at the front and back of the manuscripts of St Catherine's, Sinai, oldest books first, on the
Library of Congress (LoC) microfilms of 1950 (public domain). `books_seen.tsv` lists every book and frame looked at.

**State: stopped at 06:15 on 27 Dec 2026, 79 of 350 books seen (316 frames).** The image server of the Library
(tile.loc.gov) answers 403 to Claude's bot under its own name (one request as "ClaudeBot/1.0", 06:15). The images used
here had been fetched before that was known, by a script that gave the browser name "Mozilla/5.0". No more requests
were sent after it was known. Going on needs the Library's permission, or a person opening the frames.

## Method

- For each book the first one or two openings and the last two to four were looked at (two pages a frame, 1200 pixels
  wide). Frame 0002, the film's title card, was left out and is not counted. Nothing between them was seen, so a colophon followed by many later leaves can have been missed.
- Order: books other than hymn books by catalogue date, with the Georgian books of the 9th to 11th centuries mixed in.
- Kept only if the text spells nothing in its own language. Flourished signatures, musical and reading signs, and notes
  in Arabic, Georgian, Syriac or Slavonic are not cipher.
- Prior print was checked by web search only. Pinakes and the Sinai library site are closed to robots and were not
  opened.

## Rows

One row in `candidates.json`: Sinai gr. 362, read here.

### Sinai gr. 362, back flyleaf

Frame 0242, right-hand page, after f. 234. One line and a word, in a later hand than the book. The book is of about 900
in the LoC list; the hand of the note looks to be of the 15th to 17th century (an estimate from the photograph, not
checked by a specialist). Most letters are plain and a few are replaced by dots. Two readings made separately on the
same day agree on the key and the text.

[The line, enlarged](https://tile.loc.gov/image-services/iiif/public:amed:00279380034-ms:0242/pct:56,56,42,10/full/0/default.jpg)

[The whole opening, frame 0242](https://tile.loc.gov/image-services/iiif/public:amed:00279380034-ms:0242/full/!1200,1200/0/default.jpg)

As written, with the replaced letters in brackets:

> οἷ[α] [π]ρὸς [ἄ][λ][λ]ου [μ]ὴ [π][α]θεῖν ὅ[π]ως θέ[λ]εις· [ταυτα], upsilon plain, [κ with a grave: καὶ] σὺ [μ]ηδὲ δρ[ᾶ]ν [ἄ][λ][λ]ῳ θέ[λ]ε ε (one sign, torn)

Reading:

> Οἷα πρὸς ἄλλου μὴ παθεῖν ὅλως θέλεις,
> ταῦτα καὶ σὺ μηδὲ δρᾶν ἄλλῳ θέλε

"What you do not at all wish to suffer from another, do not wish to do to another either": the Golden Rule, as two
lines of verse.

**The clear text is known and confirms the key.** The Ghent database of Byzantine book epigrams, occurrence
[18124](https://www.dbbe.ugent.be/occurrences/18124), has the couplet in Vatican, Reg. gr. 75, f. 101r, dated 982,
under the heading "Γνῶμαι δι᾽ ἰάμβων" (maxims in iambics): "Οἷα προς αλλου, μη παθεῖν ὅλως θελεις / Ταῦτα (καὶ) σοι
μηδε δρᾶν ἄλλο θελε". It was found after the line had been read, so the key does not depend on it. The coordinator of
the sweep found the record and passed on this text; it was not opened again for this file.

| Sign | Letter | Where |
|---|---|---|
| bar with a dot above and below | α | οἷα, ἄλλου, παθεῖν, ταῦτα, δρᾶν, ἄλλῳ |
| three dots, one above two | π | πρός, παθεῖν, and the word before θέλεις |
| three dots, two on the left and one on the right | λ | ἄλλου, θέλεις, ἄλλῳ (the two signs one above the other), θέλε |
| two dots under the line | μ | μή, μηδέ |
| three dots falling to the right, with a grave | κ | καί, in its usual short form (once only; read with the help of the clear text) |
| two dots at mid height | τ, not certain | ταῦτα (once only) |

Open or uncertain:

- The word before θέλεις has the sign for π, so as written it is ὅπως. The clear text has ὅλως: either a slip or a
  carelessly placed λ.
- The first letters of ταῦτα (or ταὐτά) are hidden in the fold, and the sign for τ is seen once.
- The verse ends with θέλε. The epsilon and the torn sign after it are something else and are not read.
- The date of the hand is an estimate.

`known.py "Sinai gr. 362"`: no hits. Two web searches found no earlier notice of the note. Gardthausen's Sinai catalogue (1886), no. 362, dates the book to the 11th century and does not mention the note.
Written up on 27 Dec 2026: `targets/sinaigr362/`.

## Doubtful

- **Sinai gr. 166, inside the front board** (frame 0003): a Greek alphabet and about a dozen loose signs (looped
  crosses, brackets, arcs with dots) scattered on the board. Probably pen trials: there is no line of text. Not checked
  in print.
- **Sinai gr. 284, f. 131r** (frame 0134): two cursive lines at the foot of the last page. Taken as Georgian from the
  letter shapes, not read. A larger image is needed.

## Looked at closely and plain

- gr. 957, front leaf: a badly spelled Greek note on coins (lepta, assaria, denarion), year of the world 6442, indiction
  7 (933/934). The two ringed signs before it are ornament.
- gr. 213, last page: the scribe's dated colophon in capitals (January, year of the world 6475 = 967) and a later
  plain note.
- georg. 15, 20 and 60, last pages: colophons in Georgian with dates in letters used as numerals. They look plain;
  only the date line of georg. 20 was read.
- gr. 961: faint writing on the front board, not legible at this size.
- gr. 8, f. 303r: the list of ekphonetic signs, already known.
- gr. 3 (a pilgrim's note of 1686), 21, 22, 183, 188, 214, 215, 366, 375, 384, 421, 437, 492, 522, 1183, 1185:
  notes, prayers, owners' curses, pen trials and flourished signatures in plain Greek.
- gr. 12, first page: the heading, in abbreviated capitals. It names the readings from Genesis and Proverbs and the feast
  of the Lights; not every abbreviation was resolved.
- gr. 383, end: sayings attributed to the Greek sages and a table of month names.
- gr. 32, 34, 35, 183, 437, 523, 961, georg. 15 and 21: Arabic notes. gr. 958: a Syriac waste leaf. georg. 16:
  readers' notes in the ordinary Georgian cursive. None of these was read.

## Known before this sweep

Sinai gr. 97 f. 108v, gr. 739, gr. 444 and gr. 1162 are dealt with in `research/sweep_2026-12-27_greek_catalogues/`.

## What is left

- `books_not_seen.tsv`: the 271 books of the list that were not looked at. Sinai gr. 444 is among them; its
  "cryptographica" are the most promising of these.
- gr. 12: only the first two frames were fetched, so its last pages were not seen.
- Frames still wanted at a larger size: gr. 362, frame 0242 (the torn end of the line and the fold); gr. 284, frame
  0134 (the two cursive lines at the foot of f. 131r).
- The dot signs of gr. 362 were looked for in the books seen after it (from gr. 366 on in `books_seen.tsv`) and did not
  turn up again. The sheets of the books before it were not gone through a second time for them.
