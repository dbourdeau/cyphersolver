# Ayer MS 1425: shorthand drafts on the Philippine hydrographic commission (Madrid, 1854)

Status: attempted, open. Not solved; phrases and some sentences are read. Written up as an unfinished attempt on 2 Dec 2026.

Newberry Library, Chicago, VAULT Ayer MS 1425. Catalogue title: "Letters and documents pertaining to the proposal by
Lt. Aureliano Saavedra y Meneses for a commission to prepare hydrographic charts for the Philippine archipelago,
1854 May 13-Aug. 9", 13 items (32 leaves), 21 cm or smaller (WorldCat OCLC 35617485; SNAC resource 7373380). Bought
by Edward Ayer from Pedro Vindel, Madrid, 1904 (pencil note on the last leaf: "Vindel 1904 / 100 pts.").

Photographed by Daniel Bourdeau in the reading room on 2 Dec 2026: 41 photos, numbers 039-079 in
`research/newberry_visit_2026-12-02/3_ayer_ms_1425/` (index: `research/newberry_visit_2026-12-02/INDEX.md`). The
photos are local only (git-ignored). MS 1425 is not in the Newberry's Digital Collections; its two neighbours are
(see "Parallel texts"). The reading-room photos may be published: confirmed by the Newberry by email, December 2026
(open access policy; terms and credit line in `research/newberry_visit_2026-12-02/README.md`).

## What the dossier is

The working file of the head of the Dirección de Hidrografía, Madrid, on the paper that teniente de navío
D. Aureliano Saavedra y Meneses presented in 1854 on a plan to "metodizar y activar los trabajos hidrográficos en el
Archipiélago Filipino". The Ministry asked the Dirección for a report by Real orden (draft order of 28 June 1854,
photos 045-046); the report went in on 7 July 1854 (it is Ayer MS 1426). The writer of the drafts signs with a rubric
only and is never named in the photos. He mentions "mi hijo Angel" (059). Not checked: that he is Jorge Lasso de la
Vega, the director of the Depósito Hidrográfico at that date (his son Ángel Lasso de la Vega was a writer).

| photos | content | script |
|---|---|---|
| 039-044 | cover, Saavedra's covering letter (13 May 1854), docket slips | longhand |
| 045-046 | draft Real orden, 28 June 1854 | longhand |
| 047-054 | letter "A Fortuny, a 1.º de julio 1854" (049/050 and 052/053 are pairs of the same page) | shorthand |
| 055 | letter to Fortuny, 6 July 1854 | shorthand, a few longhand words |
| 056 | letter to Fortuny, undated (sent with the report) | longhand; continues on its back, not photographed |
| 057-058, 060 | letter to Fortuny, 8 August 1854 | shorthand, names in longhand |
| 059 | postscript to it (about his son Angel) | longhand |
| 061-063 | letter to Brigadier Ramón Acha, 9 August 1854 | longhand |
| 064 | letter to Antonio de Morata | longhand |
| 065-070 | a dictamen on carrying out the project, small neat hand (probably the answer to 064; not verified) | longhand |
| 071-077 | "Nota de las ideas mas notables del escrito presentado": notes on Saavedra's paper, order 072, 073, 076, 077, 074, 075 | longhand with shorthand runs |
| 078-079 | list "Halcon, Comisión Hidrográfica de Filipinas" (1833-1838); end note | longhand |

Longhand transcriptions: `plain_A.md` (039-046, 056, 059, 061-064), `plain_B.md` (065-079).

## The script

Francisco de Paula Martí's Spanish shorthand (*Taquigrafía castellana*, Madrid; the 2nd edition of 1813 is on
archive.org, id `A278102`). Identified on 2 Dec 2026 by comparing the signs with Martí's plates (alphabet and
syllabary, joins, terminations): `marti1813/`. It is a shorthand, not a cipher: geometric consonant strokes, a and o
and u written as a tick, a ring and a small cup, e and i left out, termination signs for -ancia, -mente, -dad, -aba,
-ado and others, and the writer's own word signs. Names and technical terms stand in longhand inside the shorthand
(Acha, Ramon, Brig., Ap.o, Filipinas, Calamianes, Cuyo Cuyo, Dep.to).

The working key (alphabet as this hand writes it, terminations, word signs fixed from context) is `KEY_working.md`.

## Prior work

Searched 2 Dec 2026: the web (the shelfmark, Saavedra, the commission), the Newberry catalogue record, SNAC and
WorldCat, the Newberry Digital Collections, `catalogue.json` and `research/leads.json`. No transcription or reading of
the shorthand was found, and the catalogue record does not mention shorthand. The catalogue files the item under
"Morata, Antonio" with added entries for Felix Ruiz de Fortuny and "Hacha, Ramón" (Acha).

## Parallel texts (online, Newberry Digital Collections, open access)

- Ayer MS 1426, "Ynforme sobre un nuevo plan de trabajos hidrograficos en Filipinas por D. Aureliano Saavedra",
  Madrid, 7 July 1854: the report itself, fair copy, initialed, with the list of coasts to be surveyed and the list of
  published charts. Record `https://collections.newberry.org/archive/-2KXJ8ZSJPXU2D.html`; IIIF manifest
  `https://collections.newberry.org/IIIF3/Presentation/Manifest/2KXJ8ZSJPXU2D` (33 images, fetched by curl to
  `research/newberry_visit_2026-12-02/ayer_ms_1426_iiif/`).
