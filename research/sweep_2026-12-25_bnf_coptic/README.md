# BnF Coptic manuscripts sweep (25 Dec 2026)

Goal: ciphertext, above all unread, in the BnF Copte collection. Claude session, model claude-opus-5-6.
Literature, catalogue terms, and part of the digitised fragments. **Result: no cipher found, no candidate rows** (`candidates.json` is empty).
This is a weak negative, for the reasons under "What the images can and cannot show".

## Worth asking the BnF for (not established as cipher, images not seen)
| Shelfmark | What is known |
|---|---|
| **Copte 165 (II)** | KYP M3964: "Magical text (?)", Fayumic, papyrus roll 12.4 x 81.2 cm, 7 columns surviving, **unpublished**, date only a placeholder (401-1200). BnF notice: papyri, "magie, contrats, etc." No digitisation linked |
| **Copte 174.82** | KYP M3963: "Magical text (?)", fragment, **unpublished**, same placeholder date. One of 97 papyrus fragments. No digitisation linked |

Neither record mentions cipher, magical signs or unread text. They are listed because Coptic magical texts of this kind sometimes hold
enciphered passages: in KYP T7016 (P. Mich. 593-603 group, 6th-7th c.) a ciphered prayer had been printed by earlier editors as mere magic words.

Provenance of Copte 165, from Seymour de Ricci's own list of his gift (Copte 166, `btv1b10091856k`, views 3-4): lots 2-4 are "deux papyrus coptes
magiques (sous verre en plusieurs plaques) et un papyrus grec", bought from Kosti Giannios, Medinet el-Fayoum, 27 Feb 1905, with a pencil note
"lot 3 devenu copte 165a"; lot 8, demotic and other papyri from Hagi Ibrahim, the Pyramids, 17 Mar 1905, "devenu copte 165". The Fayum purchase
fits the Fayumic roll, but that the roll is lot 3 is an inference. The second magical papyrus of lots 2-4 was not traced.

Outside the BnF: KYP M3961, Institut de France, fonds Seymour de Ricci, boite 193, 39 (parchment, 7th-9th c., preliminary date), unpublished,
an invocation with an "unclear text" and charakteres on the back. Magical signs, not shown to be cipher.

## The cipher to look for
The usual Coptic monastic cipher is a variant of atbash: the letters in rows of nine, each row reversed (alpha for theta, beta for eta ...), with special
signs for epsilon (three horizontal strokes) and nu (three vertical strokes). Kyprianos gives it as common from at least the 4th to the 10th century.
Text in it is normally readable once it is recognised.

## Read or viewed
| Shelfmark | Views | Result |
|---|---|---|
| Copte 132 (1), "fins de manuscrits" | all 189 | Plain Coptic, some Arabic. Enlarged: ff. 65v, 66rv, 67v, 68r, 69r, 71rv, 74r. The odd marks are Christ monograms, era signs, dates and a scribe's jotting |
| Copte 129 (12) f. 42rv | 2 enlarged | Colophons, plain. The two lines at the foot of 42r begin "Blessed is he whom you have chosen" (Ps 64/65) |
| Copte 131 (7) f. 35v | 1 enlarged | Plain; the start of the colophon that goes on at 132 (1) f. 66 (van Lantschoot LXXVII) |
| Copte 164, papyri | all 73, and the 14-view colour scan | Mostly John's Gospel. View 39 has faint cursive jottings in the lower margin, not read |
| Copte 163 | all 45 | Biblical and liturgical fragments, two leaves of a Coptic-Arabic word list |
| Copte 161 (6), 161 (9) | all 12 each | Literary scraps. One faint cursive scrap in 161 (9), view 7, looks like Coptic, not read |
| Copte 102 | all 57 | Literary. The boxed note on view 29 is a calendar rubric ending "day 7" |
| Copte 162, 151, 155, 156, 166 | all | Liturgy, literary text, John with divination notes ("hermeneia"), de Ricci's list |
| Copte 133 | 24 of 261 | Small scraps, plain where legible; **not cleared** |
| Copte 161 (1) | 12 of 126 | The same; **not cleared** |

## What the images can and cannot show
Views were read at 640 px, about 12 to a sheet. A strange alphabet or an isolated line shows at that size. **The Coptic cipher does not always show**: it uses
ordinary Coptic letters, so a line of it among plain text or on a small scrap can pass for Coptic. Only the enlarged colophons above were read closely enough
to rule it out. That is why paging of 133 and 161 (1) was stopped: more views at this size would not have settled anything.

