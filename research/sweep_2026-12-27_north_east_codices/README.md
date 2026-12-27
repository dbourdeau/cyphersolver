# Irish, British, Belgian, Czech, Polish and Nordic early books sweep (27 Dec 2026)

Run by Claude (claude-opus-5-6), one lane of the third wave. **Unfinished.** One call hung from about 04:15 to 08:10, past
the 06:45 stop, so only the first half hour was active work; the downloads ended on their own at 05:55. The Belgian
page images on disk were looked at afterwards, the same day (see "Contact sheets viewed, 27 Dec 2026").

**Result: no new unread ciphertext established; `candidates.json` is empty.** There are six catalogue notes of cipher
writing in Irish books, of which only two are before 1500 for certain. None is vetted.

## Catalogue notes to check (none is a row)

Quoted from the library catalogues as shown on Irish Script on Screen (ISOS). The pages themselves were not looked at. No
web search and no DECODE search was done, so none may be called unread. `kk.py` finds none of these six notes in our lists.

| Book | Date in the catalogue | Note |
|---|---|---|
| RIA 23 E 29 (Book of Fermoy), modern p. 53 or near it | colophon dated 1457 | Todd: "four lines of consonant and coll Ogham" mixed, very difficult to read, a third of each line lost. Page to be confirmed |
| King's Inns MS 12, f. 20r | 15th c. | The catalogue says only "Cipher" |
| RIA D i 3, f. 1v | composite, 14th (?), 17th, 18th c. | Marginal note the cataloguer was "unable to decipher": `.p.i.b.p.`, `.s.t.c.`, `.l.d.t.e.`. May be abbreviations |
| RIA 24 P 33, p. 31 | 17th c.; the notes there are of 1677 | "some cryptic writing" under a line of note (2), beginning perhaps "a Xember" |
| RIA 23 D 4, p. 67 | 17th c. | "3 cryptic" lines, `i. D. o. má tá nac d. m` |
| RIA C iv 3, p. or f. 203 | 17th c. book | Scribbled numbers in a late hand, "perhaps a cypher" |

Already in the project: Egerton MS 88 (catalogue 3760, f. 28r) and RIA 23 Q 6, pp. 45 and 50 (3761). ISOS lists more
cipher passages in Egerton 88 (among them the ends of notes (22)-(29), and note (49), "in cipher, and much defaced", f. 36v); whether entry
3760 covers them was not checked.

Read by the catalogue, or with a key: King's Inns MS 15; NLI G 3 (key on f. 16r); NLI G 453 and G 455 (consonant ogham); NLS Adv.
72.1.2 (`Bhs ldlc bhn lngtngr sld` = "Is olc an litir so"); NLS Adv. 72.1.5, f. 7r (transliterated).

## Routes and what was covered

- **ISOS**: 523 manuscript pages, 465 with a description; word search (`isossearch.py`, 185 hits). Of the hits, the first 90
  were read in short context; the rest only where they matched a narrower list, so plain ogham notes in later RIA and TCD entries
  were not read. No page images were opened.
- **Mmmonk corpus list** (public spreadsheet): 148 books of the 12th century or earlier. 106 have manifests at Ghent or on
  sharedcanvas.be; end leaves of 104 were downloaded (13 images a book, as a rule). `books_seen.tsv` gives each one.
- **Looked at**: the downloaded outer images of all 104 books, at contact-sheet size or smaller, doubtful places enlarged. No cipher
  seen. These are not whole-book checks: see the next section.
- **Polona**: 1,935 records from 13 loose queries for old books; no cipher word in them; 15 dated before 1200. No images.
- **Liège (DONum)**: browse lists only: 2 books of the 9th c., 1 of the 10th, 2 of the 11th, 27 of the 12th. PDFs only.
- **Manuscriptorium**: no search worked; three guessed addresses of its search service returned errors or 404.

## Contact sheets viewed, 27 Dec 2026

Offline, no requests. All 104 sheets (`b_000` to `b_103`, 831 pages) were looked at. The number of sheets and the number of
books are both 104 by chance: a sheet holds 8 pages and books run on from one sheet to the next. The sheets show 102 books;
Bruges 131 and 184 are on none, because the script had left out all their images. The 517 images it left out of the 104
books were therefore looked at too, as small thumbnails: covers, blank leaves and a few pages of ordinary text. Two more
files are incomplete downloads, skipped by the script, and only their upper parts can be seen: Bruges 254, last flyleaf verso
(top 70%: faint Latin, upside down, showing through; the rest missing, so the book is `part`), and Bruges 58, front cover.
That makes 1,350 images, all that are on disk for these books. `yes` in `books_seen.tsv` means this and no more: about
13 outer images of the book, not its inside. Ghent UB 308 and UB 76 have no images and stay `no`.

