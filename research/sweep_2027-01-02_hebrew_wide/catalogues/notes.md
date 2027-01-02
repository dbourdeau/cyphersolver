# Catalogue-text lane, working notes (2 Jan 2027)

By Claude Code. Downloads are outside the repository. Each row: source, route, terms, result.

## Sources done

| Source | Route | Terms / method | Result |
|---|---|---|---|
| Richler, *Hebrew Manuscripts in the Vatican Library* (2008), full text | Wayback copy of `nli.org.il/media/26037/vaticanhebmss.pdf` (3.67 MB). **Read with PyMuPDF: pdftotext loses the Hebrew** | English and Hebrew cipher terms; then every Hebrew quotation (13,246 runs, 312,000 letters, colophons included) tried in atbash, albam, atbah, neighbour pairs and two shifts | No Hebrew-script cipher. Ulrich Fugger's Latin purchase notes are in his private cipher in several Vat. ebr. volumes; the catalogue says Cassuto deciphered them. Vat. ebr. f. 90r "commentary on the Hebrew alphabet employing the cryptograph ayak-bakhar": edited by Idel, *Alei Sefer* 8-10 |
| Control of that scan | Gordin 2026 (below) | same script | finds all 4 atbash passages he prints |
| Scholem and Joel, *Kabbalistic Manuscripts* (Jerusalem 1930) | archive.org text, 367,000 Hebrew letters | same terms and scan | No cipher. One letter in an Italian kabbalistic volume (entry before MS 8° 116/88) **offers** to write in atbash "with a dot over each changed letter"; the catalogue quotes no such text. Atbash, atbah elsewhere as kabbalistic themes |
| De Rossi, Parma, 3 vols 1803; Steinschneider, Berlin 1878, Leiden 1858, *Vorlesungen* 1897, Munich 1895; Peyron, Turin 1880; Bernheimer, Livorno 1914; Krafft and Deutsch, Vienna 1847; Goldenthal, Vienna 1851; Hirschfeld, Montefiore 1904; Landauer, Strasbourg 1881; Breslau Stadtbibliothek 1903; Katsh 1957; Girton 1915; Wolf, *Bibliotheca Hebraea* IV; Sotheby 1930 | archive.org OCR (no Hebrew letters in it) | Geheimschrift, chiffr-, kryptogr-, cifr-, cipher, atbasch, characteres ignoti, unknown script ... | Nothing. "Chiffre" is always an abbreviated name or a monogram, "ciphers" are numerals |
| Gordin, "Hints and ciphers, games and riddles: how copyists gave their names" (Festschrift S. Iakerson, Jerusalem 2026, pp. 387-393, in Hebrew) | Zenodo 10.5281/zenodo.21702834, CC BY | read whole | **The survey of the subject.** Every cipher he lists is read, see below |
| Beit-Arié, *Hebrew Codicology* (Hebrew 2021 and English) | Hamburg repository records 9697 and 9349, CC BY (robots.txt asks 10 s and bars `/api`; three `/api` calls were made before that was seen) | terms and scan | Only the 1016 atbash dedication of Nissi b. Aharon (known). "Cryptic colophon" of 1358, Bodleian MS Canonici Or. 33: number riddles for Abraham b. Nathan, solved in the catalogue |

### Ciphers in Gordin 2026, all read in print
- St Petersburg, NLR Евр.-Араб. I 3911 f. 381v (Cairo 1249): whole sentence in atbash, Amatsyahu Yosef b. ha-Nasi Shelomo, head of the exile. **This is the first row of `sweep_2026-12-31_geniza_text`** (NLI 990000854790205171, 647 AH): that row now has a shelfmark, a folio and a published reading, independent of ours.
- St Petersburg, IOM B 191 f. 192v (Constantinople 1392), Eliyahu b. Mikhael, atbash. BL Or. 2451 f. 286r (Qom 1483), Shemuel, atbash. BL Or. 2381 f. 141v (Amran 1532), Moshe b. R. Yitshak ha-Levi, first word in ahas-beta, the rest atbash.
- Amsterdam, Rosenthaliana 609 (Esslingen Mahzor), later owner's note in the **masonic (pigpen) cipher**, two lines, with its key beside it: Moshe b. Naftali Hirts of Hildesheim; read by E. Schrijver, *Studia Rosenthaliana* 21 (1987) 185-197.
- Initials only, not expanded by him: Florence, Laur. Plut. III.10 f. 96v, "יבמ"ס" for a name (14th c.). Four letters; not a target.
- Bodleian MS Mich. 549 f. 108v, riddle for the scribe's name, tentatively "Yeshua"; Leipzig B.H. 16 f. 14v, reversed letter values, Yosef b. Saadya. Riddles, not ciphers.

