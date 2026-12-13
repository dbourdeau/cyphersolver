# Gotha Arabic manuscripts: secret scripts in Pertsch's catalogue (30 Nov 2026)

## Status at a glance (end of 30 Nov, plus a follow-up paragraph added 13 Dec; the sections below are the working log, in the order things happened)

**What the sweep found.** Pertsch's Gotha catalogue (1878-92) names about a dozen manuscripts with secret scripts. Five are online
(A 26, 1299, 2095, 2507, 2758); 1373, 1303, 1261 and the other magic numbers are not. Looked at: A 26 fol. 225r (a cipher alphabet with the
Arabic letter under each sign), A 2758 fol. 120v (a tree alphabet), and **A 1299, the treasure book, which has running sign lines**
on fols. 34v, 36r-36v, 102r, 106r-106v, 111v, 117r-117v. A 2095 and A 2507 are unopened.

**The one live lead: Gotha A 1299 with its Paris copy BnF Arabe 2764** (de Slane no. 2764, Ancien fonds 816, on Gallica
`btv1b110024829`; sibling de Slane 2765, unchecked). It is in `research/leads.json` as lead 3857 (`candidates.json` here), **not in the
catalogue and not promotable yet**: the row has no `vetting` block.

**What is established (images seen, readings are one reader's, self-checked):**
- The sign lines are the same stretches in both copies (alignment P < 0.0001 on three row pairs; two weaker pairs about 0.5).
- de Sacy 1810 says the Paris work has one alphabet the author uses "very often" to write the names of fumigation substances and that
  its values can be found by comparing passages. Not yet tied to any sign run.
- Paris p. 66 is a table of about twelve named scripts ("then the qalam of ..."); p. 69 labels one *qalam al-Qibt ala abjad* with small
  letters above some signs.
- The angel-name circle (Paris f70, Gotha 34v) has the 3 x 3 magic square (*buduh*) in letters on its first line (two glyphs uncertain).

**What was tried and failed:** digit-per-letter abjad, positional numbers and additive abjad sums on the Gotha rows; a letter reading with
Hammer 1806's "Coptic pen" key (the 9-family would be about 11 percent of letters, not 37; stroke groups and plain Arabic letters are
outside it); the ruled sign boxes as number squares; the names' abjad values against the marks between them on the circle; the
ingredient-name crib (no sign run sits next to a legible ingredient word). **No sign line has been read. No key.**

**Open, in order of value:** (1) an Arabic reader for the grey labels and the sentence that introduces the signs on Gotha 36r;
(2) a clean pairing of the Paris view-70 glosses (needs a better image than the 1500-px service gives); (3) Qalamos, the Gotha catalogue
notes, Tomokiyo, Lasry and El Daly (UCL thesis, Negri 2025) before any promotion; (4) Arabe 2765, A 2095, A 2507.