- Ayer MS 1424, Saavedra's paper, Madrid, 19 March 1854 (copy): manifest
  `https://collections.newberry.org/IIIF3/Presentation/Manifest/2KXJ8ZSJPXWPO` (12 images, in
  `research/newberry_visit_2026-12-02/ayer_ms_1424_iiif/`).

The manifest id is the record id of the compound object, found through the site's search (the id in the catalogue
field "Unique Identifier" returns 403). The Newberry asks for the credit "From the Newberry Library" and a link.

What they give: the 8 August shorthand letter says "en el informe que he evacuado con fecha de 7 de Julio último"
(read from the shorthand before MS 1426 was found; MS 1426 is dated "Madrid 7 de Julio de 1854"), and refers to the
passage of the report (images 016-017) that asks for the opinion of "alguno de los gefes de la Armada existentes
actualmente en la Córte ... y particularmente el Comandante general del mismo, que accidentalmente se encuentra en la
Península". The notes 072-077 summarise MS 1424.

## Method

1. Cleaned, binarised crops at high zoom (`tools/strip.py` removes the show-through; about 1000 x 480 source pixels
   to 1900 pixels wide is the zoom at which strokes can be parsed).
2. Each sign is traced stroke by stroke into a consonant skeleton with the written vowels, and the Spanish word is
   found that fits both the skeleton and the sentence.
3. The longhand letters by the same writer on the same business give the vocabulary and, for the 8 August letter,
   the content: the letter of 9 August to Acha (061-063) describes what he had written to Fortuny the day before.

Rejected on the way: photo 055 as a shorthand draft of the longhand letter 056 (same opening, different body); photos
047-054 as the draft of the report (the heading is "A Fortuny, a 1.º de julio 1854": a letter).

## Reading

Files: `reading_D_notes.md` (notes 072-077), `reading_working.md` (057, 058), `read_055.md` and `read_058.md` (image
agents' tables; unchecked except where reading_working.md repeats them). State on 2 Dec 2026, not yet measured:

- D, notes 072-077: items 1, 3, 6, 8, 11 have no unread sign (8 and 11 a doubtful word each); 2, 9, 10 are longhand; the other nine have gaps. Control: MS 1424.
- C, letter of 8 August: 057 and 058 l.1-6 connected text with gaps; 058 l.6-14 and 060 not read.
- B, letter of 6 July (055): the frame only.
- A, letter of 1 July (047-054): first pass of every page, `read_047.md`, `048`, `049` (049/050), `051`, `052`
  (052/053), `054`. The agents' own grades: 512 signs, 150 sure, 165 probable, 93 guess, 104 unread
  (first pass 147 and 107; a second look read three signs on 052 as "sobre": l.8 "con mi informe sobre lo", l.13 "sobre todo sobre").
  `tools/match.py` compares unread signs with read ones by shape: the nearest sign is the same word in 183 of 360 control
  cases, so it only suggests; its other suggestions were not firm enough to enter. Clauses on 047-049;
  no full sentence on 051, 052/053, 054. Crops of 047 l.9-10 and 049 l.9-10 checked against the photo and agree; the rest is
  unchecked. There is no longhand parallel for this letter.

### Blind matching test (reported by another session, 2 Dec 2026)

Run by a parallel session; its record is `blind_test.md` (the crops were not re-read here). A reader agent of the same model family matched crops of items 11,
12 and 13 to seven texts (three from MS 1424, four decoys) and chose right 3 of 3 (stated 85%, 90%, 90%). Limits: the longhand
words stayed visible, three passages only, no human check, and it does not test the letters. It reported an extra crossed
sign before "aplicacion", no clear g in "gran", "disposicion" and "ponerse" not traced in item 13, and loose placement of
the first lines of items 11 and 12. The outcome is unchanged.

## Remaining gaps

None of these has an outside blocker except the unphotographed back of 055; they are workable.

- 057 l.3 (one stretch), l.6 end, l.9 (five signs); 058 l.6-14; 060.
- 055: first-paragraph nouns and lines 4-6. The back of the leaf was not photographed (needs physical access).
- 047 l.1-4, 7, 11; 048 l.1-4, 8-9, 11-12; 049/050 l.1-3, 5-7, 10-12; nearly all of 051, 052/053, 054. 054 has no signature or
  date, so the end of the letter may be missing from the photos.
- 072-073 end of item 4; 073 item 5; 076 item 7 small signs; item 13 (074 l.6, 7, 9-11); parts of 14-17.

## Transcription doubts

- none: the shorthand is read from the image sign by sign, not transcribed to tokens; each doubtful sign is graded in the
  `read_*.md` tables. They are not resolved, and no reading is claimed.

## Escalation

- [x] siblings: Ayer MS 1424 and MS 1426, the neighbouring manuscripts, found online and used as parallels
- [x] clear-pages: the longhand pages of the same file transcribed (plain_A.md, plain_B.md); 061-063 describe the 8 August letter
- [x] known-keys: Martí 1813 is the system; the writer's own signs are in KEY_working.md
- [ ] print: not finished. Three web searches found only the Newberry records; PARES answered 429 to every query; the two Archivo
  General de la Marina guides could not be fetched; the search was then stopped. A longhand copy of the 1 July letter was not found
- [x] key-rebuild: 223 checked signs in signs.tsv from the match of the notes with MS 1424
- [ ] retry: 047, 049, 058, 074 and 075 looked at again; 048, 051-055 not; most of letter A's agent readings unchecked