### Other literature
- **Lang, Zotov and Piorko, "Sources of Alchemical Cryptography" (HistoCrypt 2024)**, sarahalang.com PDF, read for every mention of Hebrew. Its German items were taken in on 22-23 Nov 2026, but **six Hebrew-letter items were not**: Darmstadt HStAD D 4 Nr. 75/9 and 76/6, D 48 Nr. 585/1 ("cipher alphabet, text passages in Greek and Hebrew", c. 1730, Rosicrucian papers of Prince Christian), ULB Darmstadt Ms 2625, Gotha Chart. A 1014, Weimar HAAB Q 454.4 and Q 458.3-6. They are the best leads of this lane. Kassel 2° Ms. chem. 19 (words in Greek or Hebrew letters) is lead 859, mostly read in 1961. Mellon MS 34 at Yale ("Hebrew Tabula Smaragdina side by side with different symbols") is probably the "Chaldean" tablet in Yale's record, not a cipher; page returned 202, not opened.
- Arcinsys Hessen, neutral User-Agent, 7 searches: confirms 75/9 (no digital copy shown) and 76/6 (digitised). "hebräischen Buchstaben" 8 and "hebräische Schriftzeichen" 9 rows: no cipher. "hebräische Geheimschrift", "jüdisch Geheimschrift", "hebräisch Chiffre": 0.
- Bohak 2013 (*Karaite Archives* 1): Jerusalem, NLI Heb. 8° 3652, a modern magic book, has its "dirty" words in a next-letter shift, solved by Bohak in the article.
- Belea 2024, thesis on *Shimmush Torah* (667 pages): atbash and albam only as the source of divine names; six unexplained names in the Turim are magic names.
- Scholem 1930, note on a Lurianic volume (the entry before Heb. 8° 1160): "Togmi" = Efrayim in atbash, solved in the source.
- Zvi Mark on *Megillat Setarim*: see candidates.json. Books not opened; quotations are from the Kotzk blog.
- OpenAlex, about 40 Boolean searches in six languages: nothing else. Two Russian searches with a wildcard failed (HTTP 400).

### Darmstadt D 4 Nr. 76/6: what we saw (views 11 and 13 only, DDB image server)
- View 11, left page, leaf on its side: a nine-box letter grid and below it two lines of eight and nine angular signs, each with one to three dots beneath. It looks like pointed Hebrew at first sight; the grid shows it is a pigpen cipher for Latin letters. Not read, as the brief asks.
- View 11 also has a second dotted alphabet with its key and one enciphered line under it, and two more grids on the right page, one of them signed with a woman's name.
- View 11, right page: a **sham bill of 20 July 1632** with the note "Ist ein verborgen sentenz von 11 teutschen worten". Not Hebrew, but a real hidden text; last entry of candidates.json.
- View 13, lower edge: a slip under the number cipher with about ten square, pointed, Hebrew-looking signs; most of it is covered. The strip at the top gives dots and dashes for a, e, i, o, u, h.
- `targets/butzbach1641` covers only the number cipher on view 13.

## Open data
| Source | Result |
|---|---|
| Wikimedia Commons, 4 searches; GitHub; Zenodo catalogue search | nothing; no public dump of the Ktiv catalogue |
| Braginsky Collection, all 126 item pages in its sitemaps | see the last section |
| OPenn Judaica TEI (Penn CAJS/Halper, LJS, Penn Museum, Rylands Gaster, British Library, Zucker ketubbot), 1,749 records | see the last section |
| Library of Congress manuscripts API, 6 searches | nothing relevant (102, 5, 71, 0, 7, 0 hits; the first 25 of each looked at) |
| archive.org full-text search (beta) | **weak**: many queries answer HTTP 400, and zero counts for common pairs are not reliable. "hebrew cipher" near 4: 158, "hebrew cryptogram" near 5: 19, "hebrew cryptographic" near 5: 44; all textbooks, atbash in Jeremiah, or Voynich. Mathias Bush's "Hebrew cryptogram" (Philadelphia 1765) is a signature mark |
| Web searches, about 30, in English, Hebrew, German, Italian, Russian (auction houses, blogs, pinkasim, Sabbatean and Dönmeh, Yiddish, Christian Hebraists) | no unread Hebrew cipher named. Wellcome MS.757 (ours) and the Nimorad colophon (known) come up |

