Status: read. 6,356 of 6,454 words (98.5%), leaves 4 to 37; key recovered from the Hebrew headwords beside the glosses (26 Dec 2026). Awaiting verification by Brice Dudout.

# NLI Ms. Heb. 8° 2550=28: a Hebrew–English Bible lexicon with its English written in a private alphabet

National Library of Israel, Jerusalem, Ms. Heb. 8° 2550=28 (system number 990025805350205171; 002580535 in the older
form). Catalogued as "כתב סתרים למלים עבריות" ("secret writing for Hebrew words"), 19th century, 37 leaves; the record
names Yosef ben Yehuda Lehmann as author and Ribeauvillé (Rappoltsweiler, Alsace) as place. Found on 4 Dec 2026 as the
top hit of the term כתב סתרים in a search of the NLI Ktiv catalogue. It is not in `research/leads.json` or
`catalogue.json`.

## What it is

- **Leaves 4 to 36** are an alphabetical lexicon of biblical Hebrew, 68 pages of about 35 ruled lines: 2,344 headwords.
  A large square letter with a small second letter opens a section, a column in the right margin gives the rest of each
  headword, and the gloss stands on the same line. The glosses are **English**, written left to right in a private
  alphabet of simple strokes, one sign for one letter, words separated (`key.md`).
- **Leaf 37 recto** holds 23 further entries, אזק to לצר.
- **Leaves 1 to 3** are not in cipher. They are the list of the headwords in compressed form (`index_transcription.txt`,
  expanded in `index.tsv`: 2,251 headwords, 41 of them marked doubtful).
- **The text is a shortened copy of William Robertson's Hebrew lexicon** (see "The printed model").

The catalogue's "secret writing" is therefore a plain substitution alphabet for English. Nothing in the volume is a
message. Who wrote it, and why the glosses were hidden, is not known: the author's name and the place are the library's
and were not found on the pages seen here.

One leaf between 27 and 28 has no number (called 27bis here), so the volume has one leaf more than its numbering. Some
openings were photographed twice (FL79716135/136, 139/140, 143/144), and FL79716147 shows two openings in one frame.

## Files

| File | What it holds |
|---|---|
| `lexicon.tsv` | every line: page, image, line, headword, letters as the signs give them (`signs`), modern reading, confidence, words shared with Robertson's entry, note |
| `signs.txt` | the `signs` column alone: the unedited text |
| `reading.md` | the reading, page by page |
| `key.tsv`, `key.md` | the alphabet |
| `index_transcription.txt`, `index.tsv` | leaves 1 to 3 |
| `validation.tsv` | the four blind pages, shape by shape, with the letter the page reader has there |
| `verification/` | the frozen key, the blind shape transcriptions, the held-out test |
| `tools/` | the check scripts, for reference; they were run in a working folder on per-page tables (`out/<page>.tsv`), the OCR text of Robertson and a list of King James renderings, none of them in the repository, so they do not run from here as they stand |
| `first_pass/` | the files of 4–5 Dec 2026, superseded and wrong in places |

## Access

- NLI IIIF, no login: `https://iiif.nli.org.il/IIIFv21/<FL>/pct:x,y,w,h/<width>,/0/default.jpg`, `pct` in whole numbers.
  Full-size images are about 6,464 pixels wide and quite legible. Leaf 4 is FL79716125, leaf 37 FL79716161.
- **Image terms.** The library's IIIF manifest and `info.json` point this item to its terms page "nli-copying-prohibited".
  That page was behind a bot check on 26 Dec 2026 and its text was not read. No image of the manuscript is in this
  repository or on the site; the page links the library's images.

## Method

1. (4 Dec 2026) The Hebrew headwords stand in clear beside the glosses. Rare headwords have nearly unique King James
   renderings; writing those English words under the signs gave one consistent letter for each sign. The key therefore
   comes from plain text in the same volume.
2. (5 Dec) The alphabet was extended on leaves 4 to 7.
3. (26 Dec) Twenty-seven sign shapes and their letters (23 different values) were written down and fixed (`verification/key_v1.tsv`). Four page
   sides were drawn at random from the 60 sides of images 129 to 160 and transcribed as shapes only, by two agents that
   were given no letter values, no language and no headwords. The test was frozen and pushed before it was measured.
4. (26 Dec) All 69 pages were read from enlarged line images by eight agents (Claude), each given the alphabet and a list
   of King James renderings by Strong's number. That list was cut off after מ by a download error, so the readers of נ to
   ת worked without it; they still knew the King James Bible and, for the order of entries, Pike.
5. (26 Dec) Robertson's lexicon was found **after** the reading was finished. It was then used to recheck the doubtful
   words. Ten marks of doubt were removed where the signs already spelled the word Robertson has; where the signs do not
   spell it, the word stays marked and counts as a hole. The `note` column quotes Robertson in each case.
