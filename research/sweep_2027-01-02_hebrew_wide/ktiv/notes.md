# NLI Ktiv in Chrome (2 Jan 2027)

Read at hand pace in Daniel's Chrome, with his go-ahead (2 Jan 2027). No bot check appeared. No image from Ktiv is copied here (the Schocken scan is marked "copying prohibited").

## Route

- Exact phrase: `.../hebrew-manuscripts/searchresultspage?projectName=MANUSCRIPTS#q=lsr01,contains,all;any,exact,<term>&searchType=METADATA&ftsMethod=0&searchName=regular&sort=date`.
  With `any,contains` the words match separately (248 hits for כתב סתרים, mostly Purim parodies); with `any,exact` there are 27.
- **Language facet "Cryptic script"**: 19 records. It is the same scholarly field as Friedberg's, but longer than the 12 shelfmarks of `sweep_2026-11-26_ktiv`.
- The notes of a record are in the page even when the section is folded: read `main` from "Full cataloguing data".
- There is a Full Text Search tab. Not tried yet.

## כתב סתרים, exact: 27 records, all listed

| Shelfmark | What | State |
|---|---|---|
| **Cambridge, T-S Ar.29.69 verso** | nine lines of running signs without word breaks, then "באב ללחמא" (for fever). Recto: Judaeo-Arabic conjuration | image seen in full; **lead** |
| **Cambridge, T-S Misc.24.37** | Arabic text on divine names, lines of signs on both sides | image seen in full; **lead** |
| **Cambridge, T-S NS 222.33** | Judaeo-Arabic recipe; words on both sides change to what look like enciphered Hebrew letters, one group four times | image seen in full; **lead** |
| **Jerusalem, Schocken 70047** (1581) | pharmacopoeia copied by Jacob Catalani in the house of Don Joseph Nasi; note: "after the index and at the end, passages in secret writing with its key" (Steinschneider, HU, p. 753). Oxford 2520 probably copied from it | record read; images being read |
| Amsterdam, Rosenthaliana 609, f. 127r (Esslingen Mahzor, part 2, 1290) | owner's note in secret writing | **read in the record**: Moshe son of Naftali Hertz of Hildesheim, in Hannover |
| Oxford, Opp. 261, ff. 151r-153r | responsum on martyrdom, a ל added to each word | printed 1987 (record) |
| Benayahu Z 56, ff. 10, 11v, 14r | owner's name in secret writing | read in the record: David Amar |
| Guenzburg 1086, f. 125r (1741) | method with its key | held since 21 Dec 2026 |
| Jesselson 1, ff. 41r-42r | sample alphabets | images at the NLI only |
| Frankfurt oct. 256; NLI Heb. 8° 2550 | | already `targets/` |
| T-S NS 305.83 | grid with single signs, Arabic words, a scorpion | seen; magic, not a cipher |
| NS 322.89, K5.7, Or.1080 14.13, 14.25, NS 322.97, Misc.22.218, K24.23, Misc.10.60, AS 143.155, NS J479, AS 183.70, Mosseri VI 21.3, Misc.10.90, NS 327.2f, 8.267 | | known from earlier sweeps |

The three Cambridge leads: no hit in this repository (`known.py`, `git grep`) and none in one web search on the three shelfmarks. Not yet checked: Bohak's articles, the Friedberg record of each.
Nothing was tried on them (reserved for George Lasry).

## Schocken 70047, pages seen in the Ktiv viewer (microfilm, 74 images)

- Image 11, f. 8 (after the index): nine-cell key grid at the head of the page, three Hebrew letters to a cell (aiq bekar order), and **six lines in signs made of the cell outlines with one to three dots**.
- Images 69 and 70 (same opening twice), f. 66, photographed upside down: **a whole page of the same signs, about 50 lines set in triangles**; worm holes cross many lines. On the facing page the colophon of 1581.
- Image 71: a list in cursive, not in signs.
- The record says the key is there and gives no reading. Steinschneider, *Hebräische Übersetzungen*, p. 753, not yet read: it may give one.

## More exact terms

| Term | Hits | New |
|---|---|---|
| כתב סתר | 2 | "Unknown Library", title כתב סתר, formerly B. Hirschler, London, no. 8; film F 4492; whereabouts unknown, images at the NLI only |
| בכתב סתר | 4 | **Feldman 66, f. 170r** (19th c., Yemen): colophon with "a name in secret writing, undeciphered", quoted in the record: שמי מנגמם עאי בא אומרילא כולל יצו; not digitised. **Guenzburg 732, ff. 108v-112r**: "two lines in secret writing" among charms. T-S 13J18.19 known |
| בכתב סתרים | 3 | **Frankfurt, hebr. oct. 42** (17th c.?): "the Book of Job written in secret writing, with a preface", ascribed to Maimonides (the record adds "!"); mentions a visit to Abraham Conque in Egypt (Roth and Prijs 1982). EVR ARAB II 2251 matched, but its visible notes say nothing of cipher |
| אתב"ש | 37 | nearly all Geniza alphabets and school leaves. To open: Siena State Archives 26.1, AIU I B 31, Parma 2869, NLI 3° 11140, Vienna A 68, T-S A 41.41 (colophon), T-S 12.432 |
| מפוענח | 20 | Feldman 66 again; Krupp 669 to open; the rest are poems with the word |
| פוענח | 0 | |
| צופן (not exact) | about 60 | noise: matches צפון and צפנת פענח |

