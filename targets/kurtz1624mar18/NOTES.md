# Johann Jakob Kurtz von Senftenau to Emperor Ferdinand II, Constantinople, 18 March 1624

## Provenance & Context
- **Catalogue ID**: #5465
- **Shelfmark**: ÖStA, HHStA, Staatenabteilungen, Türkei I, Kt. 109, Kv. 2, fol. 111rv, 114r-115v
- **Edition**: https://gams.uni-graz.at/o:kuse.l.hbg.16240318
- **Sibling Key**: Shared Johann Jakob Kurtz von Senftenau 1623–1624 homophonic main cipher (`targets/kurtz1623`), with a contemporary Imperial chancery decipherment preserved in the QhoD TEI edition (`https://gams.uni-graz.at/o:kuse.l.hbg.16240318/TEI_SOURCE`).
- **Cipher Extent**: 24 lines, 201 cipher words (1060 glyph tokens), 31 distinct symbols including the `EMA` (`Euer / Ihr Majestät`) nomenclator sign and double-stroke umlaut marks (`ä`, `Ö`, `ẗ`).

## Key & Orthography Notes
- Homophonic pairs confirmed directly on the manuscript facsimiles: `e` (`r`, `q`), `n` (`b`, `v`), `b` (`+`, `3`), `u/v` (`x`, `t`), `z` (`oto`, `Z`).
- Polyphonic early modern German letters: `m` serves for `i`/`j`/`y`; `x` serves for `u`/`v`; `EMA` represents the Imperial address (`e. May.` or `ihr May.`).
- Double-stroke diaereses above `a`, `O`, and `t` explicitly mark `ä`, `ö`, and `ü`.

## Transcription doubts
- `33-a-n-=-q-m-4` (L02, `crops/facs1_lines01_07.jpg`) - read: `warheit`; checked: image, decode, print; Kurtz's cipher spells `warheit` where the chancery copy normalizes `warhait`, and on L04/L06/L11/L16/L19/L24 writes `und` (`x-v-g`) without final `-t`.
- `Ö`, `ẗ`, `ä` (`crops/facs1_lines07_12.jpg`, `crops/facs2_lines19_24.jpg`) - read: `ö`, `ü`, `ä`; checked: image, decode; double-stroke diaereses above `O`, `t`, and `a` are clearly visible on the 1600px IIIF strips, and line-break splits (`infor|mation`, `allerunderthe|nigst`, `ver|langen`, `herein|bringen`, `allergehorsamb|istes`, `gelegen|heit`, `allerunder|thenigist`) are transcribed per line.

## Escalation
- [x] siblings: Checked against `targets/kurtz1623` (`16231223a`, `16240427`), `targets/kurtzalthan1624`, and sister QhoD 1624 letters (`5465`, `5466`); identical homophonic main cipher confirmed.
- [x] clear-pages: Checked the clear German opening and closing folios of the same witness in QhoD (`https://gams.uni-graz.at/o:kuse.l.hbg.16240318`) to verify spelling habits and diplomatic phrasing.
- [x] known-keys: Applied and verified the Kurtz 1623–1624 homophonic key documented in `targets/kurtz1623` (issue #1498 and issue #1876).
- [x] print: Cross-checked line-by-line against the printed contemporary chancery decipherment in the QhoD TEI edition (`https://gams.uni-graz.at/o:kuse.l.hbg.16240318/TEI_SOURCE`).
- [x] key-rebuild: No additional unknown signs remain; all 31 symbol forms appearing in this cipher block are accounted for and verified.
- [x] retry: Re-verified all line-break hyphenations and homophone distinctions on cropped 1600px IIIF strips (`crops/*.jpg`).
- [n/a] physical: Not required; the 1600px QhoD IIIF scans are sharp and fully legible throughout.