6. (26 Dec) A last comparison looked for words read with confidence that neither Robertson nor the King James Bible
   supports. About 450 lines had one; the list was read through and 23 lines were compared with the image again. Four
   words were wrong and are corrected, each on the signs: פלה "a feigned name" (read "same"), שוב "rested" (read
   "renewed"), שבח "silent" (read "talent"), בדלח "the name of a tree" (read "same";
   found by the claims reviewer). A search for every word that one swapped sign would turn into a word of Robertson's
   entry then found no other. The first two were found by the frozen
   key on the blind pages. So a few such slips between near-equal strokes (s and t, a and i, n and m) must be expected
   among the words that no outside text supports.

## Checks

| Check | Result | Control |
|---|---|---|
| Held-out test v1: frozen key on four pages transcribed blind, share of letters in King James words | 0.6741 | best of 200 shuffled keys 0.0350 (`verification/RESULT_v1.json`, VALIDATED; `python tools/holdout/check.py nliheb2550`) |
| The same four pages: words of four or more letters straight from the frozen key, found in Robertson's entry for that line | 197 of 312, 63% | 0.4% on average, 1.9% at best, for 20 shifted entries |
| The same four pages: frozen key against the letters of the page readers | 96.9% of letters, 360 of 432 words identical | |
| Glosses against the King James renderings of their own headword | 73.5% of 2,250 lines share a word | best of 200 shuffles 2.4% |
| Glosses against Robertson's entries aligned in order | 3,910 of 4,761 words, 82.1%, on the 2,032 lines that could be aligned | 0.8% against the seventh entry on |
| Headwords of the lexicon found in the index of leaves 1 to 3, read separately | 2,176 of 2,341 lines, 93.0% | |
| `docs/_validate.py` on the four blind pages | pass | |

The page readers had the list of King James renderings before them for the first half of the alphabet (Method 4), so the
fourth row is not independent of the reading. Robertson was found after it, and was then used for the corrections in
Method 5 and 6. A match in the Robertson row means the same first five letters.

**How slips are counted.** 39 words are bracketed because a letter is wrong or missing and the word is not what the signs
spell; they count as not read. Other odd spellings (miditated, blisphamed, sacret, filicity, tthe, tre, highlinder) are
counted as read and given in modern spelling in `reading.md` without a mark; the line between an old spelling and a slip
is a judgement. The `signs` column always has the letters as written.

The alignment used in the second row was made from the page readers' text, so that row tests the key, not the
alignment. The page readers, the shape transcribers and the author of the key are all the same model, Claude. **No
person has yet compared the reading with the manuscript.**

One flaw in the blind sheet: one specimen labelled the same small hook in two ways (HK, and as part of a joined figure),
and one labelled an h as LC where the ink is a t with a hook. The transcribers' files were not changed for it.

## The printed model: William Robertson's lexicon

Found on 26 Dec 2026 from the old spelling of the glosses. William Robertson (d. 1686?) printed a compendious Hebrew
lexicon in English in London; the catalogues give 1655 for *The Second Gate, or the Inner Door to the Holy Tongue*, and
the preface of the reprint gives 1654. The copy used here is the reprint: *Robertson's Compendious Hebrew Dictionary*,
corrected by Nahum Joseph, Bath 1814 (archive.org `robertsonscompen00roberich`), read in its OCR text. **The first edition
was not seen** (the Internet Archive has Robertson's *First Gate*, 1654, a grammar, and his *Key to the Hebrew Bible*, 1656, but
no copy of the *Second Gate* was found there), so it is not known which edition the writer used.

- Entries run in the same order with the same senses, often the odd ones: גלב "a barber, or a chirurgeon" (manuscript
  "a barber a surgeon"); גלה "exile ... looking-glasses" ("exile a looking glass"); גזז "mown grass"; הר "mountaineer, or
  highlander" ("highlander"); דכף "a lapwing, or woodcock" ("a lapwing a cuckoo a bittern"); אשר "a wall, a myrrh tree"; יבל "a ram; also the year of
  jubilee"; אבן "stools for women's travail, and potter's wheels" ("a potters wheel stools").
- Measured on word order: the longest run of gloss words that appear in the same order is about 1,800 in Robertson 1814,
  908 in Pike 1811 and 693 in the dictionary at the end of Udall's *Key of the Holy Tongue* (1593); shuffled glosses give
  about 200. The three texts are OCR of uneven quality, so the ranking matters more than the figures.
- 312 of the 2,344 lines found no match in the automatic alignment. Many are very short glosses or places where the
  OCR is broken; they were not checked one by one.
- The writer shortens, and sometimes differs: at אביב Robertson has "our month of March", the manuscript "august".

**This replaces the finding of 5 Dec 2026** that Samuel Pike's *Compendious Hebrew Lexicon* (1766) was the model. Pike has
many of the same roots in the same order, as any root lexicon does, but fits half as well.

**Spelling and date.** The glosses use older spelling throughout: iudge, ioy, vertue, staffe, musickal, panick, rubie,
dromedarie, murtherer. The alphabet has no separate j and does not separate u from v. This could come from the printed
model or from the writer. The library dates the manuscript to the 19th century; nothing here tests that date, and the
question is open.

## Corrections to the first session (4–5 Dec 2026)

