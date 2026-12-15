# BOA (Istanbul) sweep, 2 Dec 2026

Run by a Claude Code session for Daniel Bourdeau. Aim: unread ciphertext held at the Ottoman State Archives (BOA).
`candidates.json` holds **1 row** (Örs's Persian symbol-cipher scroll). Nothing merged into `research/leads.json`, no
change to the catalogue, docs or git. Scratch is in `raw/` and `literature/raw/` (PDFs, renders; keep out of git).

## Result in one paragraph

The BOA catalogue itself is still closed: `katalog.devletarsivleri.gov.tr` is a login page with an arithmetic CAPTCHA
("1 × 6 ="), or e-Devlet sign-in. The user tried to sign in and could not, so the catalogue was **not swept**. Two open
routes were swept instead. (1) The Open Jerusalem copy of DH.ŞFR (420 item records, 409 with the scan attached): all
descriptions read, 12 scans sampled; the telegrams are read (content summarised, the office's decipherment on the sheet).
(2) The open literature (17 items): one real lead, several key books, the rest already read. The only telegraph-era unread
items known from print remain DH.ŞFR 114-25 and 114-44 (30 Nov sweep, `sweep_2026-11-30_arabic_literature`).

## Open Jerusalem DH.ŞFR copy (route and result)

- Listing that works by script: `/index.php/classified-correspondence-office/informationobject/fullWidthTreeView` returns
  JSON with all 420 nodes (id, title, href). `informationobject/browse?...query=` and `?ancestor=`/`?collection=` answer 403 to curl
  and to Chrome; `browse?page=2` (the unfiltered list) answers 200. Item pages and PDFs open by curl (2.5 s apart).
- `oj_fetch.py` (resumes from `raw/oj_items/`) wrote `oj_items.json`: reference, date, extent, scope, language, PDF URL.
  `oj_one.py <node id>...` fetches and renders single items.
- Content of the set: 397 of 420 are about Jerusalem, Jaffa, Beirut or Syria (the Open Jerusalem project selected them);
  1877-1918, 55 + 64 + 32 + 27 telegrams of 1914-17 and about 230 of 1877-1909. The 1914-22 files (39-108) are the
  outgoing Interior Ministry telegrams; the sample 39-19 is a clear-text draft on a printed Şifre Evrakı cover.
- Descriptions summarise each telegram, so each has been read. Scans sampled (12, spread over 1877-1906):
  DH.ŞFR 164-1 (1894, 3 pages of two-digit groups) carries the office's reading between the groups; 194-13, 227-87 (digit
  groups with interlinear text) the same. 263-125 (1901, "encoded telegraph of the governor of Jerusalem", 3 pages) looks the
  same on the contact sheet. Not every one of the 409 scans was opened.
- No row: nothing here is undeciphered. Useful only as known-plaintext for the Interior Ministry code if a code book (A.d.
  1060 and its neighbours) is ever edited.

## Literature lane (agent run, `literature/findings.md`, `literature/items.json`)

17 items: 1 unread ciphertext seen, 1 unread ciphertext not seen, 6 key-only, 8 read, 1 not a cipher.

- **Örs 1964, Belleten 28/109, 85-87** (candidates row 0): two paper scrolls in the Topkapı archive in a 27-symbol
  monoalphabetic script. The Turkish scroll (falsified harac figures) is printed with its reading. The **Persian scroll
  (about 33 lines) has its plate and the key printed, and Örs withheld the text**. This corrects
  `sweep_2026-11-28_topkapi`, which records both rolls as a known decipherment: true only for the Turkish one. The page
  scan is 958 px wide with signs about 8 px high: no transcription attempted. The TS.MA.e number is not printed.
- Key books and registers (no ciphertext): A.d. 1059-1575 "Şifre Defterleri" (517 registers, 1876-1920; Bingöl cites about
  two dozen by number), A.d. 1049-1058 (10 registers), MİL.E.d no. 10 (Paris embassy), HR.SFR.4 984-1/984-2 (Paris 1871,
  10,000 words), HR.ŞFR 3. 55-28 (London), Y.MTV. 1-9 (1877 homophonic key). Fond table (DH.ŞFR, Y.EE, Y.PRK.ŞFR, HR.SFR.*,
  BEO defters 690-705 ...) in `literature/findings.md` section 3a.
- Weak pointer, not a row: BOA FTG. f 529 (photo caption, "Üzerinde şifreli evrak çıkan Samatyalı meyhaneci Kirkor
  Ohannes", BOA Yayın Nu 148, 2017); the seized papers are not located.
- No publication found says a BOA cipher document is undeciphered ("çözülememiş", "halli yok"). Paywalled and not opened:
  Bingöl, Cryptologia 46/6 and 47/6; Ben-Bassat 2015 and Ben-Bassat and Halevy 2016. Not online: Bingöl's 2025 TTK book
  (34 appendices of cipher documents), the place to find the shelfmarks of the 18th-century pieces.

## Reading attempt on the Örs Persian scroll (3 Dec 2026)

Goal set by the user: read it. Not achieved; the cipher is simple, the images are the limit.

- **Better image found:** the DergiPark copy of the article, `https://dergipark.org.tr/en/download/article-file/2798268`
  (8 pages, 1900 x 2800 px each; plates on pp. 5, 6, 7 = Turkish scroll, Persian scroll, key). Twice the pixels of the
  belleten.gov.tr PDF (958 px) and the key plate is fully legible. The scroll plate is still a halftone print: signs about
  20-25 px wide, but fused into blobs in the heavily inked lines (top of the Persian scroll especially).
  The belleten.gov.tr `_original` PNGs (267 x 820) and the DergiPark issue file 63191 (4-page cover) are worse.
  Crops are in `ors/` (git-ignored).
- **Key, read from the 2x plate** (sign to letter; left to right as printed after a 90-degree turn, so the alphabet runs
  right to left in two rows). Top row from the right: ا ب ت ث ج ح خ د ر ز س ش ص ض; bottom row from the right:
  ط ظ ع غ ف ق ك ل م ن و ه ی (27 letters, no ذ; Persian پ چ ژ گ have no signs of their own). Sign shapes in
  `ors/K.png`. Not checked beyond my own reading of the plate.
- **Why no reading:** in the scroll the scribe's forms are simplified versions of the key's drawings and in the dense lines
  they run together; matching 3-5 sign words to 27 shapes by eye gave no word I could defend. A repeated three-sign group
  at the start of consecutive lines suggests a formula, nothing more. A reading would be a guess.
- **Known plaintext exists:** Örs prints the full reading of the Turkish scroll (Belleten 28/109 p. 87, DergiPark PDF p. 3)
  starting "Be dergâh-ı gerdun misal ...". Aligning it with the Turkish plate (DergiPark PDF p. 5) would give the
  scribe's sign forms, after which the Persian scroll could be classified sign by sign. That is the next step: it needs
  segmentation of fused signs and a few hours of careful work, or a cleaner scan.
- **Segmentation tried (3 Dec 2026, `ors/seg.py`):** connected components on the 2x plates give about 10-16 tokens per
  line on the Turkish scroll (37 lines) and 10-20 on the Persian (about 40 lines), where each line needs roughly 25-35
  letters: the signs are inked together, so a component is a word-sized chunk, not a sign. A sign-level recogniser needs
  either hand labelling against Örs's printed Turkish reading or a cleaner image; no classifier was trained.
  No Persian corpus is in `lang/` (only Arabic), so a statistical solve would first need one built (fa.wikisource).
- **Watershed split test (3 Dec 2026):** splitting the fused components by distance-transform watershed gives about 29
  pieces per line on the first 13 lines of the Turkish scroll, against about 35-40 letters expected from Örs's printed
  Latin reading (the reading is image-only in the DergiPark PDF; I transcribed nothing yet). So roughly three quarters
  of the signs would be isolated, with errors. Not taken further: it still needs a sign classifier, a Persian text model
  and a hand-made Arabic-letter version of the Turkish reading to check the pipeline.
- **Pipeline built and tested (3 Dec 2026, scripts in `ors/`: `keytpl.py`, `classify.py`, `clus.py`):** 27 key-sign templates
  cut from the 2x key plate (checked on `keytpl_sheet.png`); watershed tokens; template matching and k-means (k=27) on 24 x 24
  bitmaps. Test on Turkish line 1, where the opening letters are known (b h d r g a h ...): the first sign (pencil, ب)
  matches at 0.72; after that the template scores are low and flat (signs 12-17 px wide, bold and simplified against the
  key drawings) and the first guesses are wrong (a sign that should be ه came out as ل). Cluster ids do not repeat for
  repeated letters (h, r, d at known positions fall in different clusters), though the token alignment is uncertain
  (28 tokens found, about 38 letters expected). Conclusion: no usable classifier from this image without hand labels.
- **Other sources checked:** the TTK sample PDF of Bingöl's 2025 book (`ttk.gov.tr/karekod/osresyazs.pdf`) is 16 pages of
  front matter and the figure list, no shelfmark and no plate of this scroll.
- **What would settle it quickly:** a scan of the scroll itself (BOA TS.MA.e number from Bingöl 2025 or the BOA
  catalogue), a print copy of Belleten 28/109 plate 2, or Bingöl's book if it prints the Persian text.

## Not reached, ranked

1. BOA catalogue: needs a signed-in session (CAPTCHA or e-Devlet). Search `şifre`, `şifreli`, `rumuz`, `miftah`, `şifre
   defteri` in DH.ŞFR, HR.ŞFR, Y.EE, Y.PRK.ŞFR, HAT, A.d.; list which scans are ciphertext with no decipherment sheet. A
   researcher account is free; a Turkish e-Devlet login would also work. Until then BOA stays unswept.
2. Bingöl 2025 book and the two Cryptologia papers (library access).
3. Facsimile pages of BOA Yayın Nu 148 not viewed one by one (text layer only).
4. DergiPark site search (verification page); YÖK Tez search form; ISAM article (403); Hacettepe thesis (JS shell).

## Notes for the main session

- This checkout is 1819 commits behind origin/main and `leads.json` here is stale, so `merge.py --write` was **not** run:
  add `sweep_2026-12-02_boa` to its SWEEPS list and merge from an up-to-date checkout.
- `sweep_2026-11-28_topkapi/README.md` row 13 needs the correction above.
- `research/COVERAGE.md`: BOA row updated (catalogue still blocked; Open Jerusalem and literature swept).
