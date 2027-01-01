# Samaritan sweep (31 Dec 2026)

Aim: hidden Samaritan texts that nobody has read. The main form is the *tashqil*: letters of a Pentateuch column set
apart so that they read downwards as a scribe's note. Work by Claude Code.

## Result

- **No tashqil was read here for the first time.** One hidden text is unread in print and has a row in
  `candidates.json`: St Petersburg, Firkovich collection, Samaritan roll no. 17.
- August von Gall (*Der hebräische Pentateuch der Samaritaner*, 1914-18) gives a transcription for nearly every
  tashqil he describes. What is missing is missing because the parchment is rotten, faded or cut, not because a cipher
  resists.
- No Samaritan letter-substitution cipher was found in the printed literature reached. One amulet of Gaster's has rows of letters that we
  could not explain (see "Ciphers proper").
- **The modern catalogue that decides prior art could not be opened** (Halle, `samaritana.theologie.uni-halle.de`). Every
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
| St Petersburg roll 10 (θ³) | 605 / 1208 | read; the patron's father's name is broken | one name |
| Cambridge Add. 713 | before 610 / 1213 | read | - |
| Cambridge Add. 714 | 616 / 1219 | read | - |
| Vatican, Barb. or. 1 | 624 / 1226 | none by the old hand: the date is in plain notes, ff. 124r and 218r; short name in the modern leaves ff. 166-167, read | - |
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
- Not examined by von Gall: Ambrosiana (K) and Vat. sam. (L). He does not describe Vat. sam. 2, so he gives no folios for it.
- Fixed notes that many copies share (Ex. 14:19; Ex. 31:12, "blessed is he who keeps the holy Sabbath"; Lev. 7:11, "half of the
  Law"; Lev. 27:11; Num. 6:10; Num. 10:10; Deut. 32:49) are all read, von Gall p. LXVII.

**An unexplained word, not a cipher.** The tashqil of a codex of AH 901 / 1495 (Gottheil, *JBL* 25, 1906) twice has `נדם` in
its date formula. Gottheil could not explain it and thought of gematria. Tried by script (`scripts/ndm.py`): atbash, albam,
reversal, all 21 shifts and the value (94). None gives an answer. One web search found no explanation.

## Images seen

| Manuscript | Seen | Result |
|---|---|---|
| Cambridge Add. 1846 (`images.lib.cam.ac.uk`) | the whole codex, images 3-457 | No tashqil. Plain notes after Genesis, Exodus, Leviticus and Numbers; the first two are already described on the library's page |
| Vatican, Barb. or. 1 (`digi.vatlib.it`, 586 pages) | the whole book | No tashqil. The date is written out in plain lines below the text columns: ff. 124r and 218r (old hand, 624 / 1226) and f. 264v (Jacob b. Joseph, 887 / 1482). F. 123v is a plain deed of sale (858 / 1454), and f. 124r has plain sale notes in the margins. All but the margins of f. 124r, not checked against him, are printed by von Gall, pp. XV-XVII |
| Vatican, Vat. sam. 2 (282 images, Targum) | the whole book | No tashqil. The gaps in the columns are the Song of the Sea, the tribe list and the desert stations of Numbers 33, laid out as usual. The whole scribe's note stands in a narrow column at the end, see below |
| Gottheil's article (archive.org) | pp. 31-45 | All its tashqils are read |

- **The note of Vat. sam. 2, read from the image.** It is plain writing with most words cut short (`העבד הע׳ הצ׳ המס׳`), not a cipher. The
  scribe is Joseph b. Zedaqa b. Jo[seph], a priest, in Damascus. He wrote it for an Abraham, of the family Matar (`דמבני מטר`). The date is
  "the year twenty and nine hundred of the rule of Ishmael", 10 Elul: AH 920 / 1514. The long run of cut-off words is the usual list of
  honours; those were not expanded one by one. **Check:** Nutt (*Sketch of Samaritan History*, 1874, p. 112) gives 1514 for this manuscript and says that
  Assemani describes it fully (*Bibl. Vatican. Catal.* I.i, p. 464). So this is not a new reading. Of Assemani, only volumes II and III are on archive.org; volume I was not found.
- The pages of both Vatican books were looked at small, on contact sheets, with the odd ones enlarged; single marked letters would not show at that size.
- The Cambridge pages were looked at on contact sheets about 230 pixels a page. A column opened for a tashqil shows at that
  size; single letters marked with a dot would not.
- A University of Pretoria guide (seen as a search snippet) puts the Exodus 16 tashqil of Abraham ha-Nasi in Add. 1846. It
  belongs to the New York codex.

## Ciphers proper

Searched for number alphabets and letter substitution on amulets: two web searches, and the texts of Gaster's *Studies and Texts* II-III,
Cowley's *Samaritan Liturgy*, Nutt, Barton and the Leipzig Islamic catalogue. No substitution cipher was found; Barton's "cipher" is the
Abisha tashqil.

Gaster's essay "Samaritan Phylacteries and Amulets" (*PSBA* 1915-17; *Studies and Texts* I, p. 387 ff., `studiestextsinfo11gast`) was read in OCR after the first pass.
**The Hebrew text of the amulet is in volume III** (`studiestextsinfo31gast`, reprinted from *PSBA*, March 1916), and was read in OCR:

- Bible verses, divine names and prayers in plain Hebrew and Aramaic.
- The 72 names of three letters (`והו ילי סיט עלם` ...), the known series from Ex. 14:19-21.
- Ex. 15:16 written with its words in reverse order, a known practice in amulets.
- The alphabet, whole, in pieces and growing by one letter at a time.
- Five or so rows of letters without word division on the amulet's pp. 20-21, for example `יהיהאשאהיהבלכבאיבבנונהבאהב` (OCR). **Gaster explains them**
  (I, pp. 396-402 and his note on lines 299-312): letters of the divine names run together, groups of three letters from Ex. 14:19-21 (76 for the
  Samaritans, 72 for the Jews), and Bible verses cut to their first letters. No cipher message.
- He says that Samaritan writers also exchanged letters by atbash and albam, but only to vary the name of God (p. 396). He gives no enciphered text.
- He points to one amulet "written wholly in this mystical alphabet", from the Sabbatian sect of Salonica: Danon, "Amulettes sabbatiennes", *Journal asiatique*, 10th series, vol. 15 (March-April 1910), pp. 331-341
  (archive.org `10journalasiatique15sociuoft`, read in OCR; the signs do not survive OCR). 22 lines in 22 or so invented signs, **solved by Danon himself**, who prints the alphabet on p. 340: plain Hebrew with verses from Numbers. Several of the signs resemble
  Old Hebrew and Samaritan letters. He left two single signs open (lines 1 and 10) and most of a group of six signs above the last lines, and asked specialists for help. A modern amulet, after 1666, so outside this sweep; not tried.

Cambridge Add. 1899,
fragment 6 (a specimen of secret writing) is already in `research/sweep_2026-11-15_wave15_arabic2/`.

## Blocked

- Halle Samaritan database: allowed since 31 Dec 2026, but its server answers with the certificate of another site (`admin.opencast.uni-halle.de`), so no safe connection can be made; plain http gives no answer. Web searches confined to it show records of St Petersburg Sam. IIA 178 and 179, none of the rolls.
- Not allowed by our network: Qalamos and Leipzig (same records), Manchester (Rylands), Biblissima,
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
