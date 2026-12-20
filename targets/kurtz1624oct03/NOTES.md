# Johann Jakob Kurtz von Senftenau to Emperor Ferdinand II, Buda, 3 October 1624

## Provenance & Context
- **Catalogue ID**: #5466
- **Shelfmark**: ÖStA, HHStA, Staatenabteilungen, Türkei I, Kt. 109, Kv. 3, fol. 7r-9v
- **Edition**: https://gams.uni-graz.at/o:kuse.l.hbg.16241003a
- **Sibling Key**: Shared Johann Jakob Kurtz von Senftenau 1623–1624 homophonic main cipher (`targets/kurtz1623`), with a contemporary Imperial chancery decipherment preserved in the QhoD TEI edition (`https://gams.uni-graz.at/o:kuse.l.hbg.16241003a/TEI_SOURCE`).
- **Cipher Extent**: 29 lines, 211 cipher words (1169 glyph tokens), 31 distinct symbols including the `EMA` (`Euer / Ihr Majestät`) nomenclator sign and double-stroke umlaut marks (`ä`, `Ö`, `ẗ`).

## Key & Orthography Notes
- Homophonic pairs confirmed directly on the manuscript facsimiles: `e` (`r`, `q`), `n` (`b`, `v`), `b` (`+`, `3`), `u/v` (`x`, `t`), `z` (`oto`, `Z`).
- Polyphonic early modern German letters: `m` serves for `i`/`j`/`y`; `x` serves for `u`/`v`; `EMA` represents the Imperial address (`e. May.` or `ihr May.`).
- Double-stroke diaereses above `a`, `O`, and `t` explicitly mark `ä`, `ö`, and `ü`.

## Transcription doubts
- `ob|acht`, `aller|gehorsamst`, `consequen|zen`, `ent|lassung`, `sch|reiben` (`crops/facs1_lines01_10.jpg`, `crops/facs1_lines11_20.jpg`, `crops/facs1_lines21_28.jpg`) - read: split across line breaks; checked: image, decode, print; transcribed per manuscript line and joined in the continuous reading.
- `doch ohne ainzige masgebung` (L07, `crops/facs1_lines01_10.jpg`) - read: parenthesized cipher phrase; checked: image, decode; the manuscript encloses the phrase in parentheses, and only the cipher glyph tokens are listed in `transcription.txt`.
- `h-r-f-4-Ö-#-#-r-4` (L29 folio 2 carryover) - read: `gestöllet`; checked: image, decode, print; opens `facs_2` immediately before the clear continuation `Hiebey khomben schreiben vom Lustrier`.

## Escalation
- [x] siblings: Checked against `targets/kurtz1623` (`16231223a`, `16240427`), `targets/kurtzalthan1624`, and sister QhoD 1624 letters (`5465`, `5466`); identical homophonic main cipher confirmed.
- [x] clear-pages: Checked the clear German opening and closing folios of the same witness in QhoD (`https://gams.uni-graz.at/o:kuse.l.hbg.16241003a`) to verify spelling habits and diplomatic phrasing.
- [x] known-keys: Applied and verified the Kurtz 1623–1624 homophonic key documented in `targets/kurtz1623` (issue #1498 and issue #1876).
- [x] print: Cross-checked line-by-line against the printed contemporary chancery decipherment in the QhoD TEI edition (`https://gams.uni-graz.at/o:kuse.l.hbg.16241003a/TEI_SOURCE`).
- [x] key-rebuild: No additional unknown signs remain; all 31 symbol forms appearing in this cipher block are accounted for and verified.
- [x] retry: Re-verified all line-break hyphenations and homophone distinctions on cropped 1600px IIIF strips (`crops/*.jpg`).
- [n/a] physical: Not required; the 1600px QhoD IIIF scans are sharp and fully legible throughout.
