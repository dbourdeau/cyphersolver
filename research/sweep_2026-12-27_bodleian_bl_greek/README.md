# Bodleian Library and British Library Greek manuscripts sweep (27 Dec 2026)

Notice #4424 (reserved for ajbeling until 26 Jan 2027). Run by AI agents (Claude Opus 5.5) for Andrew Beling, in five passes on 27 Dec 2026: catalogue text, the opening and closing leaves of digitised volumes, then leaves that the catalogues and the printed lists point to. A second agent copied every doubtful item blind. Method of `research/sweep_2026-12-25_bnf_greek/`.

## Result

No new cipher was read. Two rows go to `candidates.json`, both short and probably pen trials. Three bare alphabets go to `key_leads.json`. Two cryptograms that were read in print were checked on the images: both printed readings hold. Our working notes record that Ruelle (1913) does not give the Barocci 33 leaf (not re-checked); it is located here.

| Shelfmark | What | Result |
|---|---|---|
| MS. Barocci 115, f. 181v, last two lines | 23 + 23 signs under four named alphabets | Not read. Line 7 is at least partly a practice copy of the fourth alphabet. `candidates.json` |
| MS. Barocci 27, f. 3v, top margin | about 10 signs over a 15th-century table of contents | Not read. `candidates.json` |
| MS. Barocci 20, f. 155r | a numeral "doubling" cryptogram and an owner's name in the ΑΘΒΗ cipher | Read in print (N. Wilson). Both readings hold on the image |
| MS. Barocci 33, f. 418v | the scribe's name and family in a digit-and-dot cipher, 12 May 1595 | Read in print (C.-E. Ruelle, 1913). Holds, 17 of 17 signs. Leaf located here |
| MS. Barocci 118, f. 193r; Barocci 115, f. 181v; Barocci 50 (50.2), f. 321v | bare alphabets | `key_leads.json` |
| MS. Barocci 122, every leaf | a search for a sister note of `targets/barocci122` (f. 22v) | None: f. 22v is the only writing in turned letters in the volume |
| MS. Barocci 27, top margin of every page (ff. 1-335, recto and verso) | a search for a third copy of the 8-sign group of ff. 58r and 85r (lead already in `research/leads.json`) | None |

The maintainers' sweep `research/sweep_2026-12-27_bodleian_munich_greek/` ran on the same day and covers part of the same ground: Barocci 27 ff. 58r/85r, the Barocci 118 alphabet, Barocci 20 (named as read in the notice) and `targets/barocci233`. `research/sweep_2026-12-27_bl_catalogue/` has Egerton MS 2785 and Add MS 4951. Their candidate rows are not repeated here; `key_leads.json` keeps a Barocci 118 row, citing their sweep, because it carries our sign table. Every leaf opened is listed in `leaves_opened.tsv`: 128 rows (1,828 images) from the 27 Dec pass, plus 49 rows (100 reading/native images across 37 volumes, 44 blank-skipping probes, and 12 partial-digitisation manifest checks) from the 29 Dec closeout addendum below.

## Read in print, checked on the images

