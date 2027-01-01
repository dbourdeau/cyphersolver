# Jerome de Montholon to the Duke of Nevers, Tours, October-November 1589 (BnF Francais 4715, nos. 27, 58, 60)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

This folder covers the three bare, unglossed cipher dispatches written from Tours in late October and November 1589 by Jerome de Montholon, sieur de Perousseaux, to Louis de Gonzague, duc de Nevers, preserved in **BnF Francais 4715** (Gallica `ark:/12148/btv1b52509819x`):

- **f. 50r (no. 27, Tours, 30 October 1589):** 22 lines of bare ciphertext (1,287 tokens, 390 cipher words; 370/390 = 94.9% exact verbatim; followed by 9 clear-text lines with scattered codes excluded from cipher counts).
- **f. 81r (no. 58, Tours, 8 November 1589):** 39 lines of bare ciphertext (2,415 tokens, 674 cipher words; 665/674 = 98.7% exact verbatim), framed by a 1.5-line clear opening and 1-line clear closing.
- **f. 83r (no. 60, [Tours], November 1589, bound inverted):** 15 lines of bare ciphertext (759 tokens, 217 cipher words; 216/217 = 99.5% exact verbatim).

Across all three bare cipher blocks (**4,461 tokens**, **89 distinct signs**, **1,281 cipher words** including 4 open-code occurrences), `docs/_replay.py` reproduces **1,251 of 1,277 valued words exact verbatim (98.0%; 1,251/1,281 = 97.7% overall)** and **4,411 of 4,457 valued units exact (99.0%)**, with **0 unmarked differences**. Excluding the 9 nomenclator codes deduced from bare-text context and alphabetical/protocol structure (37 token occurrences, 36 exact reading words; `'96 ruine[r]` on f. 50r-03 is already marked), the strictly image/gloss-attested count is **1,215 of 1,281 words (94.8%)**.

## Prior art and credit

