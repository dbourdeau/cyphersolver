# Einsiedeln sweep (26 Dec 2026)

Goal: unsolved ciphertext in Einsiedeln (Stiftsbibliothek and Klosterarchiv), oldest sources first. Claude session, model
claude-opus-5-6. Two rows in `candidates.json`, one key lead in `key_leads.json`; merged as leads 12331 (Cod. 186) and 12332 (Cod. 298). Vetted
the same day (`vetting_2026-12-26_einsiedeln`): 12331 is a catalogue entry, 12332 stays a lead.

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
| Cod. 157 p. 1; 152 pp. 329-330; 149 end leaf; 79 p. 1; 324 first leaf; 27 ff. 1r, 140v | Pen trials: alphabets, minims, Latin tags, loose letters |

## What was searched
- **Meier, *Catalogus* I (1899, codd. 1-500)**, OCR of archive.org `cataloguscodicum00eins`; index entries for secret writing lead to codd. 27 and 186 only.
- **Morel in SB Wien 55 (1867)**: no cipher. **Bischoff, MIÖG 62 (1954)**: no Einsiedeln item.
- **e-codices full text, Einsiedeln filter:** Geheimschrift 4 (27, 149, 179, 302), kryptographisch 0, cryptographic 1 (179), Runen 0, tironische 0, Federproben 19.
- **vHMML with "Einsiedeln" (580 records):** cipher 0, cryptography 0, secret 0, runes 0, pulsibus 1 (Cod. 32), Hieronymus 2, "Cod. 186" 2.
- **BStK Online:** the Einsiedeln gloss records; none marked undeciphered.
- **Klosterarchiv database (full text):** Geheimschrift, chiffriert, Chiffre, Chiffren, chiffr, verschlüsselt, cifra, Zifer, Deckname, Runen: 0 each. Ziffern 17,
  entziffer 23, krypto 1, Kurzschrift 13: titles read, nothing. Geheim, Schlüssel, unleserlich, Alphabet (to 1800): first page of hits read only, nothing.
- **Paged at contact-sheet size, first five and last five leaves each, odd spots enlarged** (`first_last_leaves.py`, `zoom.py`), 45 of the 79 digitised codices:
  the 28 oldest (8th/9th c. to c. 900) 18, 27, 29, 60, 126, 134, 152, 157, 169, 172, 177, 182, 191, 199, 205, 236, 253, 262, 264, 281, 302, 304, 318, 321, 326, 339,
  346, 347; then, mostly 10th c., 17, 38, 40, 79, 121, 149, 179, 255, 298, 301, 313, 315, 322, 323, 324, 358, 362.
  Weak negative: in many books several of the ten are modern flyleaves, and the vowel cipher can pass for plain text at that size.
- **Prior art for Cod. 186:** DECODE 0 rows for "Einsiedeln" and "Einsidlensis"; repo, catalogue and leads: none; web searches (medical catalogues, Tomokiyo, Lasry, HistoCrypt): nothing.
  Beccaria 1956 (inside search) and the CEMLM handlist: not listed. Not read: Wickersheimer 1966, Pertz's Archiv 8, Bruckner *Scriptoria* V.

## Routes
- e-codices IIIF works by script (`metadata/iiif/sbe-NNNN/manifest.json`). Keep to about two books per call.
- vHMML: Cloudflare in the built-in browser, passes in Chrome. ACDH viewer: bot check, use archive.org.
- `archiv.kloster-einsiedeln.ch`: robots.txt bars bulk crawlers and asks a 5 s delay. Searched term by term in the browser with that delay; no crawl.

## What is left
- **Order the scan of Cod. 186 p. 313** (and pp. 34-35, 70-71, 171-172, 175-176, 179-180, 183-184, 204-206, the same medical additions).
- Codd. 501-1318: Lang's catalogue (2009) is in print only and was not reached.
- The inner leaves of the digitised books, the 34 digitised books not paged, and every codex not digitised except through Meier.
- The charters site `urkunden.kloster-einsiedeln.ch` (only the front page opened).