**Files here:** `candidates.json` (the lead), `A1299_*` (transcriptions, counts, tests, alignments, other session), `paris2764_p66_transcription.md`,
`images/` (working crops; BnF and Gotha images, credit them, not for the site as they stand). **Not committed:** `images/` and the
downloaded OCR texts (`pertsch_vol.txt`, `b30096017.txt`, `dieorientalisch00pertgoog.txt`, working copies from archive.org;
the last two are other volumes of Pertsch's catalogue, not the Arabic ones, and gave no hits for the cipher terms). Everything else
in this folder is committed.

**Source.** Wilhelm Pertsch, *Die arabischen Handschriften der Herzoglichen Bibliothek zu Gotha* (= *Die orientalischen
Handschriften* III, Bd. 1-5, Vienna 1878-1892; Bd. 4 on archive.org `diearabischenha00pertgoog`, all five in full view on
HathiTrust, Harvard copies `hvd.32044048108781` / `…109029` / `…011749223` / `…011891546` / `…048109037`).
Numbers below are Pertsch's running numbers (today Forschungsbibliothek Gotha, Ms. orient. A + number).

**Route.** Halle's repository (opendata.uni-halle.de, 454 MB PDF per volume) and HathiTrust's page search both fail from
curl (Anubis proof-of-work; 429 on bursts). In Chrome both open. HathiTrust in-volume search returns JSON:
`/cgi/pt/search?q1=<term>&id=<volume id>&format=json` from a `babel.hathitrust.org` page (same-origin), one request per
3 s; bursts of about 20 give 429. Terms run: Geheimschrift(en), Geheimalphabet, Zauberalphabet, Zauberschrift, Chiffre,
Geheimsprache, Zahlenschrift, Räthselschrift, Chiffern on Bd. 1-5. Not run (429): Zahlenschrift, Räthselschrift on Bd. 5.
(The Gotha viewer was reached later the same day: see "Gotha viewer reached" below.)

**Follow-ups, 12-13 Dec 2026 (minimumnz with OpenAI Codex GPT-6; one-reader proposals, not checked by an Arabic reader).** Eighteen notes below compare Paris and Gotha rows, extend the sign concordance (342 signs, 12 views) and propose readings of some Arabic prose and sign runs; none gives a key or a plaintext for a sign line, and "No sign line has been read" above still holds. The Gotha images (dhb.thulb.uni-jena.de) refuse scripts: save them from a browser; the Paris images come by curl from openapi.bnf.fr.

## Follow-ups (12-13 Dec 2026, minimumnz)

> [Liquid storax on Paris view 50](storax.md) · Comparing two repeated signs with the gloss and ordinary Arabic on view 96.

> [Sandarac gloss on Paris view 50](sandarac.md) · Eight Arabic letters compared with view 62 and a plain occurrence on view 96.

> [The missing middle row on Paris view 76](middle.md) · A likely line break and a revised count of the looped stems in D.

> [The triangle before the third writing](triangle.md) · Completing Paris E and comparing the short row below with Gotha 106v.

> [The Raven Well and seven measures of dinars](raven_well.md) · Two separate entries and another copy of the last three panels on Paris view 63.

> [The fifth sherd panel](fifth.md) · One crowded Gotha line corresponds to two Paris rows.

> [Paris view 71 and two Gotha lists](seeds.md) · Eggshell, two possible spices and a second candidate for the seeds on view 67.

> [Gotha 34v gives a plain Arabic parallel for 32 Paris signs](gotha_list.md) · The two middle ingredients exchange places.

> [Two incomplete phrases on views 67 and 69](kernels.md) · A possible tree name and tests of two hook shapes.

> [Combined table for 342 signs on twelve views](concordance.md) · Revised readings on views 69 and 72, including sandarac at E4.

> [A five-sign word and a partial reading](nushadir.md) · Paris views 47 and 73, with a check on the nun and qaf ambiguity.

> [Labdanum beside the storax group](ladan.md) · Two more bands on Paris view 24 and checks on views 46, 62 and 72.

> [A proposed reading of the last four signs in the bird list](raven.md) · Paris view 46, with a counterexample on view 67.

> [Water, wealth and the six sherd panels](water.md) · Gotha 106r–v and 117r–v compared with Paris views 76 and 63.

> [Plain Arabic parallels for two proposed qafs](witnesses.md) · Views 12 and 95, and two gaps revisited on view 67.

> [Cross-checks on views 22, 33 and 44](parallels.md) · Repeated words across line breaks and two unresolved letter distinctions.

> [Further Paris comparisons](resins.md) · A glossed list of birds, two parallel incense lists and five proposed occurrences of blue bdellium.

> [Paris incense passages, views 67 and 69](incense.md). A tentative reading of the repeated frankincense group with a local sign comparison.

> [Follow-up on the Arabic at 36r and 106r–v and the third writing in Paris](sherds.md). The original readings below are preserved for comparison.

## Hits (Geheimschrift in the entry text)

| Pertsch no. | What the entry says | Lead value |
|---|---|---|
| 26, fol. 225 | "Alphabet zu einer Geheimschrift" (Bd. 1) | alphabet given: a key, check for ciphertext |
| 888 fol. 1a, 889 (Bd. 2, Mystik) | "eine Bemerkung in Geheimschrift" on fol. 1a (Sufi work) | short note, unread |
| Bd. 2 magic fragment (17 ff.) | letters, numbers, figures for magic and talismans; "auch eine Geheimschrift" on the last (formerly first) leaf | number not captured; look up |
| Bd. 3, "Notiz in Geheimschrift" on the last page | Naskhi copy of 1119 by a Christian; Fol. 2a seal | number not captured |
| 2095 (arab. 70; Stz. Kah. 1287) | fol. 1 and 2a: lines in a script that looks like inverted Latin capitals | short, odd; look up |
| Bd. 4/5 zoology MS | many words in a Geheimschrift, signs glossed in letters above or in margin (Pertsch: no difficulty); a different one from the Göttingen MS. Wüstenfeld, *Gött. Nachrichten* 15 (12 Nov 1879) | read in 1879, low value |
| Aelianus MS (Bd. 5 note) | words in Geheimschrift, treated by Wüstenfeld 1879 | read in 1879, low value |

## Pertsch's own index (Bd. 5): "Alphabete, geheime und fingierte"

**26 fol. 225. 63,1. 1261,9. 1273. 1281. 1283. 1299. 1303. 1373 (two tree alphabets). 1728. 1941. 2010. 2507. 2758. V, 31
(tree alphabet).** Under Magie: 1261, 1273, 1303 (magic "mit Hülfe verschiedener Alphabete"), talismans 776, 1141,
1262,6, 1273. 1303 is the strongest lead: a magic text built on several alphabets.

## Entry-level read (second pass, Pertsch text via HathiTrust search)

Most index numbers are **bare alphabets, not ciphertext**:
- **1373**: 2 leaves, four imaginary alphabets, two of them "tree alphabets" (Plato, Dioscorides). **2758**: a piece of a
  tree alphabet on the last page. Both are alphabets only.
- **Bd. 2, 1261 section** ("Geheime Wissenschaften"): a table giving the Arabic alphabet with equivalents in Himyaritic,
  Greek, Persian, Syriac, Hebrew, Latin, Coptic, Berber, Spanish, Indian and Chinese script (1261, 9); a fragment giving each
  letter in Arabic, "Syriac" and an invented alphabet; the last quires of a work on mantic games including invented
  alphabets. Reference tables again.
- **26 fol. 225, 888 fol. 1a, 2095 fol. 1-2a**: an alphabet, and two short notes. The 2095 note is a few lines.

**One entry carries running text:** an anonymous book on the hidden treasures of Egypt and the magic means of raising
them, where "not seldom, passages are written in secret alphabets" (also in Paris no. 816, Pertsch cites de Sacy on
Abd al-Latif pp. 290-291). The Bd. 2 snippet has no number: it sits in the magic section, probably among 1261-1303, not
established. This is the one lead to chase first: it needs its Gotha number, a look at the leaves, and a check of
whether its alphabets have a key (Ibn Wahshiyya-type, or glossed).

Pertsch cites Wüstenfeld's 1879 *Gött. Nachrichten* article and Burton (DMG Jahresbericht 1879, p. 164 no. 227) on tree
alphabets: prior art to read before any lead is made.

## Tree alphabets: the three sources (30 Nov, later)

- **Burton 1879**, "The Ogham-Runes and El-Mushajjar" (Trans. Roy. Soc. Lit. 12; PDF at arild-hauge.com/PDF/burton-1882-ogham-runes.pdf):
  pp. 26-27 draw six tree-alphabet varieties. No. I is Ibn Wahshiyya's, with the letter and number values under each sign
  (a 1 ... gh 100), Nos. II-III variants, Nos. IV-V copied at Hums (V for Pehlevi), No. VI from a Turkish translation of
  1805. Burton p. 28-29 gives Ibn Wahshiyya's text for No. 1 (Dioscorides, "El-Mushajjar") and No. 2 (Plato). A key is
  therefore published: a tree-alphabet text is a monoalphabetic substitution with known values.
- **Hammer 1806** (Ibn Wahshiyya, *Ancient alphabets*; archive.org `bub_gb_MKvYqEEboTYC`): the English half only lists the
  alphabets (sect. XVI Dioscorides "commonly called the Tree alphabet", orig. p. 38; XXIV Plato, orig. p. 46). The drawn
  plates are in the Arabic original: PDF p. 126 (orig. p. 38, leaf-shaped letters) and PDF p. 134 (orig. p. 46).
  Plates for all the other alphabets run PDF pp. 124-141 and on.
- **Gotha A 1373 / A 2758**: not on DDB (searched by shelfmark and by title words). The Gotha viewer was not reached.
  Pertsch says the leaves differ from Hammer's pp. 46 and 38.

Images are in `images/` (git-ignored, not for the site; credits would be needed).

## Gotha viewer reached (30 Nov, after the user cleared the proof-of-work in Chrome)

Route: `dhb.thulb.uni-jena.de` (Digitale Historische Bibliothek Erfurt/Gotha, project "Orientalia digital"). The
proof-of-work page (`rep-pow-challenge`) solves in the browser but stalled at "Continue"; the user clicked through; the
cookie then holds for the session. The site's `/find` URL is 403: use the project's "Show Images" listing
(`/servlets/solr/dhb?fq=projects.root:(...)`, `&start=N`, 10 per page, 589 hits, 565 distinct Ms. orient. A numbers, A 8
to A 2884; **not** only the first 500). Item pages are `/receive/ufb_cbu_NNNNNNNN`; images are
`/rsc/viewer/<derivate>/Ms-orient-A-0NNNN_NNN.tif` (IIIF viewer; wait about 8 s for tiles). Metadata also on Qalamos
(`qalamos.net`: connection error in Chrome, not a bot check).

**Online from the shortlist:** A 26 (`ufb_cbu_00005264`), A 1299 (`…00005027`), A 2095, A 2507 (`…00007851`),
A 2758 (`…00007466`, derivate `ufb_derivate_00006831`, 253 images). **Not online:** 63, 888, 889, 1261, 1273, 1281, 1283,
1303, 1373, 1728, 1941, 2009, 2010. So the four-alphabet leaves of 1373 and the multi-alphabet magic text 1303 have no
images; the treasure book is online only if its number is one of the five above (not established).

**A 2758, fol. 120v (image 244): seen.** The last page carries 18 tree-alphabet signs (branch with 1-5 side strokes) in
four rows, two lines of Arabic at the top, two lines of Arabic letters at the foot and a Bibliotheca Ducalis Gothana
stamp. Not yet compared sign by sign with Burton Nos. I-VI or Hammer p. 38/46: the signs look like Burton's. 120r is
ordinary Arabic text. Image: `images/gotha_A2758_fol120v_tree_alphabet.jpg` (screenshot, 32% zoom).

## The treasure book is Gotha Ms. orient. A 1299 (30 Nov, later)

Pertsch Bd. 2, pp. 476-477 (HathiTrust seq 489-490): no. **1299** (arab. 306; Stz. Kah. 92), *Ghayat al-maʾrab li-kull
raghib wa-talib yahtawi ʿala baʿd al-khabaya wa-ʾl-matalib*: "ein anonymes Buch über die in Ägypten verborgenen Schätze,
mit Angabe der Zaubermittel um dieselben zu heben. Nicht selten sind Stellen mit geheimen Alphabeten geschrieben";
141 leaves, Nastaʿliq, 15 lines, defective at the end; a prefixed leaf with Seetzen's number and a postfixed leaf of
magic notes. Also in Paris no. 816 (de Sacy, Abd al-Latif, pp. 290-291). The Gotha record title matches exactly. 297
images, IIIF manifest `…/api/iiif/presentation/v2/ufb_derivate_00004297/manifest`, Public Domain Mark. Image n =
canvas n of the manifest; folio 1r = image 7; page images: `<service>/full/!1100,1500/0/default.jpg`. Pertsch
gives no folio numbers for the alphabets.

Contact sheets of all 297 images (small IIIF thumbnails built in the page, screenshotted): running signs on at least
these pages, all inside the Arabic prose, with red headings:

| fol. | image | what |
|---|---|---|
| 36v | 78 | five lines of signs above Arabic under a red heading (*sifat masaq qubur al-alf*) |
| 102r | 209 | three lines of a second sign script, running into an Arabic line |
| 106v | 218 | several sign systems at the top; red heading "kitaba thalitha" (third writing) |

Other pages marked for a look, not opened: 34v (img 74, diagram), 106r (img 217), 111r/v (img 227-228, triangle diagram),
117r/v (img 239-240, tables), and marginal notes on 110r, 114v, 115r. The first 24 folios are two-column text/lists.
Images: `images/gotha_A1299_fol36v_img078.jpg`, `…fol102r_img209.jpg`, `…fol106v_img218.jpg`. Not yet done: reading the
signs (key unknown; compare Ibn Wahshiyya's alphabets in Hammer pp. 124-141 of the PDF), prior art on A 1299
(Qalamos is unreachable; DECODE and the literature not searched), a lead record.

Still unseen: A 26 fol. 225 (alphabet), A 2095 fol. 1-2a, A 2507; A 1373 and A 1303 are not online.

## Online shortlist checked (30 Nov, evening)

- **A 26, fol. 225r** (viewer image 453; Pertsch's "225a"): a cipher alphabet in three rows plus a tail, each sign with its
  Arabic letter written under it. Not a tree alphabet: geometric and cursive signs. The page's Arabic is a story of Solomon.
  Foliation: viewer has 481 pages, image = 2 x fol. + 4 for a recto (the item page lists only 349 links; ignore that).
- **A 1299 is the treasure book** (Pertsch Bd. 2 p. 476, "arab. 306; Stz. Kah. 92"; title *Ġāyat al-maʾrab li-kull rāġib
  wa-ṭālib yaḥtawī ʿalā baʿḍ al-ḫabāyā wa-ʾl-maṭālib*; 141 leaves, Nastaʿliq, 15 lines; 297 images, derivate
  `ufb_derivate_00004297`). Neighbour A 1300 (arab. 932; Stz. Kah. 1030) is a second treasure-and-gold-tincture text, not
  online. Contact sheets of all 297 images (tile servlet `/servlets/MCRTileServlet/<derivate>/<file>/0/0/0.jpg`, built in a
  canvas in the page): sign blocks or tables on images **74, 78, 218, 228, 239, 240**; marginal notes on 249, 252, 271-272,
  284-288 (the appended pages Pertsch calls magical).
- **A 1299 fol. 117r (image 239): seen.** Three red-ruled boxes of signs, 3 rows each, with numerals (1, 9, 11, 19) among them;
  the Arabic around it says what was written on the slabs (*šuqaf*) and repeats "on three slabs, in the Sahih". These are
  inscriptions copied for treasure-finders in an unidentified script: running signs, not a bare alphabet. Not yet looked
  at: images 240, 218, 228, 74, 78. A 2095 and A 2507 not yet opened.

## A 1299 signs against Hammer's plates (30 Nov, visual comparison only)

Hammer PDF pp. 124-177 are one-sign-per-letter alphabets (28-29 signs in rows, Arabic letter value under each sign:
tree alphabets, planets, zodiac, kings, Hermes); pp. 178-224 are pictographic sign lists for words, not letters. Nothing
was transcribed or measured; this is a look at crops (`images/crop_*_signs.png`) against contact sheets of the plates.

- **No match found.** None of the three A 1299 passages is laid out like a Hammer alphabet, and no sign set was
  recognised as one of his.
- **The A 1299 passages differ in kind.** 36v, 102r and the underlined top rows of 106v mix recognisable Arabic letter
  shapes (ʿayn, mim, qaf, fa, sin) with digit-like marks and tally strokes (|, ||, 9, 4, 7, 1) and a few geometric
  signs; clear Arabic words stand inside the sign lines (36v: سلوم كلوم; 102r: من ذلك; 106v: عفرط). That looks like
  disguised letters or a numeral notation, not a one-sign-per-letter substitution. The rows below the red heading on 106v
  ("third writing") look more like Hammer-style linear signs, but this is an impression.
- The scribe names the writings in sequence (106v: "then the third writing"), so the first and second writings should be
  earlier in the work: find them before transcribing.

Unresolved: no sign inventory, no frequency count, no key. Next real step is transcription of the sign lines on 36v,
102r and 106v into a token file (`python docs/_check_profile.py --measure` for lengths), then a count.

## The numbered writings (30 Nov, after the comparison)

Fol. 106r (image 217) explains what the sign rows are. The prose (read only in part, my Arabic reading is rough: a
treasure site with a cave or opening, ending "write these names on the two lips (*al-shafatayn*) ... and this is its
writing on the two lips"; the rest not read) leads to three underlined rows, then a red line *al-shafa al-thaniya kitabatuha kadha tara*
("the second lip, its writing as you see"). So: **106r rows = the first lip's inscription; the underlined rows at the
top of 106v = the second lip's; the red "kitaba thalitha" then introduces a third writing in pictographic signs.**
(The scribe's order, as read from two images: not yet checked against the Arabic of the full passage.) 36v and 102r are
other inscriptions in other treasure descriptions.

The stroke rows are not an alphabet of invented shapes. At 1500 px they are made of Eastern-Arabic-looking digit
glyphs (3, 4, 7, 9 shapes), tally-stroke runs of 1-5, a handful of Arabic letters (ʿayn, ṭa, shin, ha, lam, mim) and a
ϕ-like sign. That points to a numeral or abjad-number notation with some letters left plain. This is an observation,
not a decoding: no key, no counts.

First draft transcription of 106r: `A1299_106r_rows_draft.txt` (row 2 and 3 medium confidence, row 1 low). 106v rows:
`A1299_106v_rows_draft.txt` (4 rows; row 3 and 4 good, rows 1-2 medium; one reading each, not verified). 36v, 102r and
the pictographic third writing are not transcribed. A reliable transcription needs a second reading.

**Second reading (30 Nov): `A1299_rows_v2.txt` supersedes both drafts for 106r r1-r3 and 106v r1-r2.** One convention
(printed order, left to right); the first 106r drafts had rows 2-3 in reading order by mistake. Re-read cleanly: 106r r1,
106v r1 (12 glyph signs: 9 x6, 2 x2, ṭāʾ, 4, V), 106v r2 medium. **Finished the same day: every sign line (106r r1-r3,
106v r1-r4) has now been read twice; 106v r3 agreed exactly.** Still one reader, so self-checked, not independently
verified. Row 4 of 106v reads `|| ʿayn fa ra ṭa 9 V, thumma, kitabat al-thalitha`; the letter group is not a word I
can identify. The letter chain at the left of 106r r3 is read as shapes only.

**Counts (30 Nov): `A1299_tokens_v2.txt` (tokens), `A1299_counts_v2.txt` (results, script output).** Seven lines, 73
glyph tokens (21 distinct), 87 tally strokes in 35 merged blocks. The 9-shape is 27 of 73 glyph tokens (37%); next are
4 and V (6 each), ṭāʾ and 3 (5 each). Glyph-stream index of coincidence 0.156, against 0.048 for 21 equally likely
symbols and about 0.066 for English letters. Stroke blocks are mostly 1-4 long (11, 11, 6, 4) with one of 5, 7 and 8.
A stroke block follows a 9 most often (11 of 35), and 9 also follows a block most often (8). What this does and does
not show: it is not the profile of one-symbol-per-letter substitution on running text (that would sit near 0.06-0.08),
so the 9 and the strokes carry a different job (numeral, filler or separator); it cannot say which. N is small, the
classes (9 vs hooked 4 vs 6 vs ṭāʾ) are my hand classes from one reader, and the stroke blocks depend on how runs were
read. No key, no hypothesis tested.

**Abjad-numeral test (30 Nov): `abjad_test.py`, output `A1299_abjad_test_output.txt`.** Mapping guessed from shapes:
9=٩, V=٧, ^=٨, 4=٤, 3=٣, 2=٢, 6=٦, phi=٥, each tally stroke=١; letters and other signs are breaks. Result, no support:
(A) digit-per-letter fails: digit 1 (the strokes) is 63% of 138 digit tokens and 9 is 20%, against Arabic letter shares of
36% and 3% for alif and ṭāʾ among those nine letters; chi-square 186 on 8 df (critical 15.5). (B) positional numbers
cannot work: no 0 digit exists, so no run can be 10, 20 ... 100 ... (C) additive run sums, one grouping rule (a run =
every digit between two breaks): 19 runs, 9 sums are abjad values, shuffle null mean 7.7 (sd 1.4), P = 0.29; all 8 sums
above 10 miss (16, 21, 24, 37, 49, 51, 52, 97). Limits: the mapping and the grouping rule are mine; runs came out up to 33
digits long, which is not a plausible unit; another mapping (a stroke as a separator, not ١) or grouping (a glyph plus
the strokes after it as one number) was not tried. This test rules out the three readings above, not every numeral idea.

What the 106v draft shows: glyph set {9-shape, 3, 2, 7/V, 4, S-shape, triangle-bar, cross, loop-tail}, tally strokes
and plain Arabic letters (ʿayn, fa, ra, ta, shin, ha, sin). The same glyphs recur on 106r (9, 3, V, ta, shin, ha), so
it is one notation across the two lips. Row 3 (13 glyphs, 5 strokes) is the only line short enough to count so far.

## A 1299 sign pages (30 Nov, continued)

- **fol. 117v (image 240): seen.** Three more ruled blocks labelled "the first / the second / the third" (al-ula, al-thaniya,
  al-thalitha), same sign set as 117r (angular letters, upright strokes, a 9-like and an 11-like sign), then a red heading
  and an Arabic instruction on finding a treasure (gold, silver, jewels) at a named place.
- **fol. 106v (image 218): seen.** Four ruled lines of dense stroke-and-numeral signs, a red line ending "the third
  writing" (tamm kitabat al-thalitha, as read from the screenshot, not checked at full size), then two lines of a
  second, pictographic style (crosses, boxes, hooks), an Arabic sentence, a third pictographic line, and a last stroke
  line. At least two sign systems on one page; running text of 8-9 lines. Arabic below: a treasure in "the great house"
  with seven rooms and three doors, gold, jewels.
- **Not yet looked at:** images 228, 74, 78 (sign blocks on the contact sheet), and A 2095, A 2507.
- **Not done:** transcription, sign inventory, comparison with Burton's six tree alphabets, A 26 fol. 225r, and the
  alphabets in Hammer; none of them look like Burton's tree alphabets. Counting how many pages carry such text (seen so
  far: 106v, 117r, 117v; 74, 78, 228 are flagged on the contact sheet but unchecked) would need a pass at full size.

## A 1299: the pass (30 Nov, late)

**Sign pages found (viewer image = fol. recto 2n+4 pattern not assumed; labels read from the viewer):**
34v (img 74): a magic circle with the angel names (Israfil, Mikail, Jibril, Azrail), the Shahada, two lines of signs inside it;
36v (img 78): five lines of signs, red heading read as *sifat masaq qubur al-alf* (not checked at full size);
106v (img 218): about 9 lines in at least two styles, red "the third writing" line; 111v (img 228): a triangle with four
rows of signs, last row Arabic digits and *fa-kana*; 117r (img 239) and 117v (img 240): ruled boxes labelled the first,
second, third. Each is followed or preceded by an Arabic instruction to find a treasure at a named place. Screening was
of all 297 images at thumbnail size only: **inline short sign runs inside text pages could be missed**; the six pages
above are the ones where signs make blocks.

**First reading at 152% on fol. 36v** (screenshot sent to the user, not transcribed): the "signs" look like a mix of
Arabic letter forms (mim, ayn, ta, kaf, sad), Arabic-Indic digits, and groups of tally strokes (1 to 5 upright strokes).
So this may be a letter-and-numeral or stroke-numeral notation, not an invented script. This is an impression from
one page and could be wrong; no sign inventory or transcription has been made.

**Prior art, searched 30 Nov (web only, not DECODE, not Gotha's own catalogue text):** only the DDB/Gotha record ("some
treasures and objects of desire", 141 leaves, DFG digitisation, record dated April 2025). No description of the signs
found. The genre is studied: Okasha El Daly (UCL thesis; *Egyptology: The Missing Millennium*, on treasure manuals and
Ibn Wahshiyya), Andrea Maria Negri 2025 (pseudo-Maqrizi treasure manual, Bodleian Huntington 532, images and writing
systems as treasure markers). Not read. Parallel in Paris: Pertsch cites BN no. 816 (de Sacy, Abd al-Latif pp. 290-291).
Tool note: the tile servlet `/servlets/MCRTileServlet/<derivate>/<file>/4/<x>/<y>.jpg` did not stitch into continuous
images in a canvas (tile geometry not worked out); use the viewer zoom button instead (+ twice = 152%, scroll with the
mouse wheel).

**Not done:** transcription; sign inventory; count of pages; reading of the Arabic around the signs (translate the
instructions); comparison with A 26 fol. 225r and with Hammer's plates; DECODE and Qalamos search; `candidates.json`.
A 2095 and A 2507 are still unopened.

## A 1299: notation test, first attempt (30 Nov, late; visual only)

**What was done:** the five sign lines of fol. 36v read at 86% (screenshot sent to the user), plus the bottom of fol. 36r
(img 77) at 45%. No transcription file was made: reading the glyphs off screenshots is not reliable enough to count
signs, and I did not want a counted table that is mostly my own misreadings.

**What can be said by eye:**
- The inventory is **small and mostly familiar**: Arabic letter forms (ayn, sad, mim, ta, qaf, kaf, ha), Arabic-Indic
  and Western-looking digits (1, 2, 4, 9, 8, 6), groups of upright strokes (1 to 5), and a long horizontal stroke
  with an underline. This is not the 30-plus distinct invented shapes of A 26 fol. 225r or the tree alphabets.
- **Long runs of the same letter**: seven ayn in a row on line 1 of 36v, a run of sad on the bottom of 36r, qaf-alef
  pairs on line 2. Runs of repeated high-value letters and stroke groups are what abjad or stroke numerals look like.
- Line 1 of 36v ends in real Arabic words ("salum kalum" as read, possibly names or magical words).
- The Arabic below gives distances and counts: three miles (amyal), a thousand graves, seven images. A numeric
  notation would fit; that is consistent with it, not a test of it.

**Hypotheses, not decided:** (A) the signs are numbers written in abjad letters, digits and stroke groups (distances,
counts, cubits); (B) an arbitrary cipher with letter-like shapes; (C) magic signs with no reading. The eye favours A
for 36v and 36r, not for 34v (circle) or 111v (triangle), which look more like talismans.

**What would settle it** (not done): transcribe two or three pages from full-resolution crops into a file with each
glyph class named; count types and tokens; test whether the letter runs sum to plausible numbers under abjad values
(ayn 70, sad 90, ta 9, mim 40, qaf 100, kaf 20, ha 8) and whether the digit-like signs are really digits or Maghribi
letter forms; compare with siyaq/Coptic-Arabic numerals and Ibn Wahshiyya's number signs. The Arabic instruction beside
each block should be read first: it may say what the block is (distances, a name, a spell). Image stitching from the
tile servlet is unreliable; the viewer zoom works.

## A 1299: the Arabic around the signs, fol. 36r-36v (30 Nov, late; a reading from screenshots, not checked)

Read at 65% (36r lower half) and 86% (36v). Nastaʿliq, not always legible; the glosses below are the sense, not a transcription.
- **36r, the entry leading into the signs:** after a corridor three cubits long, you descend into a hall like a house and
  see 75 chests full of money, a chest of rings, and above it a high niche holding a ruby tablet engraved with great
  names that protects the treasures of Egypt (against water, concealment, armies, vermin); there is a king asleep on his
  bed with a pearl net; take what you need and go back up; then a writing on a potsherd (*shuqfa*) on a Friday night with
  fumigation (hoopoe leg, hedgehog spine named among the materials). The last line before the first ruled sign line
  reads, as far as I can make out, "...the wall and sweep the hall, and this (some word I could not read) for every ...
  in it" (*wa-hadhihi ... li-kull ... fihi*).
- **36r, bottom:** one more line of signs, ending in a run of ṣād ("ص ص ص ص ص ص").
- **36v, after the five sign lines:** "that is done; take it from it and cross over, for it returns as it was, and it is a
  sound place; so seek it and do not be lazy, you will regret it" and the red heading *sifat masaq qubur al-alf*
  (description of the way of the thousand graves): from Ayn Shams toward the qibla three miles to black ...; leave it behind
  you and go east not far to a round stone; you see a thousand graves in rows, a hundred to a row, a crooked grave among
  them; seven images, who are the kings of the people.
- **What this does and does not say:** the signs are embedded in a treasure entry as something to be written or recited at the
  site (a potsherd writing, a "this is ..." introduction), then the text carries on as if they were a unit ("that is done").
  I could not read the word that introduces the signs, so the text does **not** state what they are (numbers, a spell,
  an inscription). Hypothesis A (numbers) is neither confirmed nor refuted. Distances in the text are written in words,
  not signs (three miles, a hundred graves), which is a small point against A for 36v.
- **Next, not done:** read the introducing word at full zoom on 36r (line above the first ruled line); look at the parallel
  copy Pertsch names (Paris, BN no. 816 in the old numbering) and Abd al-Latif / de Sacy; ask an Arabic palaeographer.

## Prior art on A 1299 (30 Nov): what was searched and found

- **Pertsch 1880** (Bd. 2, pp. 476-477, no. 1299): the secret alphabets are noted; no folios given; no reading.
- **Negri 2025**, "Haunting Images", *Eurasian Studies* 23, pp. 77-147 (cris.unibo.it, PDF read in full for these terms):
  lists Gotha Ms. orient. A. 1299 in its bibliography and uses it once, p. 55 note: "the other version of the poem
  attributed to al-Ḥākim is preserved in ... MS orient. A. 1299" (the qaṣīda Pertsch mentions). No sign or alphabet of
  A 1299 is discussed. The remark on p. 4 that a text "is occasionally encoded either using a secret alphabet or by
  detaching the letters of a word and inverting them" is about Oxford Huntington 532 (Pseudo-Maqrīzī, *Ḥall al-rumūz*,
  dated 1523), not about A 1299.
- **The same work in Paris:** Negri (p. 17) names *Kitāb ġāyat al-maʾrib fī ʾl-manāʾiḥ wa-ʾl-ḫabāyā wa-ʾl-maṭālib*,
  "preserved in MS Paris BnF Arabe 2764", with illustrations in the margins (figures from ff. 9r, 40v, 45r, 55v, 62r, 63r,
  86r in his notes). Same title family as A 1299. That this is Pertsch's "Paris Nr. 816" (an older numbering) is
  **probable, not checked**. A Thinker's Garden page also says the BnF holds an illustrated copy; no sign discussion found.
- **DECODE** (de-crypt.org API, all 10,500 list records read, summary fields only): no record with Arabic plaintext,
  none from Gotha or Erfurt. Twenty loose-word hits were Dutch and Turkey-legation records. Full record pages not read.
- **Not done:** Qalamos (unreachable), Gotha's own catalogue notes, Gallica BnF Arabe 2764 (the second copy: could
  show whether its marginal alphabets or sign lines match A 1299), Tomokiyo, Lasry, Gardiner (*JAIS* 12, forbidden
  knowledge) and the Yale/Echoes of Egypt notes on treasure manuals, any edition of the work.
- **Finding:** nothing located says anyone has read or published the sign lines of A 1299. That is a result of this search,
  not proof; the search was shallow outside Negri.

## A 1299: the Paris copy, and what de Sacy says its alphabet is for (30 Nov, late)

**Source:** Silvestre de Sacy, *Relation de l'Egypte par Abd-allatif* (Paris 1810), note 146 to the first book, pp. 290-291
(archive.org `bub_gb_tNivq4w3_EAC`, OCR line 21831 ff.; the OCR is rough, so the French below is a paraphrase). This is the passage
Pertsch cites for "Paris Nr. 816".
- de Sacy: several writers composed treatises on magical recipes for finding treasures (*matalib*, the Egyptian word for
  hidden treasure). One such work "in the manuscripts of the Imperial Library" lists in great detail all the places in
  Egypt that hold treasures and the procedures to seize them; its title is given as "a treatise containing everything one
  can need concerning the gifts (?), the hidden deposits and the treasures" (the same title as Gotha A 1299, *Ġayat al-maʾrab
  ... al-habaya wa-ʾl-matalib*).
- **"The only remarkable thing in this volume is several magical alphabets that the author says he collected from various
  books ... Among these alphabets there is one that he himself uses very often in the course of his work, instead of the
  Arabic alphabet, to write the names of the various vegetable, mineral or animal substances to be used in the
  fumigations he prescribes. By comparing several passages of the volume, one finds the value of all the characters of
  which this alphabet is composed."**

**What this changes for A 1299** (all of it inference, not yet tested on the Gotha pages):
1. The sign lines on 36r, 36v, 106v, 117r/v are probably **a substitution alphabet used to write the names of fumigation
   ingredients** (the Arabic on 36r speaks of a fumigation just before the first ruled sign line), not numbers. The numbers
   hypothesis (A) is now the weaker one; the fit with "letters, digits, strokes" may just mean the alphabet borrows shapes.
2. de Sacy says its values can be recovered by comparing passages. That is a crib route: the same ingredient names
   (hoopoe, hedgehog spine, sandarac and the like) should recur in the Arabic and in the signs on the same page or the
   next. This is a concrete way to test, and a ciphertext-only start is possible (one alphabet, repeated names).
3. de Sacy dismisses the work and the alphabets ("deserve little confidence") and published neither the signs nor the values.
   Nothing found yet shows that anyone has read the alphabet in print. **Not searched:** El Daly's thesis and book, Negri 2025,
   the Qalamos/Gotha descriptions.
4. The Paris copy: not located. "Nr. 816" is Pertsch's 1880 citation, probably an Ancien fonds number; web searches for
   BnF Arabe 816 returned nothing relevant. Next: de Slane's *Catalogue des manuscrits arabes* (1883-95; the work should be
   under magic or treasure-finding, "Sciences occultes"), Gallica, archivesetmanuscrits.bnf.fr from Chrome. If digitised, its
   signs and any glossed values are the comparison text.

## The Paris copy found: BnF Arabe 2764 = Gallica btv1b110024829 (30 Nov, late)

- **de Slane, *Catalogue des manuscrits arabes* (1883; archive.org `cataloguearabes00bibluoft`), section "Recherche des
  trésors", no. 2764 (Ancien fonds 816, so Pertsch's "Paris Nr. 816" and de Sacy's volume):** 100 leaves, 19 x 13 cm,
  21 lines a page, end missing; "Traité de la dernière nécessité, qui indique les avantages que l'on peut obtenir, les
  trésors cachés et les lieux où ces trésors se trouvent. L'auteur a tracé sur les marges de son ouvrage un grand nombre de
  caractères talismaniques et de figures d'hommes et d'animaux." Biblissima/BnF give the title as *Kitab Ghayat al-marab*,
  seal of Vansleb. **Same work and title as Gotha A 1299.**
- **Digitised:** 104 images (two-page spreads, black and white, 4896 x 4224), IIIF at
  `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f<N>/full/<size>/0/default.jpg` and manifest
  `https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/btv1b110024829/manifest.json`; both work with plain curl
  (gallica.bnf.fr itself would need Chrome). Thumbnails fetched at 0.4 s intervals for the contact sheets.
- **Sibling in de Slane:** no. 2765 (Ancien fonds 817): "Recueil d'indications", Egyptian treasure places and how to take
  them, 147 leaves, 15 lines a page, 17th c. Fifteen lines a page and the length match Gotha A 1299 (141 leaves, 15 lines)
  more closely than 2764 does: possibly the same text again. Not checked for digitisation or content. Other de Slane
  treasure items in the same section: 2763 (AF 1202; Ghazali-attributed invocations), 2766 (AF 1199), 2767.
- **First look (contact sheets of f13-f24 only):** dense text, marginal marks, boxed figures at f14 and f18. No sign
  lines are visible at that size; the alphabet de Sacy describes has not been located yet. Nothing here has been read.
- **Next:** go through the Paris pages at full size looking for (1) a table of the "magic alphabets" and (2) the one used
  for ingredient names; if the author glosses the values (de Sacy: they can be found by comparing passages), that is a key
  for the Gotha lines. Then the same for Arabe 2765.

## The Paris copy, BnF Arabe 2764, compared (30 Nov)

Source: Gallica ark `btv1b110024829` (found through the Biblissima record), 104 views, each a two-page opening; images by
curl from `openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b110024829/f<view>/...` (a size larger than the region's native
pixels gives "Bad Size param"; the manifest labels are all "NP"). Biblissima's catalogue title: كتاب غاية المأرب في المنايح
والخبايا والمطالب, subject treasure-seeking, seal of Vansleb. Contact sheets of all 104 views were looked at. Marginal
pictures (animals, idols, treasure marks) from about view 37; sign blocks on views 9, 54, 58, 63, 64, 69, 70, 74, 76.

**Result: the Paris copy carries the same sign notation and the same passage.**
- **View 76, right-hand page** is the parallel of A 1299 fols. 106r-106v. In order: prose about the cave and writing "on
  the two lips" (*fi al-shafatayn*), three sign rows, a grey label *al-thaniya* ("the second") beside the joined-letter
  chain (the word I could not read on 106r row 3), three more rows, a grey label *al-thalitha* ("the third"), a line
  ending `... ʿfrṭ 7 9`, then pictographic signs, with *thumma dhalika* ("then that") between groups. The sequence
  matches the order of what I transcribed from A 1299. (Corrected after the alignment below: the Paris page is a second
  witness for three of the five lines I compared, not for every line.)
- **View 76, row 6** contains a stretch `3 3 9 9 X 9` that matches A 1299 106v row 3 (checked by eye, not tokenised).
- **View 64, right page**: two ruled boxes of sign rows, with a pale line below the first box ending "fi al-shafatayn"
  ("on the two lips"): the same glyph family (9-shape, runs of three strokes, ٢, V, ϕ, T-bar shapes, plain ح ط ع).
- **View 69, left page**: a page of sign lines under a heading I read roughly as a chapter "containing several pens"
  (*aqlam*), each line introduced by "qalam ..." (my rough reading of the Arabic; not verified): a list of named scripts.
  It may be the alphabets the scribe means by "the first writing", "the second writing"; not read.
- **Not shown by the Paris copy**: any key. The Paris page gives the same lines with the same labels, no letter values.

**The lips test, on A 1299 only (`A1299_lips_similarity.txt`).** The Paris rows 1-3 and 4-6 looked like near-copies to
my eye. Measured on my A 1299 tokens, the first lip's rows are not more similar to the second lip's than shuffled
rows are: ratios 0.41, 0.33, 0.23 against null means 0.37, 0.26, 0.20 (P = 0.40, 0.25, 0.71). The only shared stretches
are `9 9 9 | 9` (row 1), `|| 9` and `4 ||` (row 2). So the "copy" impression is not confirmed. The Paris rows were not
tokenised, so this does not test the Paris page.

**Alignment of the two copies (30 Nov): `BnF2764_view76_tokens.txt`, `align_bnf_a1299.py`, output
`A1299_vs_BnF2764_alignment.txt`.** Paris lines A-E tokenised by me (right/left halves of a near-native crop, enlarged
2x); each paired by page position with an A 1299 row; difflib ratio against a null that shuffles the Paris tokens 5000x.
Not blind: I had read A 1299 first. Strict match / with the hooked 4 and the S sign counted as one glyph:

| A 1299 row | Paris line | ratio (strict / loose) | null | verdict |
|---|---|---|---|---|
| 106r r1 | A | 0.80 / 0.90 | 0.37 | agree (P < 0.0001) |
| 106r r3 | C | 0.80 / 0.80 | 0.42 | agree (P < 0.0001) |
| 106v r1 | D | 0.65 / 0.70 | 0.31 | agree (P < 0.0001), same tail `9 2 | 4 | V ||||||||` |
| 106r r2 | B | 0.50 / 0.50 | 0.32 | weak (P = 0.03); only `3 3 |` and `9 9 || V` shared |
| 106v r3 | E | 0.48 / 0.48 | 0.42 | not supported (P = 0.4); only `3 3 9 9 X 9` shared |

The pairing is specific: A 1299 106r r1 matches Paris A (0.80) much better than Paris D (0.40-0.49), and 106v r1 matches
Paris D (0.65) better than Paris A (0.46-0.51). So the two copies carry the same lines in the same order, and my readings
of three rows are reproduced by an independent scribe's copy. Differences seen: Paris A has `9 9 9 | 9` where A 1299 has
`9 9 9 | 9 9`; Paris C has an extra `Tri |` after the first 9 and `9 9` after `^`; Paris D has a longer left lead
(`|||| ha || 2 ||||`) and `4` where A 1299 has `2` before `9 2`. These are either scribal variants or one of my
misreads; the two cannot be told apart without a third reading. B and E are not confirmed: the Paris rows were read in
part (left overflow and wrap lines not matched), so the failure is as likely mine as the scribes'. The earlier note that
"Paris rows 1-3 and 4-6 look alike" is only partly right: Paris A and D share `S sh ta 9 9 | 9` (their openings), the
rest differs.

**Paris view 69, left page, read (30 Nov; crops `p69a`-`p69e`, near-native).** Page number 66 in the scribe's foliation.
Heading, my reading and moderately confident: *bab fihi ʿiddat aqlam wa-kalimatuha min kutub shatta waradat ʿalayya*
("a chapter with several scripts and their words, from various books that reached me"). Below it, about a dozen sample
lines, each a line of signs introduced by a grey label "(thumma) qalam ..." ("then the script ..."): the labels are in a
fainter ink than the signs, so possibly a later hand (not checked). Names I could read with doubt: *qalam ...* with
"Jabal Musa" (Mount Moses) near the bottom of the page and "qalam akhar" ("another script"); the others I could not read.
- **No letter values are given.** The lines are not laid out as alphabets (no letter under each sign). Plain Arabic
  words stand inside and after some lines, as in A 1299, and some lines are an unbroken run of Arabic letters.
- **The signs are mostly different from the A 1299 notation**: letter-like and pictographic shapes, Latin-looking
  H N V U shapes, a man figure, a bone shape.
- **Digit glyphs do occur here**: in the lines under the Jabal Musa label and the next "qalam akhar", a run reads like
  ٢ ٣ ٦ ٥ ٨ ٣ ٩ ٤ ٦ mixed with plain letters (ص ط ع و ه د م). Stroke runs (|||) do not occur in the lines I read. So the
  9 and stroke notation of the lips passage is not simply one of these named scripts, but the page shows digit-shaped
  glyphs used inside a "script".
- **Result for the key question: this page does not supply a key.** It shows that the work presents a catalogue of
  scripts, one of them tied to a place name (Jabal Musa), and that digit-shaped glyphs are part of the repertoire.
  What links the lips passage to any of these named scripts is not shown on this page. Names of the other scripts were
  not read; an Arabic reader should read the grey labels.

Images: `images/bnf_arabe2764_view76_spread.jpg`, `..._view76_rows1-6.jpg`, `..._view76_third_writing.jpg`,
`..._view64_spread.jpg`, `..._view69_spread.jpg` (BnF, via Gallica; credit needed if ever published).

## BnF Arabe 2764: the pass through all 104 spreads (30 Nov, late)

Screened on contact sheets (12 spreads each, 380 px) and then the key pages at the server's maximum (2448 x 2112 per
spread; the IIIF `max` is half the native size). Pages are numbered in the manuscript's own pencil pagination (p. 66 = f69).
- **Sign pages (f = Gallica image):** f69 (p. 66, left page: a table of scripts, see below), f64 (right page: ruled boxes of signs
  and numerals with Arabic beside them), f76 (right page: stroke-and-numeral lines, then pictographic lines), f63 and f74
  (sign blocks at the foot or top), f9 (a numeral grid in the margin). **Smaller marks:** f31, f42-f47, f54, f58, f87, f91,
  f94-95 (boxed marks at the foot or in the margins). **Margin drawings of animals, buildings, triangles, bars:** f37-f48, f75,
  f79-f80 (the figures de Slane mentions). f2 has a French note and seals. f1-f12 and f97-f104 are mostly text.
