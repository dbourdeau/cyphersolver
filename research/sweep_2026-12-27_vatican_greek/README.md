# Vatican Greek manuscripts sweep (27 Dec 2026)

Lane: outer leaves (first 4, last 5 written pages) of Greek books on digi.vatlib.it, first the medical, magical,
astrological, grammatical and miscellaneous ones, then the rest in shelf order.
**118 books (parts of a volume counted singly), about 1,100 written pages looked at, two finds.** The aim was 250 to 300 books; the run stopped at
about two hours, and the shelf-order part had only reached Ott. gr. 12 pt. 1 (all plain there).

**Route.** IIIF manifests and images of digi.vatlib.it. No 403, 429 or bot check. Its robots.txt bars the search, detail, about and news pages
(none used) and asks every agent for `Crawl-delay: 10`. The robots file was only read near the end: until then the sweep ran at one request every 2 s,
faster than the host asks. `leaves.py` now waits 10 s; keep it so (about 100 s a book). dbbe.ugent.be has no robots.txt (404); its
`/occurrences/search_api` needs `Accept: application/json` and `filters[text_mode]=greek`.

## Finds

- Pal. gr. 312, f. 243r foot and f. 243v line 1: in a bowl-divination recipe ("Πρᾶξις τῆς λεκανομαντείας") six key
  words are Greek written in Hebrew letters, right to left, about 38 to 40 letters. Read in part here:
  αὐθεντικόν (written ἀφθεντικόν), ἀετόν, ἀσκόν (or ἄσπιν); three words open. Stevenson 1885 does not mention the letters.
