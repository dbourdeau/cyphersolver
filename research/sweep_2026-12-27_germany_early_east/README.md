# Germany, early manuscripts, eastern half and Nuremberg sweep (27 Dec 2026)

End leaves and fragments dated before 1100 with a digital copy in the Handschriftenportal: Leipzig, Dresden, Halle,
Rostock, Weimar, Nuremberg, Hannover, Bremen, Stralsund, Freiberg (148 books or fragments). Question: is there
ciphertext that nobody has read?

**Result: no find.** `candidates.json` is empty. Only 35 of the 148 could be seen; the Leipzig and Hannover
servers did not answer from this network, so this lane is mostly still open.

## Routes

- List: `scripts/list.py` (Handschriftenportal search API, dates 400-1100, digitised). Images: IIIF manifests, 700 px wide.
- `scripts/iends.py`: first and last 6 images. These are often boards and modern paper, so `scripts/east.py fetch 6 13`
  adds images 6-12 from each end; `east.py whole` takes a whole book; `east.py sheet` makes the contact sheets.
- Handschriftenportal descriptions (`scripts/tei.py`, all 148 records, word search): no mention of secret writing, runes,
  pen trials, alphabets or colophons. The only hits are the known Old High German and Old Saxon glosses in Dresden A 199,
  Dc 159 and A 118. The records are short, so this proves little.
- Handschriftenportal full-text search over all objects to 1100 (`scripts/hsp_terms.py`): Geheimschrift 24, Geheimschriften 11,
  bfk-Geheimschrift 8, Kryptogramm 3, Runen 13. None is in this lane's cities; nearly all are Munich, with some in
  Bamberg, Würzburg, Wolfenbüttel, Stuttgart, Fulda, Kassel, Berlin and Bonn.

## Books seen

"Ends 6" = the first and last 6 images, "ends 13" = about the first and last 13. Leaf counts are the catalogue's.

| Library | Shelfmark, content | Leaves | Seen |
|---|---|---|---|
| Dresden SLUB | A 129, Gospel lessons | 189 | ends 13 |
| Dresden SLUB | A 145b, Codex Boernerianus | 111 | ends 13, and pp. 2-4 |
| Dresden SLUB | A 199, Arator | 37 | whole |
| Dresden SLUB | A 140, Greek leaves | 2 | whole |
| Dresden SLUB | Dc 159, Avitus | 72 | whole |
| Dresden SLUB | A 118, pastedowns, Virgil | 2 | ends 13 |
| Dresden SLUB | A 101, Greek synaxarion | 23 | ends 13 |
| Dresden SLUB | A 63, Gospels | 137 | ends 13 |
| Dresden SLUB | R 52 s, R 52 z, fragments | 3, 1 | whole |
| Halle ULB | Qu. Cod. 74, 118, 188, 83, 79, 76 | 417, 208, 202, 192, 188, 329 | ends 13 |
| Halle ULB | Qu. Cod. 216, homiliary | 121 | whole |
| Halle ULB | Qu. Cod. 127, Friboli on Matthew | 69 | whole |
| Halle ULB | Yg 2° 21, Horace | 66 | whole |
| Halle ULB | Qu. Fragm. 5 | 1 | whole |
| Bremen SuUB | msc 0046, Easter letters, computus | 54 | whole |
| Bremen SuUB | msc 0036, Paulus Diaconus, Sedulius Scotus | 62 | whole |
| Nuremberg StB | Cent. IV 4; Cent. V App. 43b, Gospels | 234, 199 | ends 13 |
| Nuremberg StB | Cent. V App. 96, Lex Salica | 39 | whole |
| Weimar | Fol 1, Gospels | 53 | ends 13 |
| Weimar | Fol 439a (15), Priscian fragment | 4 | ends 6 |
| Rostock UB | Fragm. theol. 133, 142, 78, 116 | 1, 2, 2, 2 | whole |
| Rostock UB | Fragm. theol. 29 | 8 | 12 of 17 images |
| Stralsund | A 8° 405, binding waste | 2 | whole |
| Leipzig UB | Fragm. hebr. 5 (through the National Library of Israel) | - | 12 of about 36 images |
| Leipzig UB | Rep. I 57a (through Marburg) | - | 6 images |

Whole books were chosen for these reasons: Nuremberg App. 96 (law book with added prayers), Bremen 0046 (computus),
Dresden Dc 159 and A 199 and Halle Yg 2° 21 (glossed school books), Bremen 0036 (Sedulius Scotus), Halle 216 (pen trials), Halle 127 (pen trials on the pastedowns).

The other two places (the brief allows ten whole books) were not used. What remains on hosts that allow it is Gospel
books (Halle 83, 188, Nuremberg Cent. IV 4, App. 43b, Weimar Fol 1), a Martinellus (Halle 79), Jerome (74),
Cassiodorus (76) and Smaragdus (118); their end leaves show nothing that would justify paging them.

## Looked at closely and excluded

All of these are ordinary writing.

- Dresden A 199 f. 36v: verb exercise (domo, crepo, frico, mico, seco, sono, tono, veto, plico).
- Dresden Dc 159: f. 13r margin, mirror-image offset of glosses from the facing page; f. 15v "aro", f. 22v "Aabcd",
  f. 45v "abc", f. 62v loose letters, pen trials; ff. 35r, 36r, zigzag stylus scratches.