## Viewed or settled later on 2 Jan 2027

- **Frankfurt UB, Ms. hebr. oct. 42** (990001378770205171; 132 images, viewed in the Ktiv viewer: ff. 1r-3v, 4v, 5r, 16r, 38v). Book of Job
  written throughout in a dotted nine-cell (aiq bekar) script, no clear text on the pages seen. The preface gives the key: the grid is drawn on f. 1v
  (aiq / bkr / glsh ...), and ff. 1v-2r explain the one, two and three dots. It says the writer found a quire in this
  script among the books of Abraham Conque in Egypt, and that the quire held all 24 books. **Key in the volume and plaintext named (Job): not an
  unread cipher.** Worth a note as a long enciphered biblical book; not a lead for solving. Ktiv marks the scan "copying prohibited".
- **Krupp 669**: "not deciphered" in the record is the scribe's illegible surname, not a cipher.
- Exact כתב חשאי: 0 hits. Exact בצופן: stemmed to other words, no cipher in the first ~16 (list truncated, not finished).
- sammlungen.ub.uni-frankfurt.de shows a browser check to scripts: use the Ktiv viewer.
- **Guenzburg 732, f. 112r** (990000696610205171, images 120-125 viewed): the "two lines in secret writing" stand under a table of letter
  permutations (atbash, albam, ... aiq bekar) and repeat the nine cells in order. They are the aiq-bekar alphabet, **not a message**.
- Exact אי"ק בכ"ר: 10 records, none a cipher (Geniza school leaves and alphabet orders: L-G Glass 11, ENA 3605.1, T-S K5.61, T-S K10.26, Manchester A and B leaves).
- Exact כתב מלאכים: 27 records, all magic. T-S K12.60 (Metatron alphabet) is published by Bohak; T-S K11.43 has three figures. No lead.
- Exact "cryptic": 25 records; "cipher": 36. Most were covered by `sweep_2026-11-26_ktiv`. New and settled: **T-S Ar.39.106** ("square patches of
  cryptic text", Baker and Polliack): viewed at Cambridge, both sides: Judaeo-Arabic accounts in gold ashrafis and silver, with sums in Hebrew numerals. Not
  a cipher. T-S A35.31: five lines of Arabic the cataloguer calls "somewhat cryptic", in clear script. Or.1080 A4.1, NS 200.55, B14.109, Mosseri IV 43
  and T-S 20.140 match, but their notes say nothing of a cipher; their images were not viewed.
- Exact "secret script": 0.

## General NLI catalogue (archives included) and the rest of the Ktiv terms

Exact-phrase counts: טרם פוענח 8, לא פוענח 17 (mostly unrelated), בכתב סתר 12, בכתב סתרים 17, מכתב בצופן 2, מכתבים בצופן 2, מכתב מוצפן 2 (books).
Ktiv, exact: חילופי אותיות 11, בחילוף אותיות 2 (grammar, name play, kabbalah; T-S NS 100.28 not opened), undeciphered 2, encrypted 2;
0 hits for אותיות משונות, כתב לא מזוהה, אלב"ם, שפת סתרים, בכתב סודי, Geheimschrift, secret script. מוצפן and כתב ראי: stemming noise in the first 36.

| Item | Result |
|---|---|
| AIU I B 31, Parma 2869, NLI 3° 11140, Vienna A 68 | record notes show no cipher; images not viewed |
| T-S A 41.41, T-S 12.432 | viewed: letter orders beside a dedication, alphabets. Not ciphers |
| Vat. ebr. 76 | flyleaf list "in secret writing" on buying the volume from Elijah Capsali, 17 Nov 1541. Richler 2008 says it is in Ulrich Fugger's own cryptic script and gives its content, so it is his known private cipher, not Hebrew. Not a lead |
| Frankfurt UB, hebr. oct. 256, ff. 54v-55r | viewed; already read and written up here (`targets/frankfurt256`, cat. 3700) |
| Mosad Harav Kook 309 (Hoshanot, Rome rite) | owner's name יהושע יוסף "also in secret writing"; the name is given in clear. Not a lead |
| NLI V 2639, Freemasons' document, c. 1940 | not digitised; the record says "probably a forgery". Already held in `hunt_2026-12-21` |
| Jabotinsky Inst. 107434, letters "in cipher" to David Raziel, 1939 | already held in `hunt_2026-12-21`: clear Hebrew with cover words |
| Jabotinsky Inst. 110360, 12 detainees at Bat Galim, 1948 (NNL_ARCHIVE_AL997009630254205171) | image 5 of 8 viewed: clear Hebrew letter with enciphered words, **most with a clear gloss written above**. Deciphered on the page, so not an open cipher. Not checked: whether every word is glossed, or whether the Delek key fits |
| Brit HaTzohar miscellany, 1939-1948 | series record only, no images at that level; its files were not gone through |
| Cochin, Thekkumbhagom Synagogue Book 130121 and Ledger 1111M-1936.2 | "Manuscript (undeciphered yet)": images at the NLI only, script unknown |
| "Unknown Library" כתב סתר (990001791680205171, formerly Hirschler, London, no. 8) | whereabouts unknown, images at the NLI only |
