# BnF NAF 1045: a collection of Thirty Years' War ciphers (ff. 21-57), and the Basel letters of May 1637

BnF, Nouvelles acquisitions françaises 1045, Gallica `ark:/12148/btv1b525150297`. Source: gallica.bnf.fr / BnF.
The Gallica images are free to reuse with that credit line; no image is copied into this folder, only transcriptions.
Seen by Brice Dudout's AI agents on 4 Dec 2026 (800 px views and full-size IIIF images of the leaves transcribed).
No person has checked the transcriptions.

The volume holds about 21 distinct keys, two lists of cover names and one set of cipher letters (see `inventory.tsv`).

## Prior art

- **Satoshi Tomokiyo**, Cryptiana, "Ciphers Early in the Reign of Louis XIV", section on NAF 1045: describes
  **ff. 1-20** (keys of about 1640-1649: Mazarin, Turenne, Erlach, Hervart), without transcribing the tables. That part
  of the volume is his; we have not transcribed it and claim nothing on it.
- **DECODE R2790** ("BNF_NAF_1045_f1", record type Key, 1 page, 1642-1661, French; public API record, 4 Dec 2026): f. 1
  only. Its images and transcription need a login and were not seen. No other DECODE record names NAF 1045.
- This repository (origin/main 6564001120, 4 Dec 2026): NAF 1045 appears only in harvest files
  (`sru_results.json`, a BnF sweep summary); no catalogue entry, lead or target. Searches of PRs and issues for
  "NAF 1045" and the ark: nothing.
- No printed study of ff. 21-57 found (web search).

## What this PR adds

### 1. Keys of ff. 21-57 (`keys/`): new ciphers, key only

| File | Folios | Key | Entries |
|---|---|---|---|
| `weimar_alphabet_ff49v-50.tsv` | 49v-50 | "Weimar" key, homophonic alphabet in number ranges (A 480-455 ... Z 492-500) | 22 letters |
| `weimar_carta_f52.tsv` | 52 | its "carta": short words as letter codes (Am = Cc, Der = Ss...) | 72 |
| `weimar_nomenclator_ff53v-56.tsv` | 53v-56 | its nomenclator 1-500 (Sachsen Weimar Bernhard 181, Rohan Duc 155, Richelieu 173, Valette 369, Feuquières 308, Obrister Erlach 334, Canzler Oxenstiern 377) | 423 |
| `f22_bernhard_swiss.tsv` | 22 | German key, two numbers per letter + 12 names with symbol and number (Herzog Bernhard 433, Basel 120, Bern 130, Jean de Werth 51, Breisach 53) | 24 + 12 |
| `f24_france_swiss.tsv` | 24 | French key of about 1634-1635, two letters and two numbers per letter + names 2-185 (Rohan 11-14, Feuquières, Bernard de Weimar 167, Colonel d'Erlach 177, Bullion 184) | 22 + 100 |

The Weimar key comes with **instructions and four worked examples on f. 51**: a letter is written `n:`, a
nomenclator word `n.`. `keys/check_f51_examples.py` decodes the four examples with the three tables, and all four come
out exactly: `480 472 455 469` = AAAA; `478.` = Armee and `480:154:56:348:347:` = ARMEE;
`Ss. 23. 318. (14. Cc. 155. Ro. 274n: 289.` = "Der König [in] Franckreich hat am Rohan Duc ein(en) getreu(en)
General"; `P. T. 154:109:180:347:92:110:453:346:33:` = "zehen tausent ROSENOBEL". Two codes the carta does not
list ("(14" = hat, "P. T." = zehen tausent) are taken from the example's own gloss and are written into the script by
hand. This checks the transcription of the tables; it is not a decryption of a letter.

Uncertain readings are marked in each file (Kurrent words: s / m / f; cropped line ends: *). The other keys of ff. 21-57
(inventory rows 12, 14, 16, 17, 20, 22, 23) and the two cover-name lists are **not transcribed** here.

### 2. The Basel letters of May 1637 (`basel1637/`): new cipher, with the decipherment of the time

ff. 27 and 30-33 (Gallica views 56, 61, 63, 65-68): German letters without address, "Datum Mgunh [= Basel] 19 May 1637"
(f. 30) and 13 May 1637 (f. 31), from an informant in Basel on Imperial and French movements (Breisach, Mümpelgard,
regiments, petards, provisions), apparently for Bernhard of Saxe-Weimar's circle. Single words are enciphered inside
clear text by **simple letter substitution, nearly reciprocal** (a/g, b/m, c/w, d/x, e/n, f/y, h/l, i/k, o/r, p/t, s/u).

- **A hand of the time wrote the clear word above every cipher word.** Going through all seven pages (ff. 27, 30, 31,
  32, 32v, 33, 33v) we found no cipher word without its gloss. So the text was deciphered at the time; the new part is
  the system and the key.
- `basel1637/key.tsv`: the key, rebuilt from the glosses, with the words that attest each value.
- `basel1637/glossed_pairs_sample.tsv` and `check_key.py`: 24 cipher words with their glosses. Enciphering the glosses
  with the key gives our reading for 160 of 173 letters (92.5 %). **This is an agreement check, not a blind measure:**
  every word is glossed, so there is no held-out portion, and several readings were revised with the key in view
  (the first readings are in the note column). The differences are our reading of the cipher letters (k/x, p/x, i/l).
- **Not done:** the full transcription of the seven pages (about 150-200 cipher words) with the gloss and the key's
  decoding of each word; the writer (marks "J. V.", "F. M.") and the addressee.

## Credits we would ask for, if you agree

- keys of ff. 22, 24 and 49v-56: **new cipher** (key transcription), Brice Dudout (AI agents);
- the Basel letters: **new cipher with solution**, the solution being the decipherment of the time, with our key and
  the check above; **transcription** once the full pages are done;
- **Satoshi Tomokiyo** for ff. 1-20 of the volume (Cryptiana), and DECODE R2790 cited for f. 1.

## A pointer

Catalogue **2450** (Burgerbibliothek Bern, Erlach / Bernhard of Saxe-Weimar papers, main run 1637-39, "z.T. chiffriert",
not seen, no images online) is the natural place to try the Weimar key and the f. 22 key: same circle, same years, and
the f. 22 key names Basel, Bern and Herzog Bernhard. We have not seen those letters.
`candidates.json` holds one row, the Basel letters, so that they can be found in the leads.

Brice Dudout (with AI agents, Claude)
