# Munich early books, second part sweep (2026-12-27)

Run by a Claude session (viewing lane, model claude-opus-5-6). State at 06:15: 225 books, 2329 images,
312 contact sheets viewed, 35 sheets of pages the blank filter had dropped also checked.

Material: 750 Latin and German books and fragments of the Bayerische Staatsbibliothek dated before 1100 in the
Handschriftenportal, with a scan, that `research/sweep_2026-12-26_munich_early` (150 books) had not seen. Oldest first.

## Routes

- Manifest `https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb<8 digits>/manifest`, images
  `https://api.digitale-sammlungen.de/iiif/image/v2/bsb<8 digits>_<5 digits>/full/<width>,/0/default.jpg`; one request
  every 2 seconds, no 403 or 429 to these scripts.
- **27 Dec 2026, 06:14: harvest stopped, the host refuses Claude's bot.** `api.digitale-sammlungen.de` has no robots.txt (404) but
  answered 403 to two requests that the coordinating session sent under the name "ClaudeBot/1.0". The 225 books here, and the detail
  crops, were fetched before that was known, by scripts that call themselves "Mozilla/5.0", a browser name; that is why they were not refused.
  No request was made after that finding (the download had ended at 06:12). Ask the Bavarian State Library (Bayerische Staatsbibliothek) for permission
  before going on; do not go on under a browser name.
- `scripts/mends2.py` (from 05:20 `mends3.py`, same choice of pages, miscellanies and school books first, fragments last) takes images 2 to 6 and the last six written leaves (the manifest labels name the binding views,
  which are skipped); every image of a fragment of 13 images or fewer. **Seen means these pages only**, not the whole
  book. `seen.tsv` gives the image numbers per book.
- `scripts/sheets3.py` makes sheets of 8 pages; dropped blank pages go to small sheets, which were checked for faint notes.
- Descriptions: Handschriftenportal search and TEI (`scripts/hspterm.py`, `scripts/desc.py`), printed catalogues of the
  library in OCR (`scripts/ocr.py`).

## Finds

Two short strings, both in `candidates.json`, both class C. Neither is proved to be cipher.

- **Clm 14197 f. 136v** (bsb00035171 image 276, end of the 8th c.): overlined SUIOANMIS, nine letters, a dot on each
  side, above the quire number XVII and below "Fratres orate pro me ad dominum". The printed Emmeram catalogue II and
  the Handschriftenportal print "Suioccnmis" and say it cannot be interpreted; "cc" on the image is an open a.
  Possible reading: su(m) Ioan(nes) mis(er). CLA IX and Bischoff were not checked.
- **Bamberg Msc.Can.11 f. 34r** (bsb00140703 image 71, book of the 9th c.; not a Munich book, found through the text
  search below): about 17 large letters one below the other between the columns, "crude (senseless?) inscription" in
  the catalogue. Two signs are smudged. It may be a pen trial.

## Seen and excluded

| Item | What it is |
|---|---|
| Clm 14200 f. 179v foot (bsb00035991 image 362) | 10th/11th c. letter game, not in the catalogue entry: "Amen mena mane / amen mena amne neam nema / enam name emna", the letters of AMEN in new orders. Read |
| Clm 13084 f. 91r last line | text spaced out to fill the line (c i r c u l o) |
| Clm 14390 f. 111v (bsb00046513 image 224) | explicit in Tironian notes, read in the printed catalogue |
| Clm 14080 f. 112v (bsb image 230) | names Louganpert, Tuto, Maxo in Greek letters; printed in the Emmeram catalogue I p. 184 (after Bischoff) |
| Clm 1133 f. 215r (image 433) | the ten Arabic figures with Roman values |
| Clm 6224 f. 250r (image 505) | cursive Latin lesson note |
| Clm 17194 f. 221r (image 443) | Greek alphabet |
| Clm 3514 images 5, 6 | collects and a neumed antiphon of St Theodolus, plain Latin |
| Clm 6298 f. 114, 6300 last leaf, 6329 f. 192r, 6343 f. 133v, 4577 f. 1 | prayers and alphabets; "ego Adallei.. hic legi"; AMEN cross and scribe's line; names; relic list |
| Clm 14300 f. 109v | two Latin riddle verses over erased pen trials, printed in the catalogue |
| Clm 14645, 14854, 19415 | closing note of Junillus ("Iunili ... scribat"), corrupt Latin, discussed in print (Kihn 1880) |
| Clm 29270(5) image 10 | margin flourish of five or six joined strokes, no letters |
| Clm 29670(5) images 1-4 | 15th c. maxims written across an 8th/9th c. glossary |
| Clm 14461, slip after f. 150 (bsb00046446 images 303, 304) | two letter crosses (Z DIA BIZ SAB Z HGF BFRS), the Zacharias blessing against plague, a later paper slip; f. 150rv: Latin and Old High German pen trials, printed (Steinmeyer/Sievers 2, 347) |
| Clm 28118 last page (bsb00054966 image 436) | drawn cross with the alphabet in a ring, pen trials ("probatio incausti mediolacensis") |
| Clm 337 inner front cover (bsb00147803 image 2) | alphabet a to r with a second row under it: the same alphabet turned upside down (reads from the right); 16th c. trial, not a key; f. 158 is a table of the Beneventan letter forms |
| Clm 14429, 14674, 16128, 19408, 19416 and others | neumes, alphabets, pen trials in plain letters |

## Items named by the catalogues