- **Contemporary 1589 clerks** wrote interlinear decipherments over sibling letters in the same **Vieuville-Nevers 1589 cipher** in BnF Francais 4715 (ff. 3r, 24r, 28r, 44r, 51r, 58r, 60r, 62r, 70r, 77r, 78r, 80r) and BnF Francais 3633 f. 22.
- **Satoshi Tomokiyo** (*Cryptiana*, `nevers.htm` and `BnFfr4715.htm`, 2018-2022) reconstructed the 21-letter homophonic alphabet and ~16 common-word/title codes (`'16 de` through `'48 quil`, `''11 villes`, `''76 gens de pied`, `''88 duc`, `''93 monsieur`), identified ff. 50r, 81r, and 83r as using the Vieuville-Nevers cipher, and published partial readings of f. 50r lines 1-3 (~45 words), f. 81r lines 1-16 (~250 words), and a draft of f. 83r—all with the nomenclator codes left unresolved (`'29`, `'51`, `'84`, `'87`, `'94`, `'96`, `'97`, `''41`, `''84`, `~1`, `~2`, `~5`, `~7`, `~13`, `~15`, `~19`, `~25`, `~36`, `~50`).
- **What we add:** full transcription of all 76 bare cipher lines from native-resolution Gallica scans (with a 47-line blind second check and cold-verifier 1-bit strip audit in `work/readers.tsv`); expansion and direct manuscript attestation of the nomenclator to 57 resolved codes in `key.tsv` (48 directly gloss-attested, including `~2 Espagne` on f. 78r/f. 62r, `~5 Savoye` on f. 78r, and `~14 Cardinal de Bourbon` on f. 62r, plus 9 bare-context codes and 16 additional sibling-attested codes noted below); the first reading of the previously unread portions of f. 50r (lines 4-22) and f. 81r (lines 17-39), along with corrected readings of f. 83r (for example, `proche` for Tomokiyo's `71 oche`, `fait resouldre` for `faire resoul faire re`, `de pres si il vous plaist` for `de preso il vous plaist`, `ayans eu le vent` for `ayan seuleuent`, and `garde des sceaux et Monsieur de Sainct Germain` for `~50 r ''93`); full English translations; mechanical replay; and statistical validation.
- **Prior-art search:** Checked upstream `targets/`, all open and closed pull requests and issues in `dbourdeau/cyphersolver`, and published online/scholarly searches for BnF fr. 4715 ff. 50, 81, 83, Montholon, and Vieuville. No earlier full reading of these three letters was found; corrections are welcome.

## How the cipher works

The **Vieuville-Nevers 1589 cipher** is a numerical homophonic nomenclator with no word spacing and four visual classes of tokens:

1. **Plain numbers and two symbols (28 signs used here):** 1- and 2-digit figures without marks represent single letters (with homophones for common vowels and consonants: `e = 23/24`, `i = 63/64`, `n = 73/74`, `r = 1/11`, `s = 83/84/S`, `u = 93/94`; `80 = qu`; inverted triangle `X = x`).
2. **Single-dot numbers (`'NN`, 38 signs used here):** figures with a single dot over the first digit encode high-frequency French words in two alphabetical blocks:
   - Function words `'11`..`'52`: `'11 au`, `'14 ce`, `'16 de`, `'19 et`, `'20 est`, `'22 je`, `'24 il`, `'25 la`, `'26 le`, `'27 les`, `'28 luy`, `'29 lon`, `'30 ma`, `'31 me`, `'35 ne`, `'36 na`, `'40 ou`, `'41 par`, `'42 pour`, `'46 que`, `'47 qui`, `'48 quil`, `'49 sa`, `'50 se`, `'51 ses`, `'52 si`.
   - Common content words `'57`..`'99`: `'57 avec`, `'64 catholique`, `'65 comme`, `'71 dit`, `'74 fait`, `'75 faire`, `'84 jours`, `'87 Ligue`, `'94 quoy`, `'96 ruine`, `'97 rien`, `'99 vous`.
3. **Double-dot numbers (`''NN`, 9 signs used here):** figures with two dots above encode titles, military units, and towns/provinces (`''11 ville`, `''35 Paris`, `''49 Champagne`, `''76 gens de pied`, `''84 Cardinal`, `''88 duc`, `''93 Monsieur`; `''41` and `''51` remain open).
4. **Overbarred numbers (`~NN`, 14 signs used here):** figures with a horizontal bar above encode rulers, princes, and officials (`~1 le Pape`, `~2 Espagne`, `~5 Savoye`, `~7 le Roy`, `~13 Navarre`, `~14 Cardinal de Bourbon`, `~15 Conti`, `~19 Soissons`, `~21 princes du sang`, `~25 Vendosme`, `~36 Mayenne`, `~50 garde des sceaux`; `~24` and `~44` remain open).

### Worked line (`f. 83r`, line 11)

```
75 93 50 23 30 25 95  ~50               '19  ''93      '16  83 25 63 73 65 95 30 23 1 60 25 63 73
d  u  l  e  g  a  t   garde des sceaux  et   Monsieur  de   s  a  i  n  c  t  g  e  r m  a  i  n

25 10 23  '16  65 40 25 63 50 90  '19  25 93 50 95 1 23 83  '50  1 23 95 63 1 23 1 85 73 95  75 25
a  b  e   de   c  h  a  i  l  y   et   a  u  l  t  r e  s   se   r e  t  i  r e  r o  n  t   d  a-
```

Reading: *"du legat, garde des sceaux et Monsieur de Sainct Germain, abe de Chaily, et aultres se retireront da[ns peu de jours a Blois]..."*

### Additional sibling-attested codes (outside the 3 bare blocks)

Inspection of the 12 glossed sibling folios in BnF Francais 4715 also directly attested the following codes of the same 1589 key that do not occur inside the three bare cipher blocks (`'17 en`, `'33 mon`, `'39 nous`, `'43 plus`, `'44 pas`, `'79 fault`, `'92 quant`, `''37 Langres`, `''40 Chaumont`, `''45 Nevers`, `~26 Cardinal`, `~27 Nevers`, `~29 Mercoeur`, `~34 Nemours`, `~38 la Chastre`, `~71 Montholon`). They are omitted from `key.tsv` so that `key.tsv`, `distinct_symbols`, `control.py`, and `docs/_validate.py` reflect only the 89 signs occurring in the three bare transcriptions.

## What was happening

In August 1589, the assassination of King Henri III plunged France into a three-way succession crisis (BnF catalogue description of fr. 4715; standard histories of the Wars of Religion). The Protestant **Henri de Navarre (Henri IV)** claimed the throne (`~7 le Roy` / `~13 Navarre`), while the Catholic League under **Charles de Lorraine, duc de Mayenne** (`~36`) proclaimed Henri's imprisoned Catholic uncle **Charles I de Bourbon, cardinal de Bourbon** (`~14`) as "King Charles X". Meanwhile, royalist magistrates and Catholic Bourbon princes gathered at **Tours**, where Henri III had transferred the Parlement of Paris in March 1589.

These three dispatches from **Jerome de Montholon, sieur de Perousseaux** (councillor in the Conseil d'Etat and Parlement, identified in the BnF notice for no. 21 by his interlaced `M. M. I. O.` seals) to **Louis de Gonzague, duc de Nevers** (who was holding a cautious neutral stance in his duchy) capture six weeks of high-stakes diplomacy at Tours in October-November 1589 as Pope Sixtus V's legate **Cardinal Enrico Caetani** (`''84 Caietan` / `le legat`) entered France:

- **30 October 1589 (f. 50r):** With no news from Henri IV for eighteen days, Montholon reports that Sixtus V (`~1`) is rallying the Catholic League (`'87`) and Italian dukes (Ferrara, Florence, Mantua) against Henri IV while favoring Spain (`~2`) and Savoy (`~5`), that the Parlement of Paris has decreed Henri incapable of succeeding under the Fundamental Laws and Edict of Union, that Cardinal Caetani is to issue a papal declaration sent to the Parlement of Grenoble while Aix's garrison mutinies, that Mayenne has seized La Fere while Saint-Quentin wavers, and that an unnamed claimant (`~24`, possibly Lorraine) aims to take Champagne (`''49`). He urges Nevers to confer with Caetani and notes that Bordeaux still issues official acts in the name of the late Henri III.
- **8 November 1589 (f. 81r):** Just days after Henri IV's assault on the suburbs of Paris (`leuenement de Paris`), Montholon reports a private talk with **Charles II de Bourbon, cardinal de Vendome** (`~25`), who plans to assert his own claim to the crown if Caetani refuses to absolve Henri IV. Montholon then unveils the competing succession strategy of **Francois de Bourbon, prince de Conti** (`~15`, eldest Catholic Bourbon prince at Tours): recognizing the captive Cardinal de Bourbon (`~14`) as King and having Conti declared **Regent** to block Spain (`~2`), Savoy (`~5`), and the League (`'87`) from ruining the House of Bourbon. Montholon complains that Conti is poorly advised and has chosen **Jacques Gillot** (the Gallican councillor-clerc later famous as co-author of the *Satyre Menippee*) as envoy to the Legate despite suspicions of heresy. At the end of the letter, Montholon reports that Henri IV has had new royal seals made (`a le Roy fait daultres sceaux`) and asks Nevers to vouch before the Legate for **Francois II de Montholon**, the former Keeper of the Seals (`~50 garde des sceaux`), who had resigned his office (`desister de sa charge`) after Henri III's death.
- **November 1589 (f. 83r):** Montholon warns Nevers that Conti (`~15`) and his brother **Charles de Bourbon, comte de Soissons** (`~19`) plan to send envoys within two days to draw Nevers publicly into their camp (`en leur barque`), and reports that the former Keeper of the Seals (`~50`) and **Julien de Saint-Germain, Abbot of Chaalis** (Catherine de' Medici's confessor) intend to withdraw to Blois to avoid an impending oath demanded of the leading men.

## Blind second check and verification

- **Blind second reader and cold verification (`work/readers.tsv`):** A second agent transcribed 47 of the 76 manuscript lines (all 15 lines of f. 83r, 12 lines of f. 50r, and the 20 lines of the unread lower half of f. 81r; 2,752 cipher tokens) directly from 1-bit PNG crops with no key or prior reading. Raw exact token agreement was **2,477 / 2,752 (90.0%)** (f. 83r: 93.4%; f. 81r: 90.0%; f. 50r: 86.2%). Three genuine visual catches by Reader B were adopted (`81r-16` `noublires` with `1`, `81r-19` `catholiques` spelled out in letters, `81r-30` single `83` in `mauuais offices`). A subsequent blind audit of zoomed 1-bit strips by a cold verifier also caught four misread tokens on `f. 50r-08` (`'75 '46 50 '46 '16` = `faire quelque declaration` and `'26 '46 50` = `lequel`, closing a formerly unread cluster and two editorial marks), spotted the `f. 62r` gloss `Car. de bourbon` for `~14`, and pointed to the `f. 78r` glosses settling `~2 = Espagne` and `~5 = Savoye` (and showing that `f. 62r` line 4 glosses `~2`, not `~24`).
- **Mechanical replay (`docs/_replay.py --check`):** 1,251 / 1,277 valued words exact (98.0%; 1,251 / 1,281 = 97.7% including 4 open-code occurrences), 4,411 / 4,457 valued units exact (99.0%), **0 unmarked differences** (`reproduces (every difference marked)`).
- **Random-key permutation control (`control.py`, `fr-1600-letters`, N = 2,000):** real score `-1.8897` vs null mean `-4.2726` (sd `0.3759`, max `-3.1142`), **z = +6.34**, **0 / 2,000 exceed**.
- **Repository validation (`docs/_validate.py`, `fr-1600-letters`):** real `-1.888`, random keys `-4.275` (**z = +7.3**, p = 0.005, n = 200), shuffled refit `-2.859` (**z = +145.4**, n = 6), annealer power `-1.891`, **verdict: pass**.

## Transcription doubts

- `50 73 20 85 1 25 73 83 84 85 73 75` (f. 50r-10, between `que` and `qui a receu`) - read: `[..]`; checked: image, decode; dense run of digits likely naming a foreign commander or financier, left unread pending a clearer copy.
- `25 60 25 63 83 84 73` and `83` (f. 50r-13/14, around `de le faire` and `princes du sang`) - read: `[..]`; checked: image, decode, transcription; damaged/cramped transition at the left margin of line 14, left unread.
- `63 83` (f. 81r-17, between `touche en` and `Conti`) - read: `[..]`; checked: image, decode, transcription; two cramped figures at the left margin, left unread.
- `20 85 50 85 90 83 23 25 93 93 1 50 25 10 25 73 85 40 23` (f. 81r-34, between `pour le mieux` and `atendant`) - read: `[..]`; checked: image, decode, transcription; decodes `foloyseauurlabanohe`, confirmed on the enlarged 1-bit crop and by blind Reader B, likely containing an encipherer slip or obscure place/personal reference, left unread.
- `~24`, `~44`, `''41`, `''51` (f. 50r-12/13/20, f. 83r-03) - read: `[..]`; checked: image, decode, transcription; digits and diacritic marks are clear on the scans, but no contemporary gloss for these four code numbers was found on the 12 inspected sibling folios.
- Crossed-out day number (f. 83r-15, between `'14` `Ce` and `nouembre`) - read: omitted; checked: image, decode, transcription; struck out in ink on the manuscript and omitted from the cipher token count.

## Remaining gaps

- Four open nomenclator codes (4 occurrences total: `~24` on f. 50r-20, claimant eyeing Champagne, possibly Lorraine; `~44` on f. 50r-13; `''51` on f. 50r-12, likely Picardie; `''41` on f. 83r-03, a town on the Legate's route) - blocker: no-key-material; none appeared with an interlinear gloss on the 12 sibling folios inspected in BnF Francais 4715, and the original 1589 Vieuville-Nevers key sheet or another glossed Nevers dispatch would be needed to settle them.
- Five short illegible or corrupted digit clusters (3 on f. 50r lines 10, 14; 2 on f. 81r lines 17, 34) - blocker: needs-physical-access; ink on the native-resolution Gallica scans is cramped, blotted, or contains an encipherer slip (`foloyseauurlabanohe` on f. 81r-34), so physical inspection of the manuscript or a contemporary draft copy would be needed.
- Nine bare-context nomenclator codes (`'29 lon`, `'49 sa`, `'51 ses`, `'84 jours`, `'87 Ligue`, `'94 quoy`, `'96 ruine`, `''84 Cardinal`, `~15 Conti`; 37 token occurrences, 36 exact reading words) - blocker: no-key-material; all 9 are constrained by multiple bare occurrences plus strict alphabetical or Bourbon succession ordering, but lack a direct contemporary interlinear gloss on the inspected sibling folios, which the original key sheet would supply.

## Escalation

- [x] siblings: inspected 12 glossed sibling folios in BnF Francais 4715 (ff. 3r, 24r, 28r, 44r, 51r, 58r, 60r, 62r, 70r, 77r, 78r, 80r) and BnF Francais 3633 f. 22 to extract and verify every attested code of the 1589 Vieuville-Nevers cipher.
- [x] clear-pages: checked the clear-text postscript on f. 50r (lines 23-31, which directly glosses `~50 garde des sceaux`, `~7 le Roy`, `''35 Paris`, `''49 Champagne`, `''37 Langres`, `''45 Nevers`, `~27 Nevers`, and `~38 la Chastre`) and the framing clear lines of f. 81r, as well as the versos (`f. 50v`, `f. 81v`, `f. 83v`, address leaves only) to confirm no full contemporary decipherment is bound alongside the bare letters.
- [x] known-keys: applied the Vieuville-Nevers 1589 cipher reconstructed by Satoshi Tomokiyo from BnF Francais 3633 f. 22 and checked the BnF Nevers cipher-key volume (fr. 3995) inventory on Cryptiana, which does not preserve this key sheet.
- [x] print: searched Gallica, online calendars, scholarly literature on the 1589 Tours Parlement and Nevers correspondence, and Tomokiyo's *Cryptiana* (`nevers.htm`, `BnFfr4715.htm`); no full printed edition of these three Montholon letters was found.
- [x] key-rebuild: extended the nomenclator from ~16 published codes to 57 resolved codes in `key.tsv` via sibling gloss extraction (48 directly gloss-attested, including `~2 Espagne` on f. 78r/f. 62r, `~5 Savoye` on f. 78r, and `~14 Cardinal de Bourbon` on f. 62r), strict alphabetical bracketing (`'11..'52` and `'57..'99`), Bourbon succession ordering (`~13..~19`), and cross-letter contextual checking.
- [x] retry: re-examined every unread cluster, doubtful sign, and open code on 4x 1-bit PNG crops and against the 47-line blind second reading plus cold-verifier strip audit (`work/readers.tsv`), then re-ran `docs/_replay.py`, `control.py`, and `docs/_validate.py`.
