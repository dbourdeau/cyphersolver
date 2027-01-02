# Diamond Sutra pilot, Dunhuang copies (2 Jan 2027)

Pilot by Claude at Daniel Bourdeau's request: is there ciphertext on the pages of the Diamond Sutra (金剛般若波羅蜜經)?
**No row kept** (`candidates.json` is empty). Nothing seen looks like a cipher.

## Routes

- International Dunhuang Programme: `idp.bl.uk` gives 403 to curl, opened in Claude in Chrome. Its data host `data.idp.bl.uk` works with curl:
  `/iiif/3/manifest/<id>`, `/image/iiif/3/<img>/<region>/max/0/default.jpg`. **Output is capped at 2,000 px wide**, so a whole-scroll image
  comes back about 120 px tall and looks blank: fetch regions `x,0,2000,H` instead. Search term `vajracchedikaprajnaparamitasutra`: 1,788 hits, 750 with images.
- BnF Archives et manuscrits, by curl: "Vajracchedika" 72 hits, "金剛般若波羅蜜經" 159 (109 links parsed, so some were missed). "Jin gang bo re bo luo mi jing" got no
  response twice; "Jingang banruo boluomi jing" gave none.
- Gallica by `openapi.bnf.fr`, 95 s between images. Web searches: no report of a cipher in the Diamond Sutra or the Dunhuang manuscripts.

## Looked at, in images

Read by eye on contact sheets, with zooms on anything odd. Not collated character by character with the standard text (Taisho 235), so a hidden
message made of small changes to the sutra text would not have been noticed.

- **Or.8210/P.2, the printed scroll of 868**: all 73 images. Small 三 四 五 六 are sheet numbers; ink on the back is the front text
  seen in mirror (checked closely on one image); the end leaf is a polite letter formula on reused paper.
- **Twenty Stein copies**, the images listed by their IDP manifests: S.36, 87, 439, 513, 1453, 1846, 1932, 2605, 2824, 5443, 5444, 5450, 5451, 5534,
  5544, 5646, 5669, 5699, 5965, 6726. Fronts hold the sutra and other Buddhist texts (S.1932 mixes several; S.5450 and S.5544 add the
  King Yama sutra; S.5646 two more), verses, mantras and colophons. The mantras are Sanskrit sounds in Chinese characters, not cipher.
  Backs: association circulars, one dated 886, and practice lines (S.1453); titles and short notes (S.87, 439, 513, 1846); blots, show-through and modern shelfmarks.
- **P.3045**, two images: the front has practice characters round the colophon, the back one line, 弟子是无乃以以. Ordinary characters, writing practice.

## From catalogue descriptions only

53 BnF notices of Pelliot copies, read by script. Backs are described as Khotanese, Uighur or Tibetan texts, contracts, circulars, accounts, other
Buddhist texts, sketches and writing exercises. None mentions a cipher or an unidentified script.

## Left

- P.2336, back: BnF notes one small sign along the upper edge. The two Gallica images fetched both show the front; not seen.
- The other 730 or so IDP results with images, the rest of the BnF hits, and the Beijing, St Petersburg and Japanese collections: not opened.
- A collation with Taisho 235 (`raw.githubusercontent.com/cbeta-org/xml-p5/master/T/T08/T08n0235.xml` opens by script).
