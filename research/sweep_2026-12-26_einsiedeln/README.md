# Einsiedeln sweep (26 Dec 2026)

Goal: unsolved ciphertext in Einsiedeln (Stiftsbibliothek and Klosterarchiv), oldest sources first. Claude session, model
claude-opus-5-6. Two rows in `candidates.json`, one key lead in `key_leads.json`; merged as leads 12332 (Cod. 186) and 12333 (Cod. 298). Vetted
the same day (`vetting_2026-12-26_einsiedeln`): 12332 is a catalogue entry, 12333 stays a lead. A second and a third pass the same day (below) found no further row.

## Rows, best first
1. **Cod. 186 (1129), p. 313**, 10th/11th-c. addition in a Jerome codex. Meier 1899, p. 147: "varia addita sunt partim scriptura
   secreta, quæ difficilia sunt lectu: «Kn dkf Mfrcxrkk . . .» (= In die Mercurii) etc." The system is known (each vowel replaced
   by the next letter). Only those three words are in print, as far as found. No image seen: the codex is not on e-codices.
   HMML microfilm project no. 48425, vHMML record 65126, on site or by scan order.
2. **Cod. 298 (119), p. 1, top edge**, image seen. One line of Latin letters without word division that does not read as Latin. By eye, uncertain:
   `iubbrianinan. s.bartisgtoratirnumyabeuolus tusi... gtoiniai regla atos teoqfams.` **It may be a pen trial or a
   garbled formula and not a cipher at all.** Lang 2015 does not transcribe it but cites Bischoff, "Elementarunterricht und Probationes
   Pennae" (Mittelalterliche Studien I, pp. 79, 82, 85, 87) for this codex. That essay was not reachable and must be read first.

## Not new
| Shelfmark | What it is |
|---|---|
| Cod. 27 f. 49r-v | Dots for vowels, 9th c. Already target `einsiedeln27` on main. Its PRIOR_ART lists Bischoff 1954 as not seen: read here in full (27 pp.), and he does not mention Einsiedeln |
| Cod. 149, 179, 302, 312 | Old High German glosses in the same vowel system, edited (Steinmeyer-Sievers; BStK Online) |
| Cod. 319 p. 63 | The name GEBIHARDVS set against I to X. Viewed: no ciphertext |
| Cod. 199 p. 452 | Interlinear Romance version: a language, not a cipher |
| Cod. 298 p. 4, foot | Neumes over the vowels of the chant "Tota pulcra es", which is written out below them |
| Cod. 298 p. 146 | Faint stepped grid of Greek letters and signs, in pairs. Meier calls the page blank. Identified here by its shape and signs as the table of Greek note signs for the modes (Boethius, De musica IV); not collated cell by cell |
| Cod. 339 p. 319; 29 p. 238 | Greek alphabet with names and number values |
| Cod. 326 f. 1r-2r | List of Latin abbreviations with their meanings |
| Cod. 321 p. 26 | Three lines in a larger script among computus tables and recipes: `Pur illo expur illo erugo inopia aest inpullo inpullis apare fregneont eregneont`. The letters are clear; the sense was not found. Rhymed, repeated forms, so more like a charm or a verse tag than a cipher. Meier's notice and the e-codices description do not mention it; two web searches found nothing. Unexplained, not a lead |
| Cod. 36 p. 260; 250 pp. 424-425 | Small signs over the text: neumes, over plain Latin chant |
| Cod. 310 f. 76v | Pen trials, Latin tags |
| Cod. 285 pp. 23-27; 177 p. 351; 319 pp. 280-282; 29 pp. 101-102 | "Karacter Leonis pape", a poison charm, recipes, a blood charm: plain Latin, no signs |
| Cod. 157 p. 1; 152 pp. 329-330; 149 end leaf; 79 p. 1; 324 first leaf; 27 ff. 1r, 140v | Pen trials: alphabets, minims, Latin tags, loose letters |

## What was searched
- **Meier, *Catalogus* I (1899, codd. 1-500)**, OCR of archive.org `cataloguscodicum00eins`; index entries for secret writing lead to codd. 27 and 186 only.
- **Morel in SB Wien 55 (1867)**: no cipher. **Bischoff, MIÖG 62 (1954)**: no Einsiedeln item.
- **e-codices full text, Einsiedeln filter:** Geheimschrift 4 (27, 149, 179, 302), kryptographisch 0, cryptographic 1 (179), Runen 0, tironische 0, Federproben 19.
- **vHMML with "Einsiedeln" (580 records):** cipher 0, cryptography 0, secret 0, runes 0, pulsibus 1 (Cod. 32), Hieronymus 2, "Cod. 186" 2.
- **BStK Online:** the Einsiedeln gloss records; none marked undeciphered.
- **Klosterarchiv database (full text):** Geheimschrift, chiffriert, Chiffre, Chiffren, chiffr, verschlüsselt, cifra, Zifer, Deckname, Runen: 0 each. Ziffern 17,
  entziffer 23, krypto 1, Kurzschrift 13: titles read, nothing. Second pass, to 1800, all titles read: Geheim 32, Schlüssel 53, unleserlich 15, Alphabet 176,
  Buchstaben 31 (six records opened), Zauber 2, Alchem 1; any date: Schriftzeichen 7, Steganogr 1 (a 1994 file). Nothing.