- **f69, p. 66 (left page): a table of scripts.** Heading, as far as I can read it: a chapter containing several *aqlam*
  (scripts, "pens"), each of which is used to write something. Then 13 or more lines of signs, each line introduced by
  "then the *qalam* of ..." (a name per script; the names read like Musa (Moses), a "hulwa"/"barada" word, and others I could not
  read). One line is hieroglyph-like (human figure, ankh-like). **This is de Sacy's "several magical alphabets collected from
  various books".** Whether each line is a full alphabet in abjad order (so that position gives the value) is a guess from the
  layout: about one alphabet's worth of signs per line, not counted, not checked. No Arabic letters are written under the signs
  on this page, so the values would come from order or from other passages.
- **f76, right page: the same material as Gotha A 1299.** Lines of strokes, a repeated 9-like sign and numeral shapes
  ("second", "third" written beside them, like Gotha's "third writing"), then pictographic lines (crosses, boxes, triangles),
  and below them the Arabic of the great house with seven *liwan*s (three right, three left, the seventh in the middle), the
  king asleep on his bed over gold: the scene read on Gotha 106v. The Paris and Gotha texts are the same recension of the
  same treasure entry, at least here.
- **f64, right page:** two ruled boxes of signs, seven and four rows, with the instructions beside them ("write it on a
  slab ...", incense): the same layout as Gotha 117r/117v.
- **What this settles:** the Gotha sign lines are not a one-off. They are a stable feature of the work, in the same layout
  in the Paris copy, which gives a second witness and a table of the alphabets (f69). **What it does not settle:** what the
  signs encode; the values are not written out in what I have looked at.
- **Not done:** transcription of f69 (count signs per line, check against 28/29 letters), the other 100 pages at full size,
  comparison of the f69 lines with Hammer's plates and with the signs on Gotha 36v/106v/117, Arabe 2765, and the Arabic
  of the headings. Images are in the scratchpad only (not committed; credit BnF/Gallica, Gotha).

## Paris p. 66 transcribed (structure only), 30 Nov

See [paris2764_p66_transcription.md](paris2764_p66_transcription.md): about twelve scripts separated by eleven inline Arabic
labels ("then the qalam of ...", one "of the book of Mount Moses", two "another"); script types run from angular and
Latin-capital-like to Arabic-letter-like, hieroglyph-like, and a digit-and-stroke type. **No sign counts and no values**:
automatic segmentation fused signs and labels, and counting by eye was not reliable.

## Following the table: Paris p. 67 and f70 (30 Nov, late)

- **p. 67 (f69, right page)** is Arabic text only, with **one sign line near the foot, right after the words *wa-bukhuruka*
  ("and your incense")**, and the sentence goes on after it. This is the placement de Sacy describes (the alphabet writes the
  fumigation substances). One instance, read from a 1.2x crop; not a count.
- **f70, right page, top: a heading in the lighter ink reading *qalam al-Qibt ʿala abjad* ("the Coptic pen, in abjad order")
  followed by three lines of signs, with small Arabic letters written above many of the signs.** Read right to left at 2.7x,
  the tiny letters on line 1 begin alif, ba, jim, dal ... and the last ones at the left end look like sin, ʿayn, fa; line 2
  shows sad and qaf. That is abjad order, so **this script is given with its values beside it** (the first key found).
  Caveats: my reading of the small letters is tentative (a few are unclear), the signs themselves (hooked cursive forms) are not
  yet paired one by one with their glosses, and it is not shown that the Gotha signs belong to this script. The Gotha sign lines
  (strokes, 9-like and 1-like shapes) look like another type on p. 66.
- **f70 right page also carries the circle with the angel names** (Israfil, Mikail, Jibril, Azrail), the Shahada and signs
  inside: **the same device as Gotha 34v**. In both copies it sits just before the sign lines of the treasure entries.
- **f70 left page:** Arabic text; a seal at the left margin.
- **Next:** pair signs with glosses for the *qalam al-Qibt* (transcribe the tiny letters, one per sign, at 3x or from a native-size
  view); look for the other scripts' glosses (f71 and later); compare the digit-and-stroke script of p. 66 line 14 with the
  Gotha 36v lines; read the heading of f71 onward.

## Pairing attempt on the Paris *qalam al-Qibt* and a printed key (30 Nov, late)

- **Paris f70 at native resolution:** the tiny letters above the signs are above only some of them; the signs are cursive clusters
  whose boundaries I could not fix; **no reliable sign-by-sign table was made.** The gloss letters I can read run in abjad
  order (alif, ba, jim, dal ... then kaf, lam, mim ... sin, ayn, fa at the left end of line 1). Native images are limited
  to about 1500 px per region by the server (the manifest says 4864 wide, the service gives half).
- **A clean key exists in print: Hammer 1806, Arabic text p. 41 (Ibn Wahshiyya, section XIX, "the pen of the Coptic sages")**
  (pdf p. 129; crop in `images/hammer1806_coptic_sages_alphabet_origp41.png`). The text says this pen is what most of the
  books of "burials, deposits (*matalib*), treasures and hidden things" and the noble crafts are written in, that
  Qiftarim son of Noah invented it, and that it is also used in calculation. **Same vocabulary as the Gotha title.** The page
  prints three rows of signs, each with its Arabic letter underneath, read right to left in abjad order:
  row 1: alif ba jim dal ha waw zay ha ta ya kaf lam (12); row 2: mim nun sin ayn fa sad qaf ra shin ta (10);
  row 3: tha kha dhal dad za ghayn (6). 28 letters, one sign each. The signs are digit-like: 9-shapes, 3-shapes, 8, 6, an X,
  bars with dots, Pi-shapes, a ta-like first sign; the dots look like they mark variants.
- **Working hypothesis (not tested):** the sign lines in Gotha A 1299 and Paris Arabe 2764 are this "Coptic/Qiftarim"
  alphabet or a close variant of it, so they can be read with Hammer's key. Reasons: the title vocabulary matches, the
  signs are digit-like in both (the Gotha 36v lines have 9, 3, 8, 6, X shapes and stroke groups), and Paris labels a script
  "qalam al-Qibt ala abjad". **Against or unknown:** the Paris signs on f70 look more cursive than Hammer's; the Gotha lines
  have repeated runs (seven ayn-like signs in a row) that a letter substitution could produce but I have not checked; no
  Gotha line has yet been decoded.
- **Test to run next:** transcribe one short Gotha line (36v line 5 or the sign line on Paris p. 67 after *wa-bukhuruka*),
  map each sign to the nearest Hammer sign, read the letters, and see whether the result is an Arabic word or a plausible
  fumigation ingredient (e.g. sandarac, myrrh, frankincense; the hoopoe and hedgehog items in the text are animal
  substances). If it yields words, that is a reading of an unread cipher; if it yields noise, the hypothesis fails.

## Lead record (30 Nov): `candidates.json`, merged as lead 3857

One row, Gotha Ms. orient. A 1299 with the Paris copy BnF Arabe 2764 (Ancien fonds 816) as its parallel witness, class C,
importance 3, solvability 3, difficulty 4, `seen: image`, `needs_archive_scan: no`. Merged by
`research/archive_sweep_2026-10/merge.py --write` after adding this folder to its sweep list; it went into
`research/leads.json`, not `catalogue.json`. The row carries **no `vetting` block**, so it cannot be promoted yet.

What the vetting bar still lacks (README Conventions): Tomokiyo, Lasry and the literature (El Daly, an edition of the work)
not searched; Qalamos and the Gotha catalogue notes not read; DECODE searched through the list API's summary fields only; the
prose around the sign lines read only roughly by me, never by an Arabic reader. Two statements in the row come from other
passes recorded in this README and I did not re-check them: de Sacy 1810 (the alphabet used to write fumigation names,
values findable by comparing passages) and de Slane 1883 (BnF 2764 = Ancien fonds 816); and the "Coptic pen in abjad order"
on Paris view 70 is tentative.

Not turned into leads, on purpose: Gotha A 2758 fol. 120v (a bare tree-alphabet sample, no running text), A 26 fol. 225
and A 2095 (alphabet and short notes, not looked at in full), and the other index numbers of Pertsch: bare alphabets are
excluded by the sweep brief and are noted here as key material.

Still open in this folder, in order of value: (1) an Arabic reader for the grey labels and the sentence that introduces the
signs on Gotha 36r; (2) pair the signs with the glosses on Paris view 70; (3) test de Sacy's crib (ingredient names) on the
Gotha lines; (4) A 2095, A 2507 and Arabe 2765 unopened.

## Hammer's Coptic key read exactly, and tested against the counts (30 Nov, night)

**The key, Hammer 1806 Arabic text p. 41 (pdf p. 129), rendered at 560 dpi.** Both printed rows read **right to left** (alif and mim
are the rightmost signs); each sign stands above its letter. Signs as drawn (my descriptions):
- row 1, alif to lam (12): alif = a ta-shaped sign; ba = 9 with one dot; jim = plain 9; dal = 9 with two dots; ha = Pi with one
  dot; waw = plain Pi; zay = Pi with two dots; het = U with a dot above and a bar; ta = plain U; ya = U with a bar and dots;
  kaf = an open n-like sign; lam = two small circles over a dot.
- row 2, mim to ta (10): mim = two small circles; nun = 6 with a dot; sin = a small 8; ayn = "<" with a ring; fa = "<" with a ring
  on top; sad = X; qaf = X with a dot; ra = Z-like; shin = a looped 2-like sign; ta = a 3 with a long tail.
- row 3, tha to ghayn (6): tha = 6; kha = an inverted V with loops; dhal = e9-like; dad = a hooked sign with a ring; za = N with a ring;
  ghayn = 8 with a ring. 12 + 10 + 6 = 28. Letters are printed; the sign descriptions are my reading of the print.

**What the existing counts say about reading A 1299 with it** (`A1299_counts_v2.txt`: 73 glyph tokens, 21 distinct, the
9-shape 37%, index of coincidence 0.156): in Hammer's key the 9-shape stands for **three letters of 28**, so one-sign-one-letter
text would show the 9 family at about 11% (ba, jim, dal), not 37%, and an index of coincidence near 0.06-0.08, not 0.156. The
tally strokes and plain Arabic letters in the Gotha lines are **outside** the 28. So **reading the Gotha lines as letters in
Hammer's Coptic alphabet is not supported**, consistent with the earlier visual comparison and the failed
(A)-(C) abjad-numeral tests above. I did not transcribe a Gotha line against the key (the transcriptions already in this folder are
better than anything I can make from screenshots).

**The crib test (30 Nov, night), what could and could not be run.**
- **Repetition across the two witnesses: already done by the other session and strong.** `A1299_vs_BnF2764_alignment.txt`:
  Gotha 106r r1 against Paris line A matches at 0.80 (loose 0.90), shuffled baseline 0.37-0.39, P < 0.0001; r3 against Paris C 0.80
  (P < 0.0001); 106v r1 against Paris D 0.65-0.70 (P < 0.0001); the weaker pairs (106r r2, 106v r3) are 0.48-0.50. **The sign lines
  are one transmitted text** (the same stretches, e.g. `sh ||| ta 9 9 9 | 9`, in both manuscripts), not independent scribbles,
  which is what a fixed inscription, a word list or a cipher text would be and what random decoration would not be.
- **The ingredient-name crib (de Sacy) could not be run.** For it I need a sign run that stands next to one named ingredient in the
  Arabic, in a sentence I can read. The sign rows in A 1299 and Paris follow sentences about slabs and lips (*shafatayn*), about writing
  names, and (Paris p. 67) after *wa-bukhuruka*, but none of them sits next to a legible ingredient word; I did not find a single
  place where one sign run can be tied to one Arabic word. A crib needs that anchor.
- **The angel-name circle (Paris f70, Gotha 34v) is a different thing.** Read at 1.2x: the circle holds the names Israfil, Mikail,
  Jibril and Azrail, "ma sha'a Allah Muhammad rasul Allah", and Qur'anic phrases ("... ʿala kulli shay' hafiz",
  "man fi l-samawat wa-man fi l-ard", probably Q 39:68, the blowing of the trumpet), with ruled lines of letters and numeral-like
  signs around and between the names (a line of ordinary letters above the names, strokes and digits between Israfil and Mikail).
  It is a talismanic text with sign lines **inside** a known Arabic text. Abjad values of the names (Israfil 382, Mikail 121 with
  ya for the hamza, Jibril 245, Azrail 328) are available to test, but the digit-like marks between the names are not read well
  enough yet to compare. Not tested.
- **Result: no crib found; the cipher-only evidence says the lines are a stable text. No reading.**

**Circle on Paris f70, read at 4x (30 Nov, night): line 1 is a magic square; the names line is not matched.**
- **Line 1 (top, read right to left):** nine glyphs, ب ط د | ز ه ج | و ا ح, i.e. the nine unit letters of the abjad, once each, in
  the values **2 9 4 | 7 5 3 | 6 1 8**. That is the 3 x 3 magic square (rows, columns and both diagonals sum to 15), the
  *wafq* known by the mnemonic *buduh* (ba, dal, waw, ha). Certainty: the set of nine letters is clear; my reading of two glyphs
  (jim against ha, the sixth and the ninth) is not, and I chose the reading that gives the square; with the other reading
  the letters are still the nine units but not a magic square. The Arabic beside the circle on Gotha 34v and Paris f70 (a word
  read as *b-d-w-h*, written "بدوح" in the Paris hand) matches that name. Gotha 34v line 1 looked the same at 33% (not rechecked).
- **Line 2:** *Israfil* (right end), then, as read: a ta, a run of strokes, an 8, more strokes, then *Mikail* (left end).
  Abjad values of the names: Israfil 382 (alif 1 sin 60 ra 200 alif 1 fa 80 ya 10 lam 30), Mikail 121 (mim 40 ya 10 kaf 20 alif 1
  ya 10 ya 10 lam 30; with hamza as ya), Jibril 245, Azrail 328. **The marks between Israfil and Mikail (ta = 9, about five
  strokes, 8) do not give 382, 121, 503 or any sum of the names' values under the readings I tried** (digits as units; strokes
  as units; digits and strokes added); I could not read the stroke counts more exactly than "about five". No match found.