Out of scope: **Greek**, not Hebrew. Phillipps sale, Sotheby's, 29 Nov 1966: a menologion for November, with a note of a monk Theophanes, then "five lines written apparently in cipher". Seen only in search snippets; lot number and buyer not found; `known.py "Theophanes"` no hits.

Not reached: Sassoon *Ohel Dawid*, Weisz (Kaufmann), Schwarz (Vienna 1925), Halberstam, Richler Parma 2001 (no open text found); Breslau 1965, Leiden 1977, *Ohel Hayim* (lending only); hebrewbooks.org (search is a form, not tried); Princeton, Hamburg, Heidelberg, Europeana (not tried).

## Needs Chrome or a person
| What | Where |
|---|---|
| D 4 Nr. 76/6: the other 66 views, for more pigpen and Hebrew-looking pieces | Deutsche Digitale Bibliothek / Archivportal-D item of D 4 Nr. 76/6 (Anubis bot check on both portals, so the item id was not found; the image server itself, `iiif.deutsche-digitale-bibliothek.de`, answers scripts once an image id is known). Arcinsys record `https://arcinsys.hessen.de/arcinsys/detailAction?detailid=v5549727`; its image host `digitalisate-he.arcinsys.de` bars robots and was not used. Brice Dudout has all 68 views |
| Gotha Chart. A 1014 | `https://dhb.thulb.uni-jena.de` (bot check); search "Chart. A 1014" |
| SfarData: 0C471, 0C515; search for "atbash", "cipher" in scribe names | `https://sfardata.nli.org.il/#/manuscript/0C471` (403) |
| Ktiv: Heb. 8° 116 ff. 46-48; Евр.-Араб. I 3911 f. 381v | `https://www.nli.org.il/en/discover/manuscripts/hebrew-manuscripts` (Cloudflare) |
| e-codices, query "cipher", "atbash", "Geheimschrift" | `https://www.e-codices.unifr.ch/en/search/all?sQueryString=cipher` (503) |
| Cambridge Digital Library, Hebrew collection | `https://cudl.lib.cam.ac.uk/collections/hebrew` (403) |
| Yale Mellon MS 34 | `https://collections.library.yale.edu/catalog/2037880` (202, challenge) |
| Google Books: "Hebrew cipher", "כתב סתרים" | API quota 429 |
| Center for Jewish History, Compact Memory, HathiTrust full text, DPLA, JTS | search pages barred by robots.txt: search.cjh.org, sammlungen.ub.uni-frankfurt.de/cm, babel.hathitrust.org, dp.la |

## Last section: the two harvests
- **OPenn**: all 1,749 Judaica TEI records fetched (654 Penn, 716 British Library, 249 Zucker ketubbot, Rylands, others) and searched for cipher words in English and Hebrew, page labels included; every Hebrew run (4,159) tried in the six letter swaps. **No cipher.** Only: BL Add. 27141, amulets with parts "in the angelic alphabet" (ff. 41v, 44v); magic signs in Rylands Gaster 444 and 1090; Halper 453 in mirror writing (known); "shorthand" in Halper 62, sermon notes, meaning abbreviations. Images not opened.
- **Braginsky**: all 126 pages read by script for the English words: no cipher.
- archive.org full-text search, second round: 11 queries never answered (HTTP 400), among them "Atbasch Handschrift", "hebrew letters cipher", "frankist cipher", "אתב״ש סופר". The rest gave only print and fiction.
- D 4 Nr. 76/6, Cambridge Digital Library, e-codices, SfarData and Gotha were taken over in Chrome by the coordinator on 2 Jan 2027; see `darmstadt_76-6_frames.md`. The rows for them above are as they stood before that.