- Dresden A 199 f. 33r: very dark page, plain Arator with a Latin line above.
- Dresden A 118 f. 95v: plain Latin.
- Halle 79 f. 183v: colophon of Adalbaldus.
- Halle 127 pastedowns: title, neumed verse, ABC, a name in stretched charter script. Ff. 28v, 36v: plain Latin in a hand with very long strokes.
- Halle 216 ff. Ir, 122r-v: ABC and a name with "clericus capuanus".
- Halle 216, margins throughout: source marks (AUG, GG, BED), corrections, incipits of antiphons ("Ego clamavi"), all plain.
  F. 118v foot: "Cuius sit scripta manus eius sit benedicta", the usual scribe's verse; a second note beside it is erased
  and not legible on the scan, with no sign of anything but ordinary letters.
- Halle 127 f. 46r foot: a faint pen trial, a few ordinary letters, partly rubbed and not fully read.
- Halle 76 f. 1v: plain Latin.
- Halle Yg 2° 21: f. 66v, a garbled Greek word (ογκωδέστατος); the margin signs are tie marks to the glosses.
- Bremen 0036 f. 1r: donation note of Erkanbert.
- Bremen 0036, margins: a later reader's notes ("Nota bene", "Regula", "Largimentum").
- Nuremberg App. 43b f. 199v: relic list with erased words.

## robots.txt

Read at 01:30-01:33 on 27 Dec 2026, on the coordinator's instruction, **after** most of this sweep had been downloaded.
Wildcards were matched with `scripts/robots.py`; Python's own `robotparser` ignores them and passes Rostock by mistake.

| Host | Answer | Consequence |
|---|---|---|
| digital.slub-dresden.de (Dresden, 10 books) | robots.txt refuses ClaudeBot, read 27 Dec 2026 (by the coordinator) | no further harvest, ask SLUB. All fetching stopped at 01:29. Seen before that: end leaves of the ten books, and Dc 159 and A 199 whole. About 30 more pages of A 145b had been downloaded and were left unviewed |
| rosdok.uni-rostock.de (Rostock, 7 items) | `Disallow: /api*` for everyone, which covers manifests and images | no further harvest, ask the library. Five fragments had been seen before this was read; Mss. philol. 27 and Fragm. theol. 143 not seen |
| iiif.nli.org.il (Leipzig Fragm. hebr. 5) | robots.txt itself answers 403 | no further requests; 12 images had been seen |
| iiif.ub.uni-leipzig.de, digitale-sammlungen.gwlb.de, iiif.ub.uni-marburg.de | no answer | not known; read it before any fetch |
| dlib.gnm.de, online-service.nuernberg.de, iiif.uni-marburg.de | no robots.txt | no rule |
| brema.suub.uni-bremen.de, opendata.uni-halle.de, corvey.ub.uni-marburg.de | manifest and image paths allowed | Bremen and Halle finished after the check |
| haab-digital.klassik-stiftung.de, www.digitale-bibliothek-mv.de | allowed, `Crawl-delay: 10` | fetched earlier at one request per 2 s, which is faster than they ask; use 10 s |
| handschriftenportal.de, fragmentarium.ms | allowed for the paths used | |

`scripts/east.py` now refuses the Dresden, Rostock and NLI hosts. `scripts/iends.py` has no such check.

## Hosts

| Host | State |
|---|---|
| iiif.ub.uni-leipzig.de | connection times out (tried 00:32-00:53). 95 Leipzig items and 2 Freiberg items not seen. Left to the coordinator |
| digitale-sammlungen.gwlb.de (Hannover) | connection times out. 5 books not seen. Left to the coordinator |
| dlib.gnm.de (Nuremberg, Germanisches Nationalmuseum) | answers, but the image script fails with a PHP error (`imagecreatefromjpeg` undefined). 7 of its books not seen. Left to the coordinator |
| images.iiif.slub-dresden.de | one 403, "scales in excess of 100% are not allowed": my request was wider than the scan. Resumed with the coordinator's agreement, then stopped for good because of robots.txt |
| www.slub-dresden.de | 403 to a single test request; not used again |
| rosdok.uni-rostock.de | two manifests answer 500 (ppn847772039, ppn1840452005); the web pages sit behind a bot check (`pow-challenge`), not passed |
| brema.suub.uni-bremen.de | manifest of msb 0052 answers 404 (tried twice) |
| fragmentarium.ms | answers; lists 269 Leipzig fragments, 20 of them in this lane, but the images sit on the Leipzig server |

## Left over

113 of 148 not seen: Leipzig 95, Nuremberg 8 (7 at the Germanisches Nationalmuseum; Hs 110477b/46 has no digital link),
Hannover 5, Freiberg 2, Rostock 2 (Mss. philol. 27, Sallust; Fragm. theol. 143; robots.txt refuses), Bremen 1 (msb 0052, Aldhelm).
The books with "ends" above have not been paged inside.

Look first at, once the servers answer:

- Leipzig Ms 1254 and Rep. I 24 (medicine), Rep. I 74, Ms 774 (computus), Fragment 109 (computus), Rep. I 4 (Martianus),
  Rep. I 36b (Servius), Rep. I 37 (Terence), Rep. I 93 (Regino), Ms 1465 (Manilius), Rep. I 72 (Aethicus, invented alphabet
  expected), Rep. I 10a (Lucan), Rep. I 6 (Horace), Rep. I 53.
- Nuremberg GNM Hs 3942 (Ps.-Beda) and Hs 42517 (glossary).
- Bremen msb 0052 (Aldhelm, St Gall).
- Dresden A 145b inside (Irish scribe, marginal notes), only with SLUB's permission or from the printed facsimile.