- **Charters site** (`/charter`, 2,935 entries, regest field): hiffr, entziffer, unleserlich, tironisch, Schriftzeichen, griechisch 0; Geheim 1, Schlüssel 3, ordinary words. A regest
  need not mention odd writing on the charter, so this is a weak negative.
- **Second pass on Meier (full OCR, wider terms):** secret, occult, ignot, enigm, legi nequit, difficil, runic, hebraic, character, magic, incantat, Greek letters, alphabet, sator. No new secret writing.
- **All 79 e-codices descriptions read by script:** Geheimschrift only for 27, 149, 179, 302; every "nicht zu entziffern" note is faded or erased plain text.
- **Paged at contact-sheet size, first five and last five leaves each, odd spots enlarged** (`first_last_leaves.py`, `pages.py`, `zoom.py`), all 79 digitised codices. First pass, 45:
  the 28 oldest (8th/9th c. to c. 900) 18, 27, 29, 60, 126, 134, 152, 157, 169, 172, 177, 182, 191, 199, 205, 236, 253, 262, 264, 281, 302, 304, 318, 321, 326, 339,
  346, 347; then, mostly 10th c., 17, 38, 40, 79, 121, 149, 179, 255, 298, 301, 313, 315, 322, 323, 324, 358, 362. Second pass, the other 34, 10th to 15th c.: 28, 32, 36, 83, 109, 110, 117, 131, 166, 193, 196, 206, 214, 240, 250, 266, 277, 278, 285,
  295, 299, 310, 312, 319, 357, 360, 366, 610, 611, 620, 629, 671, 689, 710. Nothing beyond the table above.
  Weak negative: in many books several of the ten are modern flyleaves, and the vowel cipher can pass for plain text at that size.
- **Prior art for Cod. 186:** DECODE 0 rows for "Einsiedeln" and "Einsidlensis"; repo, catalogue and leads: none; web searches (medical catalogues, Tomokiyo, Lasry, HistoCrypt): nothing.
  Beccaria 1956 (inside search) and the CEMLM handlist: not listed. Not read: Wickersheimer 1966, Pertz's Archiv 8, Bruckner *Scriptoria* V.

## Third pass: the likeliest books paged in full
Every written page viewed at 520 px a page, 15 to a sheet (`allpages.py`), odd spots enlarged (`crops.py`), and for the last six books in the table the flyleaves too (`flyleaves.py`). The books were chosen by content (glosses, computus, medicine,
recipes, music, added notes) and age. **No new cipher.** Limit: a word or two in the vowel cipher among dense glosses can still be missed at this size.