**No cipher found; no row added.** The places that were enlarged, from originals only 900 pixels wide:

| Place | What it is |
|---|---|
| Ghent UB 224, f. 77r | Lines of repeated letters, `h b ss d r d r b ss ddd r d r b`, under short titles, one of them "Bergerette", in a late medieval hand. It looks like the step letters of the basse danse (b = branle, ss = simples, d = double, r = reprise). Judged from the pattern alone; no literature checked |
| Ghent UB 147, f. 133r | Letter grid with letters picked out in red: a figure poem naming St Bavo. The Latin reads along the lines |
| Ghent UB 92, f. 1v | Alphabets with the names of their inventors, in plain Latin |
| Ghent UB 2746, f. 2r | Sol-fa syllables (`re sol fa sol mi re`) |
| Bruges 615, f. 18v | Old Latin cursive, not cipher |
| Bruges 91, front board | Alphabet and large separate letters; pen trials |
| Bruges 102, back flyleaf | One drawn letter D with a small filling; pen trial |
| Bruges 149, f. 1r | Stretched letters, partly unread, perhaps "et cetera" below; taken as a pen trial |
| Bruges 183, ff. 104v-105v and back board | Dense, much shortened Latin school notes, some upside down |
| Bruges 395, front board | Two lines of French on binding waste, turned sideways |
| Bruges 402, back flyleaf | Drawing of a beast with a rubbed line under it, not legible at this size |

Also not legible at this size, with nothing that points to cipher: Ghent UB 239, f. 126v (rubbed Latin); offsets and
show-through in Bruges 27 (front board), 79 (f. 168v); two rubbed lines at the top of Bruges 83, f. 1r; the first flyleaf of Brussels KBR 10127-44 (a few specks of ink).

## Hosts

**User agent.** Every request in this lane went out under a browser name. The rule to use "ClaudeBot/1.0" was read at 08:10,
after the last request, so **no host has been tested under the honest name**. The copies in `scripts/` now send
ClaudeBot/1.0; test each host with one request first and stop at a 403 or 429.

| Host | What happened |
|---|---|
| view.nls.uk | robots.txt refuses ClaudeBot and anthropic-ai; not used. digital.nls.uk (405) and manuscripts.nls.uk (403) show bot checks |
| digitalcollections.tcd.ie | CAPTCHA page |
| www.library.wales, archives.library.wales, damsssl.llgc.org.uk | 403, bot check. viewer.library.wales answered one page, not followed up |
| handrit.is, www.ria.ie | 403 |
| www.alvin-portal.org | Refused (Anubis) |
| hungaricana.hu | 403 |
| www5.kb.dk, dlib.si, patrimonium.pl, rcin.org.pl, digit.nkp.cz, corvina.hu, nyelvemlekek.oszk.hu, bc.umcs.pl, fragmenta.riksarkivet.se | No connection |
| libcatalog.ugent.be, digital.onb.ac.at, weburn.kb.se | robots.txt closes what was needed; not used |
| Worked under the browser name | isos.dias.ie, mmmonk.be, sharedcanvas.be, adore.ugent.be, donum.uliege.be, polona.pl, manuscriptorium.com, digitalesamlinger.kb.dk and jbc.bj.uj.edu.pl (home pages only) |

The mmmonk catalogue page loads its list with a token written into its script; it was not used.

## Slips

- After the first refusal at Alvin two more searches were sent, because the loop did not look at the answers.
- Most robots.txt files were read in one loop without a pause, and the first requests to some hosts followed at once.
- sharedcanvas.be has no robots.txt, but its home page carries a "noindex, noimageindex" tag, noticed after the downloads began.

## What is left

1. The insides of the 104 Belgian books, and any image of Ghent UB 308 and UB 76. The end leaves are done,
   except the lower part of the last flyleaf verso of Bruges 254 (download it again).
2. The six Irish notes: page images on ISOS, then web and DECODE searches.
3. RIA 23 P 12, 23 P 16, 23 E 25, the TCD books and the Stowe Missal: not looked at beyond the word search.
4. The 15 Polona books and the 5 Liège books before 1100.
5. Untouched: Aberdeen, Namur, Tournai, Prague, Olomouc, Brno, Kraków, Gniezno, Wrocław, Zagreb, Budapest, Copenhagen, Oslo,
   and the mmmonk books held in Leiden, Paris, the Vatican, Oxford and London.
