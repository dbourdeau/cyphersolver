# Samaritan sweep (31 Dec 2026)

Aim: hidden Samaritan texts that nobody has read. The main form is the *tashqil*: letters of a Pentateuch column set
apart so that they read downwards as a scribe's note. Work by Claude Code.

## Result

- **No tashqil was read here for the first time.** One hidden text is unread in print and has a row in
  `candidates.json`: St Petersburg, Firkovich collection, Samaritan roll no. 17.
- August von Gall (*Der hebräische Pentateuch der Samaritaner*, 1914-18) gives a transcription for nearly every
  tashqil he describes. What is missing is missing because the parchment is rotten, faded or cut, not because a cipher
  resists.
- No Samaritan letter-substitution cipher was found in the printed literature reached.
- **The modern catalogue that decides prior art is blocked to us** (Halle, `samaritana.theologie.uni-halle.de`). Every
  "unread" below means "unread in von Gall", not "unread today".

## Tashqil by manuscript

Source: von Gall's introduction, read whole in OCR (archive.org `derhebrischepent01gall`; the German is legible, the
Hebrew is garbled, so the wording of the tashqils was not checked). AH / AD.

| Manuscript (von Gall's letter) | Date | Tashqil | What is left |
|---|---|---|---|
| Nablus, Abisha scroll | claims year 13 of the entry into Canaan | read; a disputed word is guessed in the literature | needs photographs; edition by Pérez Castro not reached |
| Roll owned by Gaster, no. 801 (Λ1) | 544 / 1149 | read | - |
| Roll Φ, offered in London in 1907 | 562 / 1166 | read | - |
| Paris, BnF Samaritain 3 (D10) | 577 / 1181 | read in part; the note stops short | rest of the note, f. 244 ff. |
| St Petersburg roll 13 (von Gall 13) | 599 / 1202 | read with gaps | damaged places |
| St Petersburg triglot leaves, no. 178 (s) | 601 / 1204 | a plain note, read | - |
| St Petersburg roll 10 (θ3, 83 in the OCR) | 605 / 1208 | read; the patron's father's name is broken | one name |
| Cambridge Add. 713 | before 610 / 1213 | read | - |
| Cambridge Add. 714 | 616 / 1219 | read | - |
| Vatican, Barb. or. 1 | 624 / 1226 | none by the old hand; short name in the modern leaves ff. 166-167, read | - |
| New York, NYPL (Abraham ha-Nasi) | 629 / 1232 | read | - |
| Oxford, Bodleian Pocock 5 | 721 / 1321 | read | - |
| London, BL (V, bought 1902) | 740 / 1339 | read | - |
| Oxford, Bodleian (Y3) | 741 / 1340 | read | - |
| Leipzig (A) | c. 1345, by its sister copies | read in part; broken off at the end | end of the note, f. 155 ff. |
| Paris, BnF Samaritain 2 (B) | 746 / 1345 | read | - |
| Leiden (G) | 751 / 1350 | read | - |
| St Petersburg roll 11 (θ) | c. 1350, by the scribe's name | read in part: Ab-Nephuscha b. Ismaʿel; date lost | columns 7-8 |
| London, BL Add. 22369 (P) | 761 / 1359 | read | - |
| Watson's codex (M) | "35" | read; the number is a puzzle | von Gall and others take 735 / 1334 |
| **St Petersburg roll 17 (ξ)** | unknown | **unread**: "nothing can be made out" from Gen. 49:22 to Ex. 2:3 | end of column 2 |
| St Petersburg roll 18 (ο) | unknown | mostly read: written for the synagogue of Damascus | lost end of the column |
| St Petersburg roll 27 (ψ) | unknown | scraps in five fragments; an uncle "Levi(?) b. Tabia" | nearly all, Deut. 2-10 |
| St Petersburg codex 1 (a) | unknown | scraps from f. 4 on; no name | nearly all |
| Oxford fragment (Y8) | unknown | scraps, Lev. 21 | date |
| Cambridge Add. 1846 | 12th c. | none found, see below | - |

- The many codices after 1400 are read in full, except the old leaf at Deut. 11:2 in the codex von Gall calls O (small, 10 x 8
  cm): scraps, no date.
- No tashqil in Deuteronomy, by von Gall: Paris Samaritain 1, and W, Z, D1, D9.
- Not examined by von Gall: Ambrosiana (K) and Vat. sam. (L).
- Fixed notes that many copies share (Ex. 14:19; Ex. 31:12, "blessed is he who keeps the holy Sabbath"; Lev. 7:11, "half of the
  Law"; Lev. 27:11; Num. 6:10; Num. 10:10; Deut. 32:49) are all read, von Gall p. LXVII.

**An unexplained word, not a cipher.** The tashqil of a codex of AH 901 / 1495 (Gottheil, *JBL* 25, 1906) twice has `נדם` in
its date formula. Gottheil could not explain it and thought of gematria. Tried by script (`scripts/ndm.py`): atbash, albam,
reversal, all 21 shifts and the value (94). None gives an answer. One web search found no explanation.

## Images seen

| Manuscript | Seen | Result |
|---|---|---|
| Cambridge Add. 1846 (`images.lib.cam.ac.uk`) | @@CAM@@ | No tashqil. Plain ownership notes after Genesis, Exodus and Numbers, the first two already described on the library's page |
| Vatican, Barb. or. 1 (`digi.vatlib.it`, 586 pages) | 32 pages | No tashqil in any of the three columns on those pages. The rest was not looked at |
| Vatican, Vat. sam. 2 (282 pages, Targum) | 14 pages, with the last ones | No tashqil. A plain note in a narrow column at the end (image 280), not transcribed |
| Gottheil's article (archive.org) | pp. 31-45 | All its tashqils are read |

- The Cambridge pages were looked at on contact sheets about 230 pixels a page. A column opened for a tashqil shows at that
  size; single letters marked with a dot would not.
- A University of Pretoria guide (seen as a search snippet) puts the Exodus 16 tashqil of Abraham ha-Nasi in Add. 1846. It
  belongs to the New York codex.

## Ciphers proper

Searched for number alphabets and letter substitution on amulets: two web searches, and the texts of Gaster's *Studies and Texts* II-III,
Cowley's *Samaritan Liturgy*, Nutt, Barton and the Leipzig Islamic catalogue. Nothing was found; Barton's "cipher" is the
Abisha tashqil. Gaster's essay on Samaritan amulets (*PSBA* 1915-17) was not reached, so this is an incomplete check. Cambridge Add. 1899,
fragment 6 (a specimen of secret writing) is already in `research/sweep_2026-11-15_wave15_arabic2/`.

## Blocked

- Not allowed by our network: Halle Samaritan database, Qalamos and Leipzig (same records), Manchester (Rylands), Biblissima,
  `library.up.ac.za`.
- Closed with 403: Cambridge Digital Library pages, Gallica, `iiif.archive.org` (so von Gall's Hebrew could not be checked
  on the page), New York Public Library.
- Not digitised where we looked: Cambridge Add. 713 and 714, Vat. sam. 1. No Gallica address was found for the Paris Samaritan manuscripts.
- Archive.org has the Rylands catalogue for lending only. Harkavy's catalogue of the St Petersburg Samaritan manuscripts was not found there.
- Burkhardt, Schorch and Boichun, "The Tashqil" (*Samaritans Through the Ages*, 2024, pp. 297-353): paywalled; abstract only.

## What is left

1. Look up the seven incomplete St Petersburg pieces (rolls 10, 11, 13, 17, 18, 27 and codex 1) in the Halle database, from a
   machine that can reach it. This comes before any order of photographs.
2. If roll 17 is still unread there, ask the National Library of Russia for an ultraviolet or infrared photograph of column 2.
   Von Gall quotes the shelfmark as Φ I 4. The water damage makes an ordinary photograph of little use: he had already
   enlarged one.
3. From here: the other pages of Barb. or. 1 and Vat. sam. 2, slow (one page every ten seconds) and unlikely to give anything, since
   von Gall reports no tashqil by the old hand in the first.