- **Vat. gr. 1871, ff. 166v-167r** (images 336-337; miscellany, 12th c. in the OPAC; the text here is the tale of Hagia Sophia):
  a gift epigram of about 135 signs runs round the opening in brown ink: head of f. 166v, head of f. 167r, right margin of
  f. 167r (top to bottom), foot of f. 167r and foot of f. 166v (both upside down), left margin of f. 166v (bottom to top).
  Common numeral cipher (alpha-theta, iota-koppa and rho-sampi rows reversed), epsilon turned round. **Read here for the most part.**
  Plain = sign seen; [ ] = damaged sign or traces that agree with the letter; ( ) = supplied, not on the page; ? = sign not made out.

  | Place | Letters | Reading | Syllables |
  |---|---|---|---|
  | 166v head, 167r head | δ ε [ξ] ε, ο φ ι ? μ ο ι κ ρ ο ν ? / ε κ π ο θ ο υ δ ω ρ ο ν | δέξαι, ὦ φί(λε), μικρὸν ἐκ πόθου δῶρον, | 7 + 5 = 12 |
  | 167r head, right margin, first signs of foot | ο σ π ε ρ / ο χ ρ ι σ τ ο [σ] λ ε λ ε υ τ α τ ο [ι σ χ η ρ] α / [δ] ο ι ω | ὥσπερ ὁ Χριστὸς {λε} λεπτὰ τῆς χήρα(ς) δύω. | 5 + 7 = 12 |
  | 167r foot, 166v foot | μ ν σ τ ι τ ι κ ε τ ο υ δ ο υ [λ ο] / ? [υ] ο δ ι ν α | μν(ή)σθητι καὶ τοῦ δούλου ? ὁ δεῖνα (or: ἵνα) | 7 + 3, two short |
  | 166v foot, left margin | [φ] ε σ ι ν χ ο ρ ι [γ] ? ? ? ? ? / ? ? ? π λ η μ ε λ [η μ] α | (ἄ)φεσιν χορηγ... πλημμελημά(των) | open |
  | 166v left margin | α κ ο υ σ ι ω ν τ ε κ ε ? ? ? ; above: α μ ι ν ... α κ ο ? ? | ἀκουσίων τε καὶ (ἑκουσίων), ἀμήν. | 12 if so supplied |

  "Accept, friend, a small gift given from love, as Christ (accepted) the widow's two mites. Remember also the servant ... forgiveness
  ... of sins, unwilling and (willing), amen."
  **Share of letters: 104 of 135 signs seen (77 %), 15 damaged but in agreement (11 %), 16 open (12 %).** Below the 95 % read bar.
  Points to weigh:
  - The crib (12-syllable verse on the widow's mites) was tested, not assumed. For it: λευτα, clear, is λεπτά as pronounced (λεφτά); between το and
    the clear α stand exactly five faint signs, as "τοις χηρα" (τῆς χήρα-) asks; δοιω is δύω with οι for υ. The five signs themselves are only
    traces and would not give χήρας without the crib. Against it: "λε" stands twice, and the ς of χήρας is not on the page.
  - οι for ι, η and υ is the writer's habit (μοικρον, τοις, δοιω), as are ε for αι and τ for θ in μνστιτι; there the first vowel is missing and σ stands above the line.
  - Verse 3 is two syllables short as read. "ο δινα" may be ὁ δεῖνα ("so-and-so", the place for a name) or belong to ἵνα (ἄ)φεσιν. No donor's name was read.
  - The scan is 1151 x 1502 px a page, so larger crops add nothing. Ultraviolet or a better photograph could settle the open signs.

  **F. 184v** (image 372) has the opening again in black ink by an untrained hand, "... [ὦ] φίλε μικρῶν ἐκ" (λ φ ϙ ο ε ξ ϙ π ϡ λ? σ ν ε π, about
  16 signs; it confirms φίλε, where f. 166v has one strange sign for λε), then letter trials (κ .. λ α ϡ λ π τ α σ . λ), and at the foot
  "[ε ζ] λ | ν ϙ π λ ο θ ω" = "[ἐγ]ὼ Νικόλας". The same name stands in clear at the foot of f. 179v (image 362): "εγο νηκολαοσ"; the head of
  f. 169v (image 342) has, in another ink, "ἐγὼ πρ(εσβύτερος?) Νικόλα(ος)" (title not certain). Whether Nikolaos wrote the note is not known.
  **Prior art.** Database of Byzantine Book Epigrams, searched 27 Dec 2026 on πόθου + δῶρον (8 hits), λεπτὰ + χήρας (2), μικρὸν + πόθου (1),
  μνήσθητι + δούλου (2), χήρας (7), δέξαι + φίλε, ἀκουσίων + ἑκουσίων, ἄφεσιν + πλημμελημάτων (0 each): this poem is not among them. The nearest is occurrence 18589
  (Athos, Lavra A 100, f. 233r, 12th c.), with "δέξαι εὐμενῶς οὖν ὡς τὰ λεπτὰ τῆς χήρας" and then "μνήσθητι", the same motif and order.
  Not in known.py, DECODE or the Pinakes record (diktyon 68500); five web searches found nothing. **Canart, Codices 1745-1962 (1970), was not
  opened** and may well print or mention the note: check it first. Pages seen: ff. 1-25r, 140r, 142r, 146v-185v; ff. 25v-139v, 140v-141v and 142v-146r not seen.

## Known cipher material met

- Barb. gr. 197 (alchemists), f. 105r foot: the "formula of the crab", a line of signs closed by "ὁ νοήσας μακάριος";
  f. 105v: "Ἀλφάβητος τῶν γραμμάτων" with the "Hellenic" and "hieroglyphic" cipher alphabets and two lines in them.
- Vat. gr. 1892, f. 85v: alphabets headed γράμματα ἑλληνικά, ῥωμαϊκά, ἱερογλιφικά, each sign with its letter. Keys only.

## Doubtful

- Pal. gr. 211, ff. 96r and 96v, feet: two rough lines after a cross in a late, untrained hand, "+ α ρ ι σ δ μ ο ν ξ ο ο ρ αν απ φ ..."
  and "+ α ρ ι σ ε ξ ν θ ι Η Τ αμμ ν ξ Ε απ ρ / θ π φ π θ ν", with zigzag strokes. They look like letter practice.
- Vat. gr. 1871, f. 11v foot: a broken line of about 20 letters, "τε . π . ε του λ.. ..."; looks like plain Greek, not read.
- Ott. gr. 1, f. 372v foot: one line in rough plain letters, "αφωσουρ.χθησ ...", not made out; no cipher signs.

## Looked at and excluded

- Vat. gr. 1897, f. 183v: a word list in plain Greek, and the letter-number puzzle (24 letters sum to 3999, three groups of 1333).
- Vat. gr. 1902, f. 77r: charm with ring signs and letter strings, no text in cipher. f. 78: amulet, plain Greek.
- Vat. gr. 1865, ff. 83v-85r, Vat. gr. 1753, ff. 16v-18v: recipes and an exorcism in plain Greek.
- Vat. gr. 2383, ff. 98v-100r (microfilm): vertical and crossing notes in plain Greek, hard to read on the film; no cipher signs made out.
- Vat. gr. 1751, f. 318v: pen trials and headings, plain. Vat. gr. 1871, ff. 1-2 neumes, f. 147r names in an exorcism.
- Vat. gr. 1538, ff. 283-285: Italian recipes in Greek letters, plain transliteration. Vat. gr. 1276, f. 180r: solfege syllables.
- Barb. gr. 41 ff. 104-108, Barb. gr. 127 f. 337, Ott. gr. 228 ff. 102-105, Pal. gr. 367 ff. 135, 139: riddles and alphabet verses, plain.
- Barb. gr. 443 f. 155v, Barb. gr. 570 last leaf, Barb. gr. 36 f. 46v, Pal. gr. 101 f. 194r, 131 f. 162v, 103 ff. 156v-157v,
  113 f. 270v, 90 f. 2r, 91 f. 325: prayers, colophon, notes and pen trials, plain (Barb. gr. 36 not fully read).
- Barb. gr. 279: the OPAC speaks of a page "ignotis litteris"; not found on the outer leaves.
- Vat. gr. 1056 f. 243v (planets with their signs), Vat. gr. 191 f. 397r (horoscope), Vat. gr. 1700 last leaf (lunar numbers),
  Vat. gr. 210, 211, 1058, 1059 (tables), Vat. gr. 208 (geometry): ordinary signs and numbers, no cipher.
- Vat. gr. 952 ff. 192v-193v: recipes, one for secret writing and one for gold ink, in plain Greek. Vat. gr. 1702 f. IIv: a plain letter.
- Ott. gr. 2 pt. 2 f. 343v: plain ownership note of Frankiskos Akkidas, Rome, in the year of the world 7091. Vat. gr. 12 last leaf: pen trials, plain.

## Left to do

- Vat. gr. 1871: Canart 1970, and the pages not seen (at 10 s a page about 40 minutes). Decision of 27 Dec 2026: no target until Canart 1970, the printed description of this book, is opened. Its index volume (vol. 2) is on archive.org as OCR text and prints the first verse of the note, so Canart had read it, at least in part; vol. 1, with the description, was not found there (PR #4545, `research/reread_2026-12-27_vatgr1871_palgr312/`).
  At 77% of the letters the text is also under the read bar. One stretch (head of f. 167r) was read again from the image and agrees.
- Pal. gr. 312: Delatte (Catoptromancie 1932; Anecdota Atheniensia I) and CCAG V for a parallel to the recipe.
- Shelf order from Ott. gr. 13 on, then Pal. gr., Barb. gr., Urb. gr., Vat. gr. Other early books by the OPAC dates: Barb. gr. 158, 182, 276, 285, 310, 318,
  320, 331, 336, 372, 430, 446, 461, 471, 547, 555, 87; Ott. gr. 174, 212, 250, 251, 297, 326, 339, 373, 63, 85, 86;
  Pal. gr. 14, 220, 431 pt. B; Urb. gr. 105, 15, 154, 17-22, 35, 61, 82. Notes and miscellanies gave both finds; the plain patristic books gave none.
- The page "ignotis litteris" of Barb. gr. 279.

## Books seen

A star is an extra exposure or an inserted leaf with the same number. "Film" is a microfilm, numbers are frames (double pages). Pages the ink test called blank
were looked at small, except those of Ott. gr. 10, 11 and 12, which were not looked at. Raw list: `seen.jsonl` (it lacks ff. 15r-25r of Vat. gr. 1871).

| Book | Outer leaves | Inner leaves |
|---|---|---|
| Barb. gr. 10 | 1r, 1v, 2r, 2v; 66v, 67r, 67v, 68r, 68v |  |
| Barb. gr. 22 | Ir, Iv, IIr, IIv, 302v, 303r, 303v, 304r, 304v |  |
| Barb. gr. 36 | Ir, 1r, 1v, 2r; 43v, 46v |  |
| Barb. gr. 41 | Ir, 224v; 228v | 104r, 105r, 106r, 107r, 108r |
| Barb. gr. 70 | Ir, Iv, IIr, 1; 154*, 150, 153*, 151, 152 |  |
| Barb. gr. 71 | 1r, 1v, 2r, 2v; 75v, 76r, 76v, 77r, 77v |  |
| Barb. gr. 74 | 1r, 2r, 2v, 3r; 85v |  |
| Barb. gr. 127 | Ir, Iv, 1r, 1v; 336v, 337r, 337v, 338r, 338v | 337r, 337v |
| Barb. gr. 197 | Ir, IIv, 1r, 1v; 112v, 113r, 113v, 114r, 114v | 105r, 105v, 106r |
| Barb. gr. 249 | Ir, Iv, 1r, 1v; 128v, 129r, 129v, 130r, 130v |  |
| Barb. gr. 279 | Ir, 1r, 1v, 2r; 311r, 311v, 312r, 312v |  |
| Barb. gr. 383 | Ir, IIr, IIv, Vv, VIr, VIv, VIIr, VIIv |  |
| Barb. gr. 443 | Iv-2r, IIv-1r, 1v-2r, 2v-3r; 155v-156r, 156v-157r, 157v-158r, 158v-159r, 159v-1r |  |
| Barb. gr. 570 (film) | 2, 3; 233, 234, 235 |  |
| Ott. gr. 1 | 1r, 1v, 2r, 2v; 371r, 371v, 372r, 372v, 373r |  |
| Ott. gr. 2 pt. 1 | 1r, 1v, 2r, 2v; 157v, 158r, 158v, 159r, 159v |  |
| Ott. gr. 2 pt. 2 | 160r, 160v, 161r, 161v; 341v, 342r, 342v, 343r, 343v |  |
| Ott. gr. 3 | 1r, 1v, 2r, 2v; 246v, 247r, 247v, 248r, 248v |  |
| Ott. gr. 5 pt. 1 | Ir, Iv, Ir*, 1r; 94v, 95r, 95v, 96r, 96v |  |
| Ott. gr. 5 pt. 2 | 97r, 97v, 98r, 98v; 214v, 215r, 215v, 216r, 216v |  |
| Ott. gr. 6 pt. 1 | 1r, 1v, 1r*, 1v*; 180v, 181r, 181v, 182r, 182v |  |
| Ott. gr. 6 pt. 2 | 183r, 183v, 184r, 184v; 374v, 375r, 375v, 376r, 376v |  |
| Ott. gr. 7 | Ir, 1r, 1v, 2r; 221v, 222r, 222v, 223r, 223v |  |
| Ott. gr. 10 pt. 1 | 1r, 1r*, 1v*, 1r*; 115v, 116r, 116v, 117r, 117v |  |
| Ott. gr. 10 pt. 2 | 118r, 118v, 119r, 119v; 235v, 236r, 236v, 237r, 237v |  |
| Ott. gr. 11 pt. 1 | 1r, 1r*, 1v*, 2r; 156v, 157r, 157v, 158r, 158v |  |
| Ott. gr. 11 pt. 2 | 159r, 159v, 160r, 160v; 299v, 300r, 300v, 301r, 301v |  |
| Ott. gr. 12 pt. 1 | 1r, 1r*, 1v*, 2r; 98v, 99r, 99v, 100r, 100v |  |
| Ott. gr. 228 |  | 102r, 103r, 104r, 105r |
| Pal. gr. 48 | 1r, 1v, 2r, 2v; 192r, 192v, 193r, 193v, 195r |  |
| Pal. gr. 71 | Ir, Iv, 1r, 1v; 150v, 151r, 151v, 152r, 152v |  |
| Pal. gr. 77 | Ir, 1r, 1v, 2r; 112v, 113r, 113v, 114r, 114v |  |
| Pal. gr. 90 pt. 1 | 1r, 1v, 2r, 3r; 227v, 228r, 228v, 229r, 229v |  |
| Pal. gr. 90 pt. 2 | 231r, 231v, 232r, 232v; 477v, 478r, 478v, 479r, 479v |  |
| Pal. gr. 91 | Ir, Iv, 1r, 1v; 323v, 324r, 324v, 325r, 325v |  |
| Pal. gr. 92 | Ir, 1r, 1v, 2r; 238r, 238v, 239r, 239v, VIIv |  |
| Pal. gr. 98 | 1r, 1v, 2r, 2v; 241v, 242r, 242v, 243r, 243v |  |
| Pal. gr. 101 | Ir, Iv, IIr, IIv, 192r, 192v, 193r, 193v, 194r |  |
| Pal. gr. 103 | 1r, 1v, 2r, 2v; 156v, 157r, 157v, 157r*, 157v* |  |
| Pal. gr. 111 | 1r, 2r, 2v, 3r; 204r, 204v, 205r, 206v, 207v |  |
| Pal. gr. 112 | Ir, 92r |  |
| Pal. gr. 113 | Ir, IIr, 1r, 1v; 268v, 269r, 269v, 270r, 270v |  |
| Pal. gr. 128 | 1r, 1v, 2r, 2v; 183r, 183v, 184r, 184v, 185r |  |
| Pal. gr. 131 | Ir, 1r, 1v, 2r; 162v, 163v |  |
| Pal. gr. 142 | 1r, 1v, 2r, 2v; 271v |  |
| Pal. gr. 146 | 1r, 2r, 2v, 3r; 286v, 287r, 287v, 288r, 288v | 215v, 216r, 216v, 217r, 217v, 218r, 218v, 219r |
| Pal. gr. 199 | Ir, Iv, 1r, 1v; 475v, 476r, 476v, 477r, 477v |  |
| Pal. gr. 208 | Ir, Iv, 1r, 1v; 245v, 246r, 246v, 247r, 247v |  |
| Pal. gr. 211 | 1r, 1v, 2r, 2v; 95v, 96r, 96v, 97r, 97v |  |
| Pal. gr. 212 | Ir, 1r, 1v, 2r; 176v, 177r, 177v, 178r, 178v |  |
| Pal. gr. 213 | Ir, IIv, 1r, 1v; 298r, 298v |  |
| Pal. gr. 233 | 1r*, 1v*, 2r, 2v; 157v, 158r, 158v, 159r, 159v |  |
| Pal. gr. 234 | 1r, 1v, 2r, 2v; 94v, 95r, 95v, 96r, 96v | 13v |
| Pal. gr. 243 | 1r, 1v, 2r, 2v; 260v, 261r, 261v, 262r, 262v |  |
| Pal. gr. 256 | 4r*, 3r*, 3v*; 389v, 390r, 390v, 391r, 391v | 391v |
| Pal. gr. 278 | 1r, 2r, 3r, 3v; 299v, 300r, 300v, 301r, 301v |  |
| Pal. gr. 295 | Ir, Iv, 1r, 1v; 228v, 229r, 229v, 230r, 230v |  |
| Pal. gr. 297 | Ir, 1r, 1v, 2r; 182v, 183r, 183v, 184r, 184v |  |
| Pal. gr. 312 | Ir, 1r, 1v, 2r; 241v, 242r, 242v, 243r, 243v | 18r, 24r, 213v, 214r, 229v, 230r, 230v, 242v |
| Pal. gr. 316 | 1r, 1v, 2r, 2v; 184v, 185r, 185v, 186r, 186v |  |
| Pal. gr. 319 | Ir, Iv, IIr, IIv, 392r; 394r, 394v, 395r, 395v |  |
| Pal. gr. 323 | 1r, 1v, 2r, 2v; 90v, 91r, 91v, 92r, 92v |  |
| Pal. gr. 328 | Ir, Iv, 1r, 1v; 169v, 170r, 170v, 171r, 171v |  |
| Pal. gr. 339 | 1r, 1v, 2r, 2v; 111r, 111v, 112r, 112v, 113r |  |
| Pal. gr. 355 | 1r, 1v, 2r, 2v; 230v, 231r, 231v, 232r, 232v |  |
| Pal. gr. 358 | 1r, 2r, 2v, 3r; 230r, 230v, 232r*, 235r*, 235v |  |
| Pal. gr. 360 | 2r*, 3r, 4r, 4v; 344v, 345r, 345v, 346r, 346v |  |
| Pal. gr. 363 | 1r, 1v; 3r*, 3v, 412v, 413r, 413v, 414r, 414v |  |
| Pal. gr. 364 pt. 1 | 1r, 1v, 1r*, 1v*; 140v, 141r, 141v, 142r, 142v |  |
| Pal. gr. 364 pt. 2 | 143r, 143v, 144r, 144v; 352v, 353r, 353v, 354r, 354v |  |
| Pal. gr. 365 | 1r, 1v, 2r, 2v; 222v, 223r, 223v, 224r, 224v |  |
| Pal. gr. 366 | 1r, 1v, 2r, 2v; 160v, 161r, 161v, 162r, 162v |  |
| Pal. gr. 367 | Ir, IIr, IIIr, IVr, 193v, 194r, 194v, 195r, 195v | 135r, 139r |
| Pal. gr. 400 | Ir, Iv, IIr, IIv, 402v, 403r, 403v, 404r, 404v |  |
| Vat. gr. 12 (film) | 2, 3; 260, 261, 262 |  |
| Vat. gr. 14 | 1r, 1r*, 1v-2r, 1v-2r*; 150v-151r*, 151v-152r, 151v-152r*, 152v-153r, 152v-153r* |  |
| Vat. gr. 17 (film) | 2, 3; 61, 62, 63 |  |
| Vat. gr. 20 (film) | 2, 3; 138, 139, 140 |  |
| Vat. gr. 22 (film) | 2, 3; 267, 268, 269 |  |
| Vat. gr. 23 | IIv, IIIr, IIIv, 1r; 111v, 112r, 112v, 113r, 113v |  |
| Vat. gr. 191 | Ir, IIr, IIv, IIIr, 395v, 396r, 396v, 397r, 397v |  |
| Vat. gr. 208 (film) | 2, 3; 242, 243, 244 |  |
| Vat. gr. 210 (film) | 2, 3; 152, 153, 154 |  |
| Vat. gr. 211 (film) | 2, 3; 233, 234, 235 |  |
| Vat. gr. 266 | 1r, 1v, 2r, 2v; 238r, 238v, 239r, 240r, 240v |  |
| Vat. gr. 279 (film) | 2, 3; 362, 363, 364 |  |
| Vat. gr. 280 (film) | 2, 3; 225, 226, 227 |  |
| Vat. gr. 282 (film) | 2, 3; 460, 461, 462 |  |
| Vat. gr. 292 (film) | 2, 3; 293, 294, 295 |  |
| Vat. gr. 299 | Ir, 1r, 1v, 2r; 517v, 518r, 518v, 519r, 519v |  |
| Vat. gr. 300 | 1r, 1v, 2r, 2v; 302v, 303r, 303v, 304r, 304v |  |
| Vat. gr. 952 (film) | 2, 3; 197, 198, 199 |  |
| Vat. gr. 1056 | Ir, 1r, 1v, 2r; 242v, 243r, 243v, 244r, 244v |  |
| Vat. gr. 1057 (film) | 2, 3; 164, 165, 166 |  |
| Vat. gr. 1058 (film) | 2, 3; 506, 507, 508 |  |
| Vat. gr. 1059 (film) | 2, 3; 573, 574, 575 |  |
| Vat. gr. 1066 (film) | 2, 3; 180, 181, 182 |  |
| Vat. gr. 1134 (film) | 2, 3; 150, 151, 152 |  |
| Vat. gr. 1205 (film) | 2, 3; 148, 149, 150 |  |
| Vat. gr. 1276 | IIv, 1r, 1v, 2r; 178v, 179r, 179v, 180r, 180v |  |
| Vat. gr. 1538 (film) | 2, 3; 296, 297, 298 |  |
| Vat. gr. 1554 (film) | 2, 3; 219, 220, 221 |  |
| Vat. gr. 1698 | Ir, Iv, IIIr, IIIv, 141v, 141r*, 141v*, 142r, 142v |  |
| Vat. gr. 1700 (film) | 2, 3; 167, 168, 169 |  |
| Vat. gr. 1702 | Ir, IIv, 1r, 1v; 206v*, 207r, 207r*, 207v, 207v* |  |
| Vat. gr. 1751 | Ir, IIIr, IIIv, IVr, 316v, 317r, 317v, 318r, 318v |  |
| Vat. gr. 1753 | Ir, 1r, 1v, 2r; 529r*, 529v, 529v*, 530r, 530r* | 16v, 17r, 17v, 18r, 18v |
| Vat. gr. 1759 | Ir, Iv, IIr, IIv, 425r, 425v, 426r, 426v, IVv |  |
| Vat. gr. 1865 | Ir*, Ir, 1r, 1v; 188v, 189r, 189v, 190r, 190v | 83v, 84r, 84v, 85r |
| Vat. gr. 1868 | Iv, 1r, 1v, 2r; 241v, 242r, 242v, IIr, IIv |  |
| Vat. gr. 1869 | Ir, 1r, 1v, 2r; 55v, 56r, 56v, IIr, IIv |  |
| Vat. gr. 1871 | Ir, 1r, 1v, 2r; 183v, 184r, 184v, 185r, 185v | 3r-25r, 140r, 142r, 146v-183r |
| Vat. gr. 1889 | 1r, 1v, 2r, 2v; 60v, 61r, 61v, 62r, 62v |  |
| Vat. gr. 1892 | Iv, 1r, 1v, 2r; 206v, 207r, 207v, 208r, 208v | 85r, 85v |
| Vat. gr. 1897 | Ir, Iv, IIr, IIv, 276v, 277r, 277v, 278r, 278v | 183v |
| Vat. gr. 1902 | Ir*, Iv*, IIr*, IIv*, 437v*, 438r*, 438v*, IIIr*, IVr* | 63r, 64r, 65r, 66r, 67r, 68r, 69r, 70r, 71r, 72r, 73r, 74r, 75r, 76r, 77r, 78r |
| Vat. gr. 1949 | 1r, 1v, 2r, 2v; 417r, 417v, 418r*, 418r*, 418r* |  |
| Vat. gr. 2383 (film) | 2, 3; 197, 198, 199 |  |