- **What this does for A 1299:** the circle is a talisman built on the arithmetic of letters (a magic square, the four archangels,
  the Qur'anic text of the trumpet), so the numeral-like marks elsewhere in the treasure entries could be of the same family
  (squares, values of names), which would explain digits and strokes sitting beside Arabic words. This is a possibility, not a result.
  The ruled boxes of signs (Gotha 117r/117v, Paris f64) are the obvious thing to test as number squares: tested below.

**The ruled boxes tested as number squares (30 Nov, night): no.** Paris f64, right page, both boxes read at 2.2x from the 2448-px image.
- **Box 1: seven ruled rows; box 2: four.** Each row is **a free string of five to ten signs** (digits 9, 3, 7/V, 2, strokes in
  groups of 1-3, hooked and bar signs, a few Arabic letter shapes), with no cell divisions, rows of unequal length, and the text
  of the entry written beside and below (box 2: "... write it on a slab (*shuqfa*) ... restore it as it was"). Lines of
  inscription, as the Arabic says, not a grid.
- **Against a magic square on layout alone:** (1) no cells; (2) 7 and 4 rows are not 3 x 3, and box 1's row count does not match a
  planetary square's order either (the squares are 3, 4, 5, 6, 7, 8, 9 cells per side; a seven-row box would need seven cells per
  row, and the rows have 5-10 signs of unequal kinds); (3) the same digit repeats within and across rows (several 9s per box),
  while the *buduh* square on the circle uses each digit once.
- **One structural pattern worth keeping:** in box 1 most rows contain the same short group, a 9 with three strokes (`9 |||`),
  near the right-hand (starting) end of the row (about rows 1, 3, 4, 6 by eye; not counted). A repeated opening group would
  fit a list in which each line begins with the same word or formula, which matches the text ("the first / second / third"
  blocks on Gotha 117r/117v). Eye reading only.
- **Gotha 117r/117v:** same layout (three ruled blocks of three or four rows, signs in strings, "first/second/third" above them), judged
  from the screenshots already taken; no separate reading.
- **Result:** the boxes are not number squares. The circle's line 1 (*buduh*) is the only magic-square evidence so far, and it is a
  clean exception inside an Arabic talismanic text.

**What survives:** (1) the Paris label *qalam al-Qibt ala abjad* and Hammer's remark that the Coptic pen is used in calculation tie
the *treasure-book* vocabulary to a digit-like alphabet in the tradition, even though the sign sets differ in detail; (2) de Sacy's
crib route (ingredient names, values findable by comparing passages) is untouched; (3) a one-symbol-per-letter reading of
the *Paris* table (p. 66) is a separate question: it is a catalogue of scripts and each is probably an alphabet, but none has
been paired.