| Codex | What was seen |
|---|---|
| 298, pp. 1-146 | Apart from lead 12333 (p. 1): Greek note signs of the music treatise (p. 131, p. 146), pen trials pp. 3 and 143, number ratios p. 57 |
| 321, pp. 1-198 | The letter grids are moon and Easter tables. p. 73: a jotted "sol uenus mercurius luna" with two or three unread words, too short to be a lead. p. 131: Bede on finger numbers and letters |
| 319, pp. 1-300 | p. 63: the GEBIHARDVS grid (above). Its ten letters are all different, so it could serve as a letter-for-number key (G=1, E=2, B=3 ...) or be an unfinished table: not decided, no text using it found (`key_leads.json`). pp. 166-171: Hraban on letters as numbers |
| 29, pp. 1-239 | pp. 136-140: circles with strange words, catalogued only as "Circuli astrologici". The text beside them ("a Deo regi Salomoni mistica sacramenta ... ad restitutionem memorie") reads as **Ars notoria** figures and prayers: magic names, not a cipher. Identified here from the wording; two web searches found no notice of it, Véronèse's edition was not checked. pp. 110, 113, 119, 124: ornamental drawings |
| 313, pp. 1-222 | Medical commentary; plain Latin additions p. 222 |
| 326, ff. 1r-105v | Abbreviation lists ff. 1-10, letters as numbers f. 10; f. 102r the made-up Hebrew prayer of Judas in the Finding of the Cross, a known text |
| 302, pp. 1-144 | The edited vowel-cipher German glosses (e.g. p. 31, over "inuenit"); other additions plain Latin |
| 304, pp. 1-233 | Greek-Latin medical word list, Galen, horse medicine |
| 149, pp. 1-178 | Glossed Boethius with the edited vowel-cipher German glosses; diagrams of the elements and of number ratios pp. 51, 172 |
| 179, pp. 4-193 | Gregory's letters; Boethius commentary with the edited vowel-cipher German glosses; p. 94 pen trials ("probatio pennae", "probate spiritus si ex Deo") |
| 199, pp. 1-526 | Canons, lists of bishops, papal letters; from p. 431 sermons, prayers, Pirmin. Pen trials pp. 80, 463, 464 (Virgil, Ecl. 3.57), 480 (faint, not fully read), 481; p. 465 erased |
| 281, pp. 1-314 | Sermons, Ioca monachorum, penitential with interlinear glosses from p. 271: glosses sampled on five pages, all plain Latin synonyms. Upside-down jottings p. 312, not read in full |
| 27, ff. 1-140 | Only the known dot-for-vowel words on f. 49r-v (target `einsiedeln27`). Dot groups on ff. 96r and 99r are section dividers. f. 140v: a jotting of a few letters, not read |
| 172, pp. 1-216 | Isidore with Latin variants, commentary on Donatus. p. 3, foot: a word or two upside down, not read |
| 339, pp. 1-319 | Priscian with long Greek quotations, Rufinus, Isidore. p. 140: faded capitals, only bits legible, not read. p. 319: the Greek alphabet (above) with Latin pen trials ("ab ascensam ... usque in" and a Greek abbreviation) |
| 358, pp. 1-270 | Boethius, geometry, arithmetic and music. The sign tables pp. 223-225 and 252 are his Greek note signs. p. 147 Greek decree with a Latin gloss between the lines. p. 270 four Latin verses ("Est homo divisus per quinos denique sensus"). pp. 210, 211: one short upside-down word each, not read |
| 236, pp. 1-148 | Rule of St Benedict with dense glosses between the lines, all plain Latin; martyrology with names of the dead in the margin; p. 108b number words over Roman numerals; Heinrich of Würzburg on the Roman curia |
| 18, pp. 1-335 | Psalm commentary, sayings of the Desert Fathers. Margin notes are plain words cut over several lines. Pen trials pp. 332 (erased) and 333; p. 335 a litany with neumes |
| 191, ff. 1-233, and flyleaves | Canons and papal letters. The upright margin signs are "NOTA" monograms; the boxed notes are plain Latin. f. 155r: the *Regula formatarum*, the known rule for proving a bishop's letter genuine by a sum of Greek letter-numbers (check total 99 = AMHN): a method, no worked letter with it. f. Ir pen verses; f. 233v kinds of years, with erased lines. No image exists for ff. 81, 203 and 204 |
| 205, pp. 1-230 | Canons. p. 109 two lines of capitals are a plain Latin scribe's verse; neumes pp. 1, 8-9; p. 100 half erased |
| 312, pp. 1-296 | Prudentius with dense Latin glosses and the edited vowel-cipher German ones. Upright letters pp. 98 and 249 copy or complete the verse beside them; p. 34 letters give the order of verses; pp. 128, 134 erased glosses |
| 322, pp. 1-308 | Boethius with minute glosses, Life of St Wolfgang. p. 184 upside down "si deus est animus nobis" (Disticha Catonis). p. 186, foot: a row of neume shapes with a few upside-down letters beside it, not read, taken as pen trials. pp. 112, 158 erased or faded lines, not readable |

The German glosses were not collated one by one against Steinmeyer-Sievers.

## Routes
- e-codices IIIF works by script (`metadata/iiif/sbe-NNNN/manifest.json`). Keep to about two books per call.
- vHMML: Cloudflare in the built-in browser, passes in Chrome. ACDH viewer: bot check, use archive.org.
- `archiv.kloster-einsiedeln.ch`: robots.txt bars bulk crawlers and asks a 5 s delay. Searched term by term in the browser with that delay; no crawl.

## What is left
- **Order the scan of Cod. 186 p. 313** (and pp. 34-35, 70-71, 171-172, 175-176, 179-180, 183-184, 204-206, the same medical additions).
- Codd. 501-1318: Lang's catalogue (2009) is in print only and was not reached.
- The inner leaves of the other 57 digitised books (22 are paged in full; in the rest only recipe, charm and note pages named in the catalogues were opened), and every codex not digitised except through Meier.
- The charters themselves: only the regests were searched, no image was opened.