**Barocci 20, f. 155r** (Pseudo-Callisthenes, *Alexander Romance*, 14th c.; notes of the 15th c.). Read by Nigel Wilson in the Bodleian's description (c. 1970). Images: [red cryptogram](https://iiif.bodleian.ox.ac.uk/iiif/image/1123a261-c79b-415d-ab72-e369bb369f78/450,1950,3600,700/full/0/default.jpg), [black note](https://iiif.bodleian.ox.ac.uk/iiif/image/1123a261-c79b-415d-ab72-e369bb369f78/900,3400,3300,800/full/0/default.jpg).
- **Red, after a cross, in two lines.** Each letter is written as two numerals whose values add up to its value. Where the value can be halved, the half is written twice (τ = 150 + 150 = ρν ρν). Copy: ρν ρν | γβ | ιε ιε | λε λε | ρρ ‖ ρν ρν | λε λε | σσ ‖ Ἀ | ιε ιε | γβ | λλ | α | κε κε | ββ | νν | λε λε | σσ. This gives **τέλος τοῦ Ἀλεξάνδρου**, "end of the Alexander". All 18 letters are on the image. Doubtful shape: the second letter of the λε pairs is a ligature form (ε, α or υ); only ε gives the sum.
- **Black, another hand.** The ΑΘΒΗ exchange: units, tens and hundreds are each reversed, and ε, ν, φ are unchanged. Copy: ν ε ϟ ο λ ω | ϟ ε ϡ X [blot] ν [faint traces] λ ω | + λ π χ | κ ϡ ε σ ω. This gives **Νεῖλος ἱερομόναχος ὁ Κυπρέως**, "Neilos, hieromonk, the Cypriot". 21 of the 25 letters are visible. Not seen on the image: ο after ρ (Wilson prints a λ there), the ο after μ (under the blot), and α and χ after ν (only faint traces; Wilson's text, νεϛολω ϛεϡλξ.ν..λω.λπχκϡεϲω, has two dots there). The X must be ξ (= μ), as Wilson reads it. The koppa-shaped sign is printed ϛ by Wilson.
- Also on the leaf, in plain letters: ἡ βίβλος ὑπάρχει ἐτῶν ͵ϛϡλʹ (AD 1422, Wilson) and the signature Φιλόθεος ἱερομόναχος.

**Barocci 33, f. 418v** (dated 1595). The red subscription: διὰ χειρὸς ἐμοῦ [5· 1· 2· 7· 3· 1 7· 4··] ἱερέως [3·· 7· 4·· 3· 1 2· 1· 7· 4··] ἐν ἔτει ͵αφϙε μαΐου ιβ ([image](https://iiif.bodleian.ox.ac.uk/iiif/image/3930c06f-7eb9-4a33-8855-b73c978a220c/1337,3585,2978,456/full/0/default.jpg)). Ruelle (1913) printed the reading (as cited in our working notes; his page was not saved here and could not be re-checked, so the details of his attribution are not repeated). A digit d is the d-th numeral letter: with no dot a unit, with one dot a ten, with two dots a hundred. Our copy, made digit by digit before the rule was applied, gives **Νικολάου … τοῦ Λακίου**, so the whole line reads "by the hand of me, Nikolaos Lakios, priest, in the year 1595, 12 May". 17 of 17 signs agree. Only doubt: the dots over signs 6-7 of the second group (2· = κ, 1· = ι) sit between the two signs. Our notes record that Ruelle does not give the leaf (not re-checked); Coxe's description of Barocci 33 (cols. 51-2) was searched only for crypto-, arcan- and charact-. We paged ff. 414v-421v and found it on f. 418v. The date line may read ϙε· ἐν μη(νὶ) μαΐου ιβ (checker, low confidence).

`code/check_printed.py` applies the three rules to our copies and prints the readings.

## Barocci 115, f. 181v: four alphabets and two lines

Images: [the alphabets](https://iiif.bodleian.ox.ac.uk/iiif/image/69f17a8b-acc2-4ade-85b9-5207464da5cb/1000,4550,3900,1100/full/0/default.jpg), [line 7](https://iiif.bodleian.ox.ac.uk/iiif/image/69f17a8b-acc2-4ade-85b9-5207464da5cb/1000,5630,3900,260/full/0/default.jpg), [line 8](https://iiif.bodleian.ox.ac.uk/iiif/image/69f17a8b-acc2-4ade-85b9-5207464da5cb/1000,5880,3900,320/full/0/default.jpg).

- **The alphabets** (`data/barocci115_f181v_alphabets.tsv`, sign by sign). Gardthausen (1913) and Coxe (1853, col. 192) name them; the notes of `targets/barocci122` (NOTES.md) already looked at f. 181v, to compare its hand with the f. 22v note. Each red label stands after the colon that closes one alphabet and before the next. We therefore take each label to name the alphabet after it: the alphabet in Latin capitals follows "Ῥωμαϊκά".
  - A: no label; 24 signs. Many are letters turned round (L for γ, ⊥⊥ for π, ʌ for ν, ɔ for σ, ε mirrored), as in Barocci 118 and `targets/barocci122`.
  - B: the cursive label before it is unclear but fits Coxe's Ἑλληνικά; 23 signs, mostly ordinary Greek forms.
  - C: Ῥωμαϊκά, Latin capitals for the Greek order (A B . D E . H . I C L M N X O P R S T V F).
  - D: Ἱερογλυφικά, 24 invented and turned signs.
- **The two lines** are in the same ink. Each opens with a cross and closes with a colon. We copied them first and froze the copy before trying any key (`data/barocci115_f181v_lines.tsv`, with every shape the image allows). A second agent then copied the lines blind, from the crops alone. (The later independent check of this folder copied Barocci 33 blind; for Barocci 20 and Barocci 115 the checker had read this README first.) Its 57 items agree with ours on every shape, and the same divisions are doubtful in both copies (7.13, 7.29, 8.3-4, 8.19-20).
- **Keys tried** (`code/barocci115_keys.py`; output `data/barocci115_key_trials.txt`):
  - the four alphabets of the page;
  - Barocci 118, f. 193r (`data/barocci118_f193r_alphabet.tsv`);
  - the key of `targets/barocci122`;
  - the glossed alphabet of Barocci 50, f. 321v;
  - the key of `targets/grec1038`;
  - the ΑΘΒΗ exchange.

  The numeral-doubling rule cannot apply, because no numeral pairs occur. No key gives a Greek word in either line.
- **Line 7** is mostly in the signs of alphabet D. From its 16th sign to the end (sign 23; separators not counted; items 7.22-29 of the data file) it partly follows the last eight letters of D in order: R (ρ), a turned 6 (D's σ), ϐ against D's ϭ (τ), an unmatched ɔ, ¢ (φ), χ, ‡ (ψ), and ο + 8 against D's plain ω. Its signs 10-12 (items 7.16-18) are D's μ, ν, ξ (Ε ⋈ ɤ) with the first two exchanged. So line 7 is at least in part a writing exercise on alphabet D. Its first eight signs (π̇ λ· χ̄· δ χ· ε ρ ÷ σο ÷) are plain letters with dots and a bar, and give nothing under any key.
- **Line 8.** Most of its signs are in none of the alphabets: a circled ρ or φ (twice), an arch with an inner stroke, a 3 with a stroke, and a curled cross (twice).
- **Verdict:** not read; probably a pen trial. It is kept as a low row only so that nobody needs to copy it again.

## Barocci 27 (book c. 1310-25, Cyprus?)

- **ff. 58r and 85r**, the 8-sign group (upstream lead, `research/leads.json`; Wilson calls it "unintelligible cryptography"):
  - Every top margin of the volume was paged, recto and verso, ff. 1-335. The group occurs only on these two leaves.
  - The small word above it on f. 58r reads κόκκου. It is the owner's topic word for the mustard-seed chapter that begins on the same page (Maximus, *Capita theologica*), not a gloss on the group.
  - Two blind copies judge signs 2 and 4 to be one sign. That rules out the name Ἰγνατίου, which needs them to differ.
  - The barocci118, grec1038, barocci122 and ΑΘΒΗ keys and the four Barocci 115 alphabets give no word.
- **f. 3v**, a new line of about 10 signs in heavy black ink over the 15th-century table of contents. It is not in Wilson's description, Ruelle, Gardthausen or Coxe. The blind copier judged the pen and hand to differ from the 8-sign group. No key gives a word. `candidates.json`.

## Barocci 118, f. 193r and `targets/barocci122`

Coxe (col. 197) printed this alphabet and Wilson's description notes it. It is of the same family as the turned letters of `targets/barocci122` (Barocci 122, f. 22v, probably 1291), but it is not the same key. ε, θ, π, ρ, σ, τ and υ agree; η, κ and ω differ. The maintainers' sweep (`research/sweep_2026-12-27_bodleian_munich_greek/`) judges it differently by eye: ε θ π σ τ υ agree and η, ν, ω differ (we add ρ to the agreements and have κ where they have ν).

A blind check applied this alphabet alone to the uncertain places of f. 22v; the agent who made it had not seen the reading:
- It supports [υ] in τυγχάνουσα, the ligature τὸ, the raised τ in πέμπτῃ and the day numeral ιγʹ.
- It weakly supports [α] in ἑσπέρα.
- It does not support [ω] in χρόνων.

It does not change the barocci122 count. Every leaf of Barocci 122 was then paged (458 images), and the volume has no second note in turned letters.

## What was searched

1. **Bodleian catalogue text.** The TEI descriptions of `github.com/bodleian/medieval-mss`, 19 Greek and mixed collections, were cloned (Barocci, Laud Gr., Canon. Gr., Cromwell, Roe, Auct. D/E/F/T, Gr. bib./class./liturg./misc./th., Holkham Gr., Selden supra, E. D. Clarke, D'Orville, Savile). That gave 2,674 records; 2,146 have Greek text and 897 of these have a Digital Bodleian object (`code/tei_index.py`).
   - Terms, first pass: cryptogra, cipher, cypher, secret writing, κρυπτ, unintelligible, monocondyl, alphabet.
   - Terms, second pass (`code/tei_terms_r4.py`): cryptic, code, secret, upside down, reversed or inverted writing, mirror, numerals for letters, Geheimschrift, monokondyl, unread, undeciphered, illegible, scribble, probatio, pen trial, strange or magical signs, symbols, riddle. 148 records had hits, read by hand.
   - The Greek items read in the description or with a key only: Barocci 20 f. 155r, Holkham Gr. 14 f. 175v (χεὶρ Ἰγνατίου ἱερομονάχου; digitised only as one slide), Holkham Gr. 71 ff. 232v and 264v, Holkham Gr. 70 f. 117r and Holkham Gr. 9 (monokondyla, read), Barocci 126 f. 216v (θωμᾶς), Holkham Gr. 109 f. 156 (an alphabet; not digitised), Holkham Gr. 8 f. 77v (alphabet wheels, grammar), Holkham Gr. 20 f. 222v ("an illegible monokondylon"; not digitised).
2. **British Library catalogue** (searcharchives.bl.uk, interim catalogue):

   | Search | Hits |
   |---|---|
   | "cryptographic Greek" | 5 |
   | "cryptogram Greek" | 4 |
   | "cipher Greek" | 34 (all but one are 16th-18th c. diplomatic papers) |
   | "secret alphabet Greek" | 1 |
   | "cryptography Greek" | 0 |
   | "monocondylion" | 0 |

   The items found were Egerton MS 2785 f. 8r, Add MS 4951 f. 171r, Add MS 5468 f. 226v and Add MS 25881 f. 108v. They are in `research/sweep_2026-12-27_bl_catalogue/`. Harley MS 7514 f. 8r and Harley MS 7576 f. 31 are alphabets copied from print; Add MS 25881 ff. 64r-66r is read in the record.
3. **Printed lists**, read as full text on archive.org:
   - Ruelle, "La cryptographie grecque" (*Mélanges Picot* I, 1913): Oxford items Barocci 50 and Barocci 33 (read in a browser; no copy saved, and archive.org is now closed to our scripts, so not re-checked).
   - Gardthausen, *Griechische Palaeographie* II (1913), cryptography section: Barocci 115, Barocci 50, Barocci 197, Laud Gr. 29, Canon. Gr. 87, D'Orville X 1.3.13.
   - Coxe, *Catalogi codicum manuscriptorum Bibliothecae Bodleianae* I (1853), searched for crypto-, arcan-, charact-: it gave the Barocci 50 leaf (f. 321v), the Barocci 118 alphabet and the subscriptions listed below.
4. **Images** (Digital Bodleian IIIF, one request at a time, at least 5 s apart):
   - The opening and closing leaves of Barocci 1-88 (2 and 26 have no Digital Bodleian object), then the last text leaves inside the binder's blanks for 31 of them.
   - Barocci 122, every leaf.
   - Barocci 27, the top margin of every page.
   - The leaves named by the catalogues and lists: Barocci 20, 33, 50.2, 115, 131 and Auct. F. 1. 18.
   - Seen on contact sheets (`code/sheets.py`, `code/strips.py`) at 500-1000 px, with doubtful places enlarged to native size. Fetch scripts: `code/endleaves_get.py`, `code/tops_get.py`, `code/r4_pick.py`, `code/r4_ends.py`, `code/fetch.py`.

## Read in print, images not online (no rows)

- Laud Gr. 29, ff. 25v and 27v. Hierotheos's copy (1593) of Galaktion's ΑΘΒΗ cryptograms: βίβλος Μακάρδου, Γαλακτίωνος. Coxe prints them; Gardthausen links them to the scribe of Barocci 197 (`targets/barocci197`).
- Canon. Gr. 87: a subscription read by Gaisford (Gardthausen 1913; see also `research/sweep_2026-12-27_unread_in_print_2/`).
- Cromwell 22: the scribe Markos hieromonachos (Coxe).
- Auct. E. 1. 9: διὰ χειρὸς ἐμοῦ Γεωργίου …, 1543 (Coxe).
- Auct. D. 4. 1: two verses, μέλλοντι Χριστὲ ἀρχὴν θέσθαι τῇ δέλτῳ … (Coxe; the attribution to this shelfmark comes from the OCR of Coxe's heading).
- Coxe's Selden no. 49: a note of Alexios (III) Megas Komnenos, 1372, "charactere cryptographico fere scripta". The modern shelfmark was not found in the TEI.

## Looked at and left out

| Shelfmark | What it is |
|---|---|
| Barocci 30, f. ii r | a last line of 14 signs under pen trials, mostly Greek numeral letters: numbers or pen trial |
| Barocci 23, f. 59v; Barocci 44, f. 390v; Barocci 74, f. 225v | sums and accounts |
| Barocci 58, ff. 226rv; Barocci 63, ff. 1rv; Barocci 122, f. 100v | astronomical and calendar tables in Greek numerals |
| Barocci 6, f. 1v; Barocci 19, f. 1r; Barocci 117, ff. 193v-195v | grammar tables and trees |
| Barocci 131, ff. 475v-476v | magical gem legends in a lapidary (Ruelle nos. 30-31), inside the text |
| Barocci 122, ff. iii r, 19r, 156r, 223v | plain notes in ordinary letters |
| Barocci 10, f. 237r; Barocci 14, f. i r | notes written with the book upside down, not mirrored |
| Auct. F. 1. 18, p. 637 | Italian note "partly in cipher" (after 1527); p. 637 is not digitised (three slides of p. 636 seen) |

## Blocked

- **British Library images** are unavailable since the 2023 cyber-attack. The catalogue says "digital images currently unavailable", and `bl.digirati.io` answered 403 to one request; it was not tried again.
- **INTF NTVMR** lists 362 microfilm pages for GA 715 (Egerton 2785), each "Image Unavailable … restrict viewing for scholarly research", with access through expertaccess@uni-muenster.de. Not requested.
- Digital Bodleian rendered 1-6 images a minute at our pace. Barocci 50 and 80 appear in some lists only as a few slides, but Barocci 50 is fully digitised as Barocci 50.1 and 50.2.

## What is left

- The end leaves of Barocci 89-244. Barocci 88 was fetched but not seen.
- The end leaves of Laud Gr., Canon. Gr., Roe, Cromwell, Auct. T. and Holkham Gr. (only 10 of 116 Holkham volumes are digitised).
- The last text leaves of Barocci 52, 53, 54, 61, 62, 64, 67, 68, 70, 72, 78, 81, 85, 86 and 87; the leaves taken were binder's blanks.
- Barocci 115: the rest of the volume, for the same hand.
- The four BL rows (now in `research/sweep_2026-12-27_bl_catalogue/`), once BL images return.

## Closeout addendum (29 Dec 2026)

A final closeout pass on 29 Dec 2026 checked the remaining Bodleian Greek inventory against both this folder and `research/sweep_2026-12-27_bodleian_munich_greek/` before closing notice `#4424`. No new unread Greek cipher or key match for `barocci122`, `barocci27`, or `barocci115` was found.

### Corpus audit (2,674 TEI records)

Across the 897 Greek TEI records carrying a Digital Bodleian object UUID:
- 552 are ancient Greek papyrus fragments (`(P)` / material papyrus), not medieval codices.
- 175 digitised codices had already been examined across this sweep and `research/sweep_2026-12-27_bodleian_munich_greek/`.
- 170 digitised codices remained unseen (91 `MS. Barocci` and 79 across `Canon. Gr.`, `Holkham Gr.`, `Laud Gr.`, `Auct. T/E/D/F`, `E. D. Clarke`, `D'Orville`, `Selden Supra`, `Cromwell`, `Roe`, `Gr. misc./class./liturg./th.`, `Savile`). Full `<msDesc>` text search across all 170 unseen codices (excluding `<teiHeader>` taxonomy boilerplate) turned up no new cryptographic notes beyond items already read in the catalogue (`Holkham Gr. 14`, 1 unrelated slide online), ordinary monokondyla (`Holkham Gr. 30`, `76`, `80`), Psellus's literary riddles (`Barocci 108`), and the short Hebrew note on `Barocci 177` f. 7r confirmed below.

### Targeted image closeout (49 shelfmarks; 100 reading/native images, 44 probes, 33 manifests)

Every shelfmark opened in this pass is appended to `leaves_opened.tsv` (37 volumes viewed on images, 12 confirmed partial digitisations with 1–16 canvases only):

1. **Previously flagged items settled (3 volumes):**
   - **MS. Barocci 126** (`ff. iii r, 216v`, left unread at low resolution in `research/sweep_2026-12-27_bodleian_munich_greek/`): checked at native resolution; `f. iii r` bottom is a faded cursive Greek/abbreviated pen trial under an ornamental cross, and `f. 216v` bottom beneath the `θωμᾶς` monokondylon is two lines of plain Greek penitential prose (`ποταμοὶ τεθολωμ(έ)ν(οι) βορβορώδεις ... κατέκλυσ(αν) τὴν διάνοιαν ...`). Not a cipher.
   - **MS. Barocci 177** (`ff. iii v, 1r, 7r, 167v, 168r`, c. 1283): `f. 7r` top-margin note checked at 1400 px and confirmed to be a 6-letter Hebrew word in Byzantine/Sephardi semi-cursive, not Greek cryptography; end leaves are plain Greek and blank flyleaves.
   - **MS. Barocci 115** (`ff. 1r–1v`, front leaves): plain Greek table of contents, pen trials (`Λ Λ Λ`, `α α α`), and plain ownership line (`+ ἐγὼ ... τοῦτο τὸ βιβλίον`); `f. 1v` blank. No second passage in the `f. 181v` hand.
2. **Previously unreached Barocci end leaves (14 volumes checked; `Barocci 86` already reached text end in `research/sweep_2026-12-27_bodleian_munich_greek/`):**
   - Reached text end (all plain Greek, no cipher): **Barocci 54** (`ff. 257v–258r`), **62** (`ff. 212v–213r`), **64** (`ff. 100v–101r`), **68** front (`f. 7r`), **72** (`ff. 333v–334r`), **78** (`ff. 143v–144r`).
   - Still inside thick binder's blank blocks at probed depth (no Coxe or TEI cryptography hints): **Barocci 52** (`pp. 296–297`), **53** (`ff. 241r–241v`), **61** (`ff. 232v–233r`), **67** (`ff. 151v–152r`), **68** back (`ff. 167v, 167a r`), **70** (`ff. 399v–400r`), **81** (`ff. 195v–196r`), **85** (`ff. 214v–215r`), **87** (`ff. 355v–356r`).
3. **Unseen Barocci codices (13 volumes, opening and closing leaves; all plain Greek or blank, no cipher):** **Barocci 88** (`ff. 1v, 175r–v`), **89** (`ff. 71v, 99v–100r`), **101** (`ff. 89r, 103r–v`), **120** (`ff. 1v, 115r–v`), **135** (`ff. 1r, 251r–v`), **136** (`ff. iii r–v, 246v`), **139** (`ff. iv r, 232r–v`), **142** (`ff. 1r, 295r–v`), **188** (`ff. 1r, 327r–v`), **214** (`ff. ii r, 329r–v`), **219** (`ff. 1r, 269r–v`), **224** (`ff. 1r, 69r–v`), **227** (`ff. 1r, 74r–v`).
4. **Unseen non-Barocci digitised Greek codices (19 volumes screened):**
   - **7 full codices viewed (all plain Greek, no cipher):** **Canon. Gr. 11** (`ff. 1r, 127r, 130r–v`; `f. 130v` verified at 2x zoom as a standard elementary Greek alphabet and Latin-glossed diphthong table, not a cipher), **D'Orville 115** (`ff. 1r, 93v–94r`), **Holkham Gr. 28** (`ff. 1r, 312v`, inside lower board), **Holkham Gr. 30** (`ff. 1r, 296r`, lower board; ornamental `τέλος βυβλίου` monokondylon), **Holkham Gr. 76** (`ff. 1r, 23v–24r`), **Holkham Gr. 80** (`ff. 1r, 49v`, inside lower board), **Roe 9** (`f. 1r`, lower board).
   - **12 confirmed partial digitisations (1–16 canvases only; manifest-checked, no full-codex images):** **Auct. T. 5. 34** (4 canvases), **Canon. Gr. 36** (4), **Canon. Gr. 38** (4), **Canon. Gr. 48** (1), **Canon. Gr. 108** (3), **Holkham Gr. 88** (2), **Holkham Gr. 114** (13), **Laud Gr. 11** (1), **Laud Gr. 18** (1), **Laud Gr. 21** (1), **Laud Gr. 30a** (3), **Selden Supra 6** (16).
5. **External blockers re-confirmed on 29 Dec 2026:** One check of `searcharchives.bl.uk` for `Egerton MS 2785` confirmed British Library digitised images remain unavailable (`bl.digirati.io` was not probed). Expert access at INTF NTVMR for GA 715 (`Egerton MS 2785`) has been requested and is awaiting reply. Roughly 75 remaining digitised 15th–16th c. Barocci volumes carry no Coxe (1853) or TEI cryptography hints.

## Practical

- In the TEI, `msIdentifier` gives the Digital Bodleian object. The manifest is `https://iiif.bodleian.ox.ac.uk/iiif/manifest/<object>.json` (IIIF 2), and the images are `…/iiif/image/<id>/<region>/<width>,/0/default.jpg`.
- Many Barocci volumes have blank 17th-century Oxford flyleaves. The owners' notes are on the old flyleaves and on the first and last text leaves. Where the binder's blanks are foliated with the text, "the last numbered leaves" miss the text.
- **Licence of the images:** the Digital Bodleian manifests say "Photo: © Bodleian Libraries, University of Oxford. Terms of use: CC BY-NC 4.0". No image is in this folder; every image is linked by its IIIF address.

## Credits

The printed readings are by Nigel Wilson (Bodleian description of Barocci 20, c. 1970) and C.-E. Ruelle (1913, Barocci 33). Coxe (1853) and Gardthausen (1913) listed the alphabets.

Andrew Beling, with AI agents (GitHub: ajbeling).
