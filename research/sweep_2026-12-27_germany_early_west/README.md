# Germany early west sweep (27 Dec 2026)

Run by Claude (claude-opus-5-6), one lane of the third wave: end leaves and fragments dated before 1100 in Kassel (many
from Fulda), Frankfurt, Düsseldorf (Essen, Werden), Dillingen, Marburg (Corvey) and Mainz. Looked for: invented signs,
letter strings with few vowels, vowels replaced by dots or by the next consonant, Greek letters used for Latin, numerals
used as letters. The book list comes from the Handschriftenportal (HSP).

**Result: no unread ciphertext. Two disguised lines, both readable; `candidates.json` is empty.**

## Finds (both readable, neither a lead)

- **Kassel, 2° Ms. theol. 25** (Bede on the Apocalypse, Fulda, 9th c. 1st half), f. 56v, col. 2, last two lines:
  `prbtf p(ro) scrkptprf qxk / rksblbh bppfllbtxr`, 35 letters (the abbreviated p counted once), each vowel replaced by
  the next consonant = "orate pro scriptore qui Risalah appellatur". Known: the library's description (after K. Wiedemann,
  *Manuscripta theologica: Die Handschriften in Folio*, 1994, pp. 30-31, not opened; read only in a search summary) says
  the scribe names themself in a cryptogram, probably the Fulda monk Risalah. The rest of the book was paged through for a
  second one, except ff. 2r-3v and 54v-56r, which were not fetched: none.
- **Kassel, 4° Ms. theol. 170** (commentary on Mark, 9th c., about the 2nd quarter), f. 28v, col. 2: "Qui confidunt in
  d(omi)no sicut" and three lines of Latin in Greek letters, "mons Sion non commovebitur in aeternum qui habitat in
  Hierusalem" (Ps 124:1). Not mentioned in the HSP description; `known.py`, DECODE and a web search on the shelfmark gave
  nothing. Not opened: Wiedemann's quarto volume (2015) and Bischoff, *Katalog* I.

## Doubtful

- **Kassel, 4° Ms. theol. 1**, f. 1r: a red line in capitals at the head, about ten letters, much rubbed, perhaps
  `SALVA .ILAH` or `SALVS ...`, and at the foot a rubbed line that begins `pater nos`. Pen trials beside "Summi
  tonantis unice Christe"; too short and too worn to test, not a lead.
- **Kassel, 2° Ms. poet. et roman. 6** (Servius on the Aeneid, Fulda, 9th c. 2nd half), f. 87r, blank half page after book
  V: a tiny `bus magumascumg` (14 letters, the last with a stroke), no sense found, but with ordinary vowels; most likely a
  pen trial. Above it a verse in clear, "Pulcram qui tenuit notam quondam rex fuit", and an erased line of about 25
  letters that begins with Q. The HSP record has no description of the contents. Not a lead.

## Routes

| Host | Books | What happened |
|---|---|---|
| orka.bibliothek.uni-kassel.de | Kassel | IIIF works. robots.txt allows the paths and asks for a crawl delay of 10 s. It was read only at 01:28: the end leaves had been fetched at one request per 2 s; everything after 01:35 at 10 s. At about 03:25 one large request (2,600 px wide) was answered with a bot-check page ("Making sure you're not a bot!") and status 200. That was noticed only after ten more requests, about 10 s apart (one gap was 6 s), which were answered normally. Nothing was asked of the host after that. |
| sammlungen.ub.uni-frankfurt.de | Frankfurt | IIIF works; robots.txt allows the paths (crawl delay 1 s). |
| api.digitale-sammlungen.de | Dillingen | IIIF works; no robots.txt (404). |
| archiv.ub.uni-marburg.de | Marburg Ms. 6, 38 | IIIF works; robots.txt allows the paths. |
| corvey.ub.uni-marburg.de, iiif.uni-marburg.de | Marburg Ms. 375 | The HSP links (iiif.ub.uni-marburg.de) no longer resolve. Go through the DOI to `corvey/<n>`, then `/server/api/pid/find?id=corvey/<n>` gives the id for `/server/iiif/<id>/manifest`. Images at 1500 px; the last canvases are thumbnails and answer 400. robots.txt allows the manifests; the image host has none (404). |
| digital.ulb.hhu.de | Düsseldorf | No connection (01:04, 01:16, 01:39, 02:25). |
| digi.ub.uni-heidelberg.de | Mainz | 403, stopped at the first one. |
| sammlungen.ulb.uni-muenster.de | Münster Cod. 13 | The manifest address answers with a bot check; left. |