- Three of the five words on leaf 37 that opened the alphabet were misread: זלזל is glossed "a branch", not "sprig"; the
  entry taken for חרול "nettle" is חדל "to desist"; יאת is "to acquiesce", not "to appertain". "The almug tree" (not "a")
  and "offering" stand. The alphabet itself held, because leaves 4 to 7 fixed it independently.
- The **point is the article "a"**, not a divider between senses. Of 1,602 points followed by a word, about ten stand
  before a vowel, while "an" is written out 152 times before a vowel or h; "the . trunk of . tre", "set in . row"; and it
  serves inside words (". gate" agate, ". bundence" abundance). It is read as "a" 1,605 times and left as a point 15 times,
  where the article makes no sense.
- a and i **are** separate signs: a short dash and a longer one.
- Leaves 7 to 10 are legible in the full-size images; "illegible" came from small crops.
- j, q, x and z: q is a tall S, z a small 2-shape, x is written with the ch sign, j with the i sign.

## Prior work (contamination question)

- No earlier reading was found, which describes the search and does not prove there is none. Searched: the NLI record; the
  repository's catalogue, leads and targets; the `unsolved.htm` snapshot of Tomokiyo's list; DECODE by keyword ("Ribeauvill",
  "Rappoltsweiler", "Hebrew English": no record); the web, for the alphabet as a published shorthand and for a Lehmann of
  Ribeauvillé.
- The NLI record cites the library's 1960 acquisitions list (p. 25, no. 129). It was **not opened**.

## Transcription doubts

- a / i (every occurrence) - read: by the length of the dash; checked: image, decode, transcription; on the blind pages the shape agrees with the word in 278 of 292 places
- u / v / w (every occurrence) - read: by the word; checked: image, decode; u and v share one sign, w has its own in most places
- שיד, 34r 11, "cove" - read: [?cover]; checked: image, decode; the signs give c-o-v-e
- כהה, 17v 12, "sod" - read: [?sad]; checked: image, decode; Robertson has "sad, or sadness"
- יבל, 15v 34, "an arm" - read: a [?ram]; checked: image, decode; Robertson has "a ram; also the year of jubilee"
- צלח, 28v 29, "curse" - read: [?cruse]; checked: image, decode; Robertson has "a cruse, or a little plate"
- קפא, 30v 7, "curled" - read: [?curdled]; checked: image, decode; Robertson has "he curdled"
- עלע, 26v 1, "lacked" - read: [?licked]; checked: image, decode; Robertson has "he licked, or he sucked up"
- תמה, 36r 28, "wounded" - read: [?wondered]; checked: image, decode; Robertson has "wonder or amazement"
- קנ?, 29v 22, "castle" - read: [?cattle]; checked: image, decode; the headword is not placed either
- צהר, 28v 5, "chimest" - read: [?chemist]; checked: image, decode; no support in Robertson
- רנב, 32r 19, "starr" - read: [?star]; checked: image, decode; no link with the headword found
- חרס, 14v 21, "otion" - read: [...]; checked: image, decode; letters clear, no word found
- the other words marked [?...] or [...] - read: as marked; checked: image, decode (the `signs` column is the letter-by-letter decode); each has its reason in the `note` column of `lexicon.tsv`
- 39 words with a letter wrong or left out by the writer - read: corrected in [ ]; checked: image, decode; the letters as written stay in the `signs` column

## Remaining gaps

Holes by the strict count: 98 of 6,454 words (7 unread, 52 probable, 39 corrected slips). The points for the article are
not counted as words.

- 7 unread words (14v 21, 15v 20, 19r 27, 19v 3, 24r 30, 24r 34, 25r 2) - blocker: illegible; blots, wet-ink offset, half-erased or unfinished words, one with clear letters and no sense
- 52 probable words, marked [?...] - blocker: open-codes; the letters are smudged, abbreviated or do not quite spell the word the sense wants
- 2 glosses rubbed out by the writer (נשל and נתע, 23v 19 and 31) - blocker: illegible; only traces are left

## Escalation

- [x] siblings: one volume, no companion named in the NLI record; none found
- [x] clear-pages: the headwords and the index on leaves 1 to 3 are the clear text; both transcribed in full
- [x] known-keys: web search for the alphabet as a published shorthand, nothing found; no key of the same hand known
- [x] print: Robertson's lexicon found as the model and the lines aligned with it (312 of 2,344 found no match); the library's 1960 acquisitions list not opened
- [x] key-rebuild: q, z, x and the joined forms added from the full reading; a and i separated
- [x] retry: every doubtful line compared again with Robertson's entry on 26 Dec 2026; ten doubts settled

## Open questions, outside the reading

- Which edition of Robertson the writer had; the 1655 edition should be compared.
- The date and the writer. The library's grounds for "19th century" and for Lehmann are not on the pages seen.
- The library's 1960 acquisitions list, p. 25, no. 129.

## Steps

The dated steps are in `profile.json`. In short: 4 Dec, the square-letter leaves were first taken for a cipher and
tested as one (all negative, as they should be for a word list), the glosses for a shorthand, then for German or
French; the English cribs opened them the same day. 5 Dec, Pike found, leaves 4 to 6 transcribed, work paused. 26 Dec,
frozen test, full reading, Robertson.