## Catalogue and literature
- Archives et manuscrits: "copte" with cryptographie, cryptographique, cryptogramme(s): 0 each. "secret" 2, "magique" 4, "alphabet" 4, "colophon" 14, none a cipher.
- Van Lantschoot's colophons in Alcock's translation, nos. 1-20 and 100-120: ciphers are marked in Morgan M595 ff. 64v and 148r, M506 f. 37r, the M633 endpaper and the
  BM 7024 endpaper, **none in the Paris ones** (Copte 129 (12) f. 42; 132 (1) ff. 69, 71). About 85 further colophons not seen.
- Not accessible: Doresse, "Cryptography", *Coptic Encyclopedia* 8, 65-69, and *BIE* 33 (1952) 215-229; Wisse, *Enchoria* 9 (1979) 101-120; Delattre 2023 (*Melanges Cannuyer*, AOB 36,
  185-204); Dieleman 2010. **Any of these may list a Paris cryptogram**: they are the first thing to check in a library.
- Kyprianos (https://www.coptic-magic.phil.uni-wuerzburg.de/): page 1 of 118 of the list and a few records read. The search page has no Paris filter that could be used.

## Test: are the magic words of the Great Magical Papyrus (Suppl. grec 574, PGM IV, 4th c.) in this cipher? No sign of it
`magic_words_test.py`, results in `magic_words_test.json`. No open machine-readable Greek text was found, so the words come from the capitals in the text layer of Betz's translation,
turned back into Greek letters (E and O left open between epsilon/eta and omicron/omega). Each run of 10 or more letters (293 runs, 11,113 letters) was deciphered with the
Coptic key, forwards and backwards, and scored with Coptic and Greek letter models (Sahidic and Greek New Testament), against 1,000 random keys of the same type.

| Text | Window | Best with the Coptic key (z) | Best with random keys, median / 95% | p | Chance of catching a real passage, clean / 10% wrong letters |
|---|---|---|---|---|---|
| PGM IV | 16 letters | 3.50 | 2.97 / 3.67 | 0.12 | 86% / 42-49% |
| PGM IV | 24 letters | 3.08 | 2.73 / 3.55 | 0.25 | 97-99% / 74-78% |
| PGM IV | 40 letters | 3.14 | 2.59 / 3.38 | 0.12 | 100% / 95-99% |
| Other PGM (950 runs, 35,547 letters) | 24 letters | 2.93 | 2.98 / 3.77 | 0.55 | 95-97% / 68-72% |

- **Controls.** The real ciphered prayer KYP T7016, with its ancient copying errors, scores 5.1 whole and 3.7 to 4.2 in pieces of 24 to 40 letters. Without any deciphering, the PGM IV words score 4.6 to 4.9
  (p = 0.001), as they should: real Greek and Coptic words are known to be mixed into them.
- **Best hits read by eye:** the Seth-Typhon names "erbeth, pakerbeth, bolchoseth", which recur across the papyri, and strings that give no words. None is a reading.
- **Limits:** passages under about 16 letters could be missed, and so could words the scan garbled or Betz did not print in capitals. PGM LVII and LXXII are known cipher texts in another script, not tested.
- Inputs, not in the repo: Betz PDF (squarespace copy found by web search), CopticScriptorium `sahidica.nt`, MorphGNT.

## Routes
- `ark_neighbours.py` computes the check letter of a BnF ark, so neighbours of a known scan can be tried. `manifests.py`, then `all_views_sheet.py`, for contact sheets.
- `openapi.bnf.fr`: a width larger than the crop returns a 400 in JSON, not a refusal. Ask for less.
- Two scans the lookup gave for Copte 164 are the colour scan `btv1b52513410m` and, wrongly, Copte 166 (`btv1b10091856k`).

## Not done
- The four studies above, and the rest of van Lantschoot's colophons.
- No images found: Copte 158, 159, 160, 161 (2-5, 7, 8, 10), 165, 174, 178, 132 (2-5). Not looked up: 129 (1-10, 19-21), where 129 (20) f. 178 (healing prescriptions, c. 10th c.) is one to see.
- Digitised and not paged: 129 (11) and (13)-(18), the rest of 129 (12), 130 (1)-(5), 131 (3)-(6), the rest of 131 (7), 131 (8), and the bound books.
- Magic-words test: runs under 10 letters, other ciphers than this one, the Greek text itself, and the unpublished or Coptic magical papyri (see the test section).
- DECODE, Tomokiyo and Lasry: not searched, since there is no candidate to check.
