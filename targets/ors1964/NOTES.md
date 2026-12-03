# ors1964 — Persian symbol-cipher scroll, Topkapı Palace archive

Status: in progress

Second of the two "ciphered documents" published by Hayrullah Örs, "Topkapı Sarayı Arşivinde Bulunan Şifreli İki Vesika",
Belleten 28/109 (Jan 1964) 85-87. Two paper scrolls found among foreign-language papers in the Topkapı palace library:
no. 1 (Turkish, 13 x 66.5 cm, falsified harac figures, reading printed in full p. 87) and no. 2 (Persian, 13 x 55 cm,
about 33 lines, "Padişaha sunulan farsça övgü"). Both use one monoalphabetic cipher of 27 invented signs for the Arabic
letters, written right to left. Örs printed the key and the Persian plate and withheld the Persian reading
("Farsça vesikanın okunmasını, merak edenlerin kendilerine bırakıyorum"). Shelfmark not printed (now presumably BOA
TS.MA.e); date unknown (Örs wonders about Mustafa III). Found in the BOA sweep of 2 Dec 2026,
`research/sweep_2026-12-02_boa/` (README there holds the full record; `candidates.json` holds the lead row).

`sweep_2026-11-28_topkapi` row 13 records both scrolls as a known decipherment: true of no. 1 only.

## What was done (3 Dec 2026)

- Better image found: DergiPark `article-file/2798268` (1900 x 2800 px page images; plates on pp. 5-7). The belleten.gov.tr
  PDF is 958 px; its `_original` PNGs are smaller.
- Key read from the 2x plate (my reading, not checked against another source): top row from the right ا ب ت ث ج ح خ د ر ز
  س ش ص ض; bottom row from the right ط ظ ع غ ف ق ك ل م ن و ه ی (27 letters, no ذ; no signs for پ چ ژ گ). Templates cut
  into `research/sweep_2026-12-02_boa/ors/keytpl.pkl`.
- Segmentation, watershed split, template matching and k-means clustering were tried on both plates; none gave a usable
  sign classifier. Test on Turkish line 1 (opening letters known): first sign matches (ب, 0.72), the rest do not.
  Signs are 12-17 px wide, bold and simplified against the key drawings, and run together in the dense lines.
- No Persian text corpus is in `lang/` (Arabic only).
- No reading of the Persian scroll was made; none is published (Örs; Bingöl SDÜ 56 (2022) and Vakanüvis only cite him).

## Remaining gaps

- Persian scroll, all about 33 lines - blocker: illegible; the only images found are halftone plates, signs fuse in the dense lines; needs a scan of the scroll or a cleaner plate

## Escalation

- [x] siblings: scroll no. 1 (Turkish) is the same cipher and has its reading printed; its plate gave no usable sign forms at this resolution
- [x] clear-pages: n/a, no clear copy known
- [x] known-keys: Örs's printed key is the key; read from the 2x plate, applied to nothing yet
- [x] print: Örs 1964; Bingöl 2022 (two papers) and the 2025 TTK sample PDF; no printed Persian reading found
- [n/a] key-rebuild: the key is printed; the obstacle is the images, not the key
- [n/a] retry: nothing read yet to retry

## What would unblock it

A scan of the scroll itself (BOA TS.MA.e number from Bingöl's 2025 TTK book or the BOA catalogue, login), a print copy of
Belleten 28/109 plate 2, or Bingöl's book if it prints the Persian text. Then: classify the signs against the key, check
on scroll no. 1 against its printed reading, read no. 2.

## Transcription doubts

- none: no transcription made yet.