## Books seen

At least the first and last six images of every book, ten at each end for part of the larger ones; every image of
anything with up to twelve. "12 of 272" counts images, not leaves.

- **Kassel**, 67 books and fragments, 1171 images: 2° Ms. iurid. 100[23 (6, all); 2° Ms. poet. et roman. 5 (12 of 272);
  2° Ms. poet. et roman. 6 (232, all); 2° Ms. theol. 21 (12 of 137); 2° Ms. theol. 22 (12 of 84); 2° Ms. theol. 23 (12
  of 272); 2° Ms. theol. 24 (12 of 158); 2° Ms. theol. 25 (113 of 121); 2° Ms. theol. 29 (20 of 349); 2° Ms. theol. 30
  (12 of 118); 2° Ms. theol. 31 (12 of 184); 2° Ms. theol. 32 (12 of 152); 2° Ms. theol. 44 (12 of 165); 2° Ms. theol.
  49 (20 of 314); 2° Ms. theol. 54 (20 of 175); 2° Ms. theol. 60 (22 of 331); 2° Ms. theol. 65 (12 of 313); 2° Ms.
  theol. 183 (2, all); 2° Ms. theol. 197 (3, all); 2° Ms. theol. 265 (2, all); 2° Ms. theol. 266 (4, all); 2° Ms. theol.
  267 (4, all); 2° Ms. theol. 268 (2, all); 2° Ms. theol. 271 (8, all); 2° Ms. theol. 283 (4, all); 2° Ms. theol. 284
  (5, all); 2° Ms. theol. 285 (5, all); 2° Ms. theol. 299 (2, all); 2° Ms. theol. 302 (2, all); 2° Ms. theol. 306 (4,
  all); 4° Ms. hist. 12 (12 of 102); 4° Ms. hist. 72[a-c (12 of 21); 4° Ms. theol. 1 (12 of 204); 4° Ms. theol. 2 (12 of
  109); 4° Ms. theol. 3 (12 of 189); 4° Ms. theol. 6 (111, all); 4° Ms. theol. 10 (12 of 298); 4° Ms. theol. 15 (12 of
  204); 4° Ms. theol. 24 (117 of 125); 4° Ms. theol. 25 (12 of 252); 4° Ms. theol. 26 (12 of 296); 4° Ms. theol. 29 (12
  of 153); 4° Ms. theol. 89 (20 of 270); 4° Ms. theol. 131 (7, all); 4° Ms. theol. 132 (12 of 153); 4° Ms. theol. 139
  (3, all); 4° Ms. theol. 153 (6, all); 4° Ms. theol. 160 (3, all); 4° Ms. theol. 161 (4, all); 4° Ms. theol. 162 (8,
  all); 4° Ms. theol. 163 (7, all); 4° Ms. theol. 165 (3, all); 4° Ms. theol. 166 (2, all); 4° Ms. theol. 168 (4, all);
  4° Ms. theol. 170 (65, all); 4° Ms. theol. 174 (8, all); 4° Ms. theol. 186 (2, all); 4° Ms. theol. 196 (2, all); 4°
  Ms. theol. 201 (3, all); 4° Ms. theol. 204 (12 of 49); 4° Ms. theol. 211 (12 of 28); 8° Ms. theol. 5 (12 of 176); 8°
  Ms. theol. 51 (4, all); 8° Ms. theol. 59 (12 of 18); 8° Ms. theol. 60 (8, all); 8° Ms. theol. 61 (2, all); 8° Ms.
  theol. 63 (2, all).
- **Frankfurt**, 88 books and fragments, 830 images: Fragm. lat. IX 23 (4, all); Fragm. lat. IX 31 (2, all); Fragm. lat.
  IX 42 (2, all); Fragm. lat. IX 45 (4, all); Fragm. lat. IX 48 (4, all); Fragm. lat. IX 52 (2, all); Fragm. lat. I 1
  (6, all); Fragm. lat. I 2 (20 of 27); Fragm. lat. I 3 (3, all); Fragm. lat. I 4 (2, all); Fragm. lat. I 7 (4, all);
  Fragm. lat. I 9 (6, all); Fragm. lat. I 11 (20 of 131); Fragm. lat. I 12 (2, all); Fragm. lat. I 13 (12, all); Fragm.
  lat. I 14 (4, all); Fragm. lat. I 15 (4, all); Fragm. lat. I 17 (2, all); Fragm. lat. I 20 (4, all); Fragm. lat. I 23
  (2, all); Fragm. lat. I 24 (4, all); Fragm. lat. I 27 (2, all); Fragm. lat. I 32 (20 of 33); Fragm. lat. I 33 (17,
  all); Fragm. lat. I 35 (8, all); Fragm. lat. I 36 (2, all); Fragm. lat. I 38 (2, all); Fragm. lat. I 39 (2, all);
  Fragm. lat. I 40 (3, all); Fragm. lat. I 41 (4, all); Fragm. lat. I 42 (6, all); Fragm. lat. I 43 (6, all); Fragm.
  lat. I 45 (4, all); Fragm. lat. I 46 (6, all); Fragm. lat. I 47 (2, all); Fragm. lat. I 48 (8, all); Fragm. lat. I 50
  (8, all); Fragm. lat. I 52 (2, all); Fragm. lat. I 53 (2, all); Fragm. lat. I 54 (4, all); Fragm. lat. I 55 (2, all);
  Fragm. lat. I 58 (10, all); Fragm. lat. I 65 (2, all); Fragm. lat. I 67 (4, all); Fragm. lat. I 76 (2, all); Fragm.
  lat. I 79 (2, all); Fragm. lat. I 93 (2, all); Fragm. lat. I 94 (4, all); Fragm. lat. I 98 (4, all); Fragm. lat. I 100
  (4, all); Fragm. lat. VIII 91 (12, all); Fragm. lat. VII 11 (4, all); Fragm. lat. VII 14 (2, all); Fragm. lat. VII 21
  (2, all); Fragm. lat. VII 22 (2, all); Fragm. lat. VII 34 (4, all); Fragm. lat. VII 65 (2, all); Fragm. lat. VII 76
  (4, all); Fragm. lat. VII 82 (2, all); Fragm. lat. VII 90 (3, all); Fragm. lat. VI 20 (1, all); Fragm. lat. VI 21 (14,
  all); Fragm. lat. VI 26 (2, all); Fragm. lat. VI 32 (2, all); Fragm. lat. VI 43 (2, all); Fragm. lat. VI 72 (4, all);
  Fragm. lat. VI 76 (4, all); Fragm. lat. VI 85 (1, all); Fragm. lat. VI 91 (2, all); Fragm. lat. X 38 (2, all); Fragm.
  lat. X 55 (14, all); Ms. Barth. 32 (20 of 393); Ms. Barth. 50 (20 of 642); Ms. Barth. 64 (182, all); Ms. Barth. 112
  (148, all); Ms. Barth. 118 (20 of 366); Ms. Barth. 179 (12, all); Ms. lat. oct. 127 (4, all); Ms. lat. qu. 40 (18,
  all); Ms. lat. qu. 60 (20 of 378); Ms. lat. qu. 61 (20 of 336); Ms. lat. qu. 68 (4, all); Ms. lat. qu. 70 (8, all);
  Ms. lat. qu. 71 (4, all); Ms. lat. qu. 72 (2, all); Ms. lat. qu. 73 (2, all); Ms. lat. qu. 74 (2, all); Ms. lat. qu.
  75 (2, all).
- **Dillingen**, 14 books and fragments, 53 images: XV Fragm. 1 (2, all); XV Fragm. 3 (4, all); XV Fragm. 4 (2, all); XV
  Fragm. 5 (4, all); XV Fragm. 6 (2, all); XV Fragm. 9 (2, all); XV Fragm. 10 (4, all); XV Fragm. 13 (4, all); XV Fragm.
  17 (4, all); XV Fragm. 24 (5, all); XV Fragm. 24a (5, all); XV Fragm. 26 (7, all); XV Fragm. 27 (4, all); XV Fragm. 28
  (4, all).
- **Marburg**, 5 books and fragments, 49 images: Ms. 6 (4, all); Ms. 38 (12 of 258); Ms. 375,17–18; Ms. 375,28–31;
  Leipzig, Rep. I 57a (one leaf, on the Corvey site).
- **Mainz**, 1 books and fragments, 12 images: Hs I 96 (12 of 187).

### Whole books

- Kassel 2° Ms. theol. 25 (it holds one cryptogram): plain Bede text; on f. 34v the number-of-the-beast names in Greek
  letters (Teitan, Antemos), which belong to the text; two pentagrams on f. 38r.
  Eight pages not seen: ff. 2r-3v and 54v-56r.
- Frankfurt Ms. Barth. 112 (Boethius, a school book): real Greek terms only.
- Frankfurt Ms. Barth. 64 (canon law with Old High German glosses, which elsewhere are often in cipher): plain glosses,
  one real Greek word on f. 33v.
- Kassel 4° Ms. theol. 170 (it holds the Greek-letter line): nothing more.
- Kassel 4° Ms. theol. 24 (the Kassel Glosses and conversation phrases, canon law, penitentials): glosses and Old High
  German exhortation all in clear. Eight pages not seen: ff. 3r-4v and 57v-59r.
- Kassel 4° Ms. theol. 6 (Julian of Toledo, about 800, insular hand, alphabets on the back flyleaf): omissions supplied in
  the margins with the usual d/h marks; nothing in cipher.
- Kassel 2° Ms. poet. et roman. 6 (Servius on Aeneid I-VI, a glossed school book): marginal lemmata, real Greek words, and
  Virgil quoted by first letters only (f. 87r, "Amisso fluitante .m.e.m." for "amisso fluitantem errare magistro"), which is the commentary's normal way of quoting; see also "Doubtful".

## Looked at in high resolution and excluded

- Neumes: Frankfurt Ms. Barth. 32 front leaf (Kyrie), Fragm. lat. I 48 (antiphon); Kassel 4° Ms. theol. 26 f. 144v.
- Offsets and show-through: Frankfurt Ms. lat. qu. 71 f. 2v, Fragm. lat. I 33, Fragm. lat. I 35 f. 2v; Kassel 2° Ms.
  theol. 21 ff. 1r, 1v, 64v.
- Pen trials, alphabets, school scribbles: Frankfurt Fragm. lat. I 52, I 100; Kassel 2° Ms. theol. 25 f. 1r and
  ff. 18r-19v (late medieval German cursive, upside down), 2° Ms. theol. 32 f. 72, 2° Ms. theol. 65, 2° Ms. theol. 306,
  4° Ms. theol. 6 back flyleaf, 4° Ms. theol. 211 ff. 11v-12r (16th-17th c.).
- Plain notes and glosses: Frankfurt Fragm. lat. I 9; Ms. Barth. 64 margins (Old High German and Latin, not in cipher);
  Kassel 4° Ms. theol. 24 f. 1r (shadow table), 2° Ms. poet. et roman. 5 f. 131v (zodiac verses).

## Left over

- **Kassel**: the host now shows a bot check to large requests. Further work there needs a person at the browser or a word
  with the library. First of all the pages missed in two books paged through: 2° Ms. theol. 25 ff. 2r-3v, 54v-56r (just
  before the cryptogram) and 4° Ms. theol. 24 ff. 3r-4v, 57v-59r.
- **Düsseldorf**, 15 books: B 3, B 4, B 8, B 79, B 80, B 81, B 113, C 91, D 1, D 2, D 3, E 1, E 2, E 3, F 1. Try again when
  the server answers; read its robots.txt first.
- **Mainz**: Hs I 371, I 385 and most of Hs I 96 (Heidelberg server, 403); Hs II 3 and II 12 have no manifest in the HSP.
- **Münster Cod. 13**: needs a person at the browser.
- The inner leaves of every Kassel and Frankfurt book not under "Whole books". Glosses and marginal notes there are unseen.