Search of the Handschriftenportal (dates 400 to 1120) for Geheimschrift, verschlüsselt, unentziffert, bfk, Geheimalphabet,
Zauberzeichen and the like: 38 records with Geheimschrift. No record says "undeciphered" for an early Munich book.
A second search (`scripts/hsptext.py`, 40 terms such as Kryptogramm, sinnlos, ungedeutet, Buchstabenfolge, Bedeutung
unklar, untereinander, Vokale durch) gave the Bamberg item above and one string not seen: Gotha Memb. II 119 f. 55r
(11th c.), "pl.: c: r: cc: l: b: rr [?]: p [?]: pr: l: x: l: r: R::", probably initials or abbreviations; the image
host dhb.thulb.uni-jena.de answers with a bot page and was not tried again.

| Item | What it is |
|---|---|
| Clm 19550 f. 244r (bsb00139265, bsb00096529) | the late lead of the first Munich sweep, noted there as having no scan. It has two. The recipe is in the reversed alphabet and the manuscript gives the plain text beside it (Handschriftenportal; Bischoff 1954 p. 5): not a lead |
| Clm 3751 ff. Ir, Iv, 1r (bsb00114289 images 3, 4) | alphabets; Rfgknhbrt = Reginhart; title in the vowel cipher; read in the catalogue |
| Clm 14143 f. 135v | "Beda contra Julianum" in the vowel cipher, read in the catalogue |
| Clm 14727 ff. 31v-32r (bsb00104000 images 64, 65), 14th c. | letter of Petosiris, sensitive words in the vowel cipher (zpfmfgblf = zoemegale); the catalogue says only "single terms in secret writing", they read at sight |
| Clm 3728 f. 2r, 14434 f. 157r, 21525 f. 139r, 6404 f. 47v, 3748 f. 106v, 3767, 2944, 14505, 14569 f. 44r | vowel cipher: Josephus, peremunt, corrector's note, Omnia vincit amor, glosses; read in the catalogues or the gloss literature |
| Clm 14836 f. 80 | the treatise on dots and B F K P X, printed |

## Doubtful

- Clm 14046, front leaf verso (bsb00013396 image 4, 10th/11th c.): a row of about ten capitals, read here O I O Ч O (O O or
  omega) I N O E; the printed Emmeram catalogue I gives "OIMOMINOE" among the pen trials, without comment. The scan is a
  poor microfilm; a colour image is needed before anything is said about it.
- Clm 14380 f. 114v foot (bsb00031763 image 229): about 12 small letters under the last line, "goqna… sisi"(?); poor microfilm, probably
  a pen trial. Not in the printed description.
- Clm 14315 f. 142v (bsb00046619 image 284): "reiz chr" written four times among 11th/12th-century pen trials and owner notes; not in the
  printed list of the trials. Ordinary letters, perhaps a German word; not read as cipher.
- **Clm 6243 f. 238v**, top edge (bsb00054483 image 480), one line, about 57 letters, in a hand of about the 9th century, over the pact of
  the Bavarian bishops. Transcription, spaces as on the page, doubtful letters in brackets:
  `tolle c[a] lpú & tolle[r]e pone caiphal ult[r]icis situnonrog[a]stimep[..]o.`
  Below the `&` stands a small separate sign like R or B. The a of `c[a]` is an open a or an ae shape; `lpú` has a stroke over the u; the
  two letters before the last o are blurred (`peto`?). Word division of the last group is mine: `si tu non rogasti me p..o`, or
  `si tu non rogas timere p..o` if an abbreviation is assumed.
  Clear Latin: tolle, et, tollere, pone, ultricis, si tu non rog-. Not Latin: `ca lpu`, `caiphal`.
  Tried by hand: `caiphal` backwards is lahpiac, and Caiphas backwards is saphiac, so it is not Caiphas reversed; Caiaphas with a wrong last letter
  is possible. As a word puzzle, "take the head from tollere, put the head of ultrix" gives V + OLLERE, but needs `ca lpu` = caput and
  `caiphal` = capital, which are guesses. A charm with nonsense words is as possible. Not explained. It is not in the catalogue
  description; known.py, DECODE and one web search found nothing. The letters are ordinary and most words are Latin, so it is not a row.
- Clm 6366 last leaf verso, foot (bsb00115088 image 274): one word of about 10 letters among pen trials, "d oirrga..d", not made
  out. The two lines of signs higher up, and the row in Clm 6370 (bsb00045112 image 95), are neumes written without a text.
- **Clm 6400 last leaf**, after EXPLICIT of Cicero, De inventione (bsb00026311 image 278, by the catalogue f. 141v; end of the 10th c.),
  nine letters in a fainter ink: `.V.V.V. ???. F.F.F.` **Probably explained**: VVV RRR FFF, the letters of the prophecy on the fall of Rome told of
  Bede (*Venit victor validus*; *Regna ruent Romae*; *ferro flammaque fameque*; see
  `research/sweep_2026-12-27_amulets_slates_graffiti/README.md`, Moissac, where MDM stands beside the same three groups). VVV and FFF
  are clear. The middle three look like lambda on the black and white scan: a tall left stroke and a right leg, no bowl visible, perhaps a trace of a
  bar at the top left of the second. RRR with faded bowls is possible but not seen, so the reading rests on the two outer groups. Not a row.
- Gotha Memb. II 119 f. 55r: see above; string of single letters with colons, image not seen.
- Clm 14569, margin entry quoted in the Handschriftenportal ("narrea narrea ... ubi sarcarca"): puzzling words, more like
  a charm or jingle than a cipher.

## What is left

- 525 of the 750 books of the list were not reached (225 done; `seen.tsv` names those seen), and the inner pages of every book.
  **Do not rerun `scripts/mends3.py` or the other download scripts here**: the host refuses Claude's bot (see Routes, 27 Dec 2026). First get
  permission from the Bavarian State Library, then fetch under the name and at the rate it allows.
- Three images were half downloaded when the sheets were made and were not seen: Clm 14356 image 303, Clm 14447 image 279, Clm 6409
  image 2 (front cover). They were not fetched again, for the same reason.
