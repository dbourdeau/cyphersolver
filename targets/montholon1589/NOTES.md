# Jerome de Montholon to the Duke of Nevers, Tours, October-November 1589 (BnF Francais 4715, nos. 27, 58, 60)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

> **Correction of 2 January 2027.** The plain French after the cipher on f. 50r, as first published here (PR #5325), was partly made up, four names of the key were wrong, and 159 of the 4,461 cipher signs, 87 of them on f. 50r, were copied wrongly. The mistakes were ours. The man who asks to be regent is most likely the Cardinal de Vendome, not the Prince de Conti (how sure this is, is said under "Key"). See "Correction of 2 January 2027" below.

## Summary

This folder covers the three bare, unglossed cipher dispatches written from Tours in late October and November 1589 by Jerome de Montholon, sieur de Perousseaux, to Louis de Gonzague, duc de Nevers, preserved in **BnF Francais 4715** (Gallica `ark:/12148/btv1b52509819x`):

- **f. 50r (no. 27, Tours, 30 October 1589):** 22 lines of bare ciphertext (1,274 tokens, 402 cipher words; 380/402 = 94.5% exact verbatim; followed by 9 clear-text lines with scattered codes excluded from cipher counts).
- **f. 81r (no. 58, Tours, 8 November 1589):** 39 lines of bare ciphertext (2,413 tokens, 685 cipher words; 671/685 = 98.0% exact verbatim), framed by a 1.5-line clear opening and 1-line clear closing.
- **f. 83r (no. 60, [Tours], November 1589, bound inverted):** 15 lines of bare ciphertext (753 tokens, 214 cipher words; 207/214 = 96.7% exact verbatim).

Across all three bare cipher blocks (**4,440 tokens**, **99 distinct signs**, **1,301 cipher words** including 12 that are an open code), **1,258 of 1,289 valued words are exact verbatim (97.6%; 1,258/1,301 = 96.7% overall)** and **4,418 of 4,425 valued units exact (99.8%)**, with **0 unmarked differences**. `docs/_replay.py` prints one word more, 1,259: it takes `expedit[i]ons` (f. 50r-21) as exact, but the signs give *expedititons*, with one `95` too many, so we count that word as a gap. Two stricter counts stand beside it:

- From the image alone, leaving out the words that hang on one of 35 signs that are doubtful on the page (they are named in the heads of the transcriptions): **1,229 of 1,301 (94.5%)**; per letter 370/402, 655/685 and 204/214.
- Without the eight codes that have no gloss (33 occurrences) and the three whose gloss is read with doubt (`~19 Lenoncourt`, `~21 prince de Conti`, `'83 intelligence`, 4 occurrences): **1,212 of 1,301 (93.2%)**.

## Prior art and credit

- **Contemporary 1589 clerks** wrote interlinear decipherments over sibling letters in the same **Vieuville-Nevers 1589 cipher** in BnF Francais 4715 (ff. 3r, 24r, 28r, 44r, 51r, 58r, 60r, 62r, 70r, 77r, 78r, 80r) and BnF Francais 3633 f. 22.
- **Satoshi Tomokiyo** (*Cryptiana*, `nevers.htm` and `BnFfr4715.htm`, 2018-2022) reconstructed the 21-letter homophonic alphabet and ~16 common-word/title codes (`'16 de` through `'48 quil`, `''11 villes`, `''76 gens de pied`, `''88 duc`, `''93 monsieur`), identified ff. 50r, 81r, and 83r as using the Vieuville-Nevers cipher, and published partial readings of f. 50r lines 1-3 (~45 words), f. 81r lines 1-16 (~250 words), and a draft of f. 83r—all with the nomenclator codes left unresolved (`'29`, `'51`, `'84`, `'87`, `'94`, `'96`, `'97`, `''41`, `''84`, `~1`, `~2`, `~5`, `~7`, `~13`, `~15`, `~19`, `~25`, `~36`, `~50`).
- **What we add:** full transcription of all 76 bare cipher lines from native-resolution Gallica scans, compared with a second full copy made without the key (`work/second_copy_2027-01-02.tsv`); expansion of the nomenclator to 58 resolved codes in `key.tsv` (47 with a gloss or from Tomokiyo, including `~2 Espagne` on f. 78r/f. 62r, `~5 Savoye` on f. 78r, `~14 Cardinal de Bourbon` on f. 62r, `~15 Vendosme` on f. 78r/f. 77r and `~50 Chancelier` on f. 78r, 3 with a doubtful gloss, 8 from context, and further sibling-attested codes noted below); the first reading of the previously unread portions of f. 50r (lines 4-22) and f. 81r (lines 17-39), along with a full reading of f. 83r (for example `ayans eu le vent` for Tomokiyo's `ayan seuleuent`, and `Chancelier et Monsieur de Sainct Germain` for `~50 r ''93`). Where we had set our own signs above his on f. 83r, `71 oche`, `faire resoul faire re` and `de preso il vous plaist`, the second copy shows that he had read the page correctly and we had not; the clerk made the slips; full English translations; mechanical replay; and statistical validation.
- **Prior-art search:** Checked upstream `targets/`, all open and closed pull requests and issues in `dbourdeau/cyphersolver`, and published online/scholarly searches for BnF fr. 4715 ff. 50, 81, 83, Montholon, and Vieuville. No earlier full reading of these three letters was found; corrections are welcome.

## How the cipher works

The **Vieuville-Nevers 1589 cipher** is a numerical homophonic nomenclator with no word spacing and four visual classes of tokens:

1. **Plain numbers and two symbols (30 signs used here):** 1- and 2-digit figures without marks represent single letters (with homophones for common vowels and consonants: `e = 23/24`, `i = 63/64`, `n = 73/74`, `r = 1/11`, `s = 83/84/S`, `u = 93/94`; `80 = qu`; inverted triangle `X = x`). Plain `71` stands twice where `70 1`, *pr*, is wanted, and plain `16` once where `'16 de` is wanted; both are kept as open signs.
2. **Single-dot numbers (`'NN`, 43 signs used here):** figures with a single dot over the first digit encode high-frequency French words in two alphabetical blocks:
   - Function words `'11`..`'52`: `'11 au`, `'14 ce`, `'16 de`, `'19 et`, `'20 est`, `'22 je`, `'24 il`, `'25 la`, `'26 le`, `'27 les`, `'28 luy`, `'29 lon`, `'30 ma`, `'31 me`, `'35 ne`, `'36 na`, `'40 ou`, `'41 par`, `'42 pour`, `'46 que`, `'47 qui`, `'48 quil`, `'49 sa`, `'50 se`, `'51 ses`, `'52 si`.
   - Common content words `'57`..`'99`: `'57 avec`, `'64 catholique`, `'65 comme`, `'74 fait`, `'75 faire`, `'78 femme`, `'83 intelligence`, `'84 jours`, `'87 Ligue`, `'94 quoy`, `'96 ruine`, `'97 rien`, `'99 vous`. Open: `'61` (*afin* fits twice), `'76`, `'80` (*guerre* fits), `'82` (*heretiques* fits).
3. **Double-dot numbers (`''NN`, 11 signs used here):** figures with two dots above encode titles, military units, and towns/provinces (`''11 ville`, `''35 Paris`, `''49 Champagne`, `''84 Cardinal`, `''88 duc`, `''93 Monsieur`; `''41`, `''51`, `''55`, `''89` and `''96` remain open).
4. **Overbarred numbers (`~NN`, 15 signs used here):** figures with a horizontal bar above encode rulers, princes, and officials (`~1 le Pape`, `~2 Espagne`, `~5 Savoye`, `~6`, `~7` and `~8 le Roy`, `~13 Navarre`, `~14 Cardinal de Bourbon`, `~15 Vendosme`, `~19 Lenoncourt`, `~21 prince de Conti`, `~36 Mayenne`, `~50 Chancelier`; `~24` and `~44` remain open).

### Worked line (`f. 83r`, line 11)

```
75 93 50 23 30 25 95  ~50               '19  ''93      '16  83 25 63 73 65 95 30 23 1 60 25 63 73
d  u  l  e  g  a  t   Chancelier        et   Monsieur  de   s  a  i  n  c  t  g  e  r m  a  i  n

25 10 23  '16  65 40 25 63 50 90  '19  25 93 50 95 1 23 83  '50  1 23 95 63 1 23 1 85 73 95  75 25
a  b  e   de   c  h  a  i  l  y   et   a  u  l  t  r e  s   se   r e  t  i  r e  r o  n  t   d  a-
```

Reading: *"du legat. Chancelier et Monsieur de Sainct Germain, abe de Chaily, et aultres se retireront da[ns peu de jours a Blois]..."*

### Additional sibling-attested codes (outside the 3 bare blocks)

Inspection of the 12 glossed sibling folios in BnF Francais 4715 also directly attested the following codes of the same 1589 key that do not occur inside the three bare cipher blocks (`'17 en`, `'33 mon`, `'39 nous`, `'43 plus`, `'44 pas`, `'79 fault`, `'92 quant`, `''37 Langres`, `''40 Chaumont`, `''45 Nevers`, `''76 gens de pied`, `~20 Cardinal de Gondi`, `~22 Soissons`, `~26 Cardinal`, `~27 Nevers`, `~29 Mercoeur`, `~34 Nemours`, `~43 Montmorency`, `~48 Aumont` or `Biron`, `~59 grand prieur`, `~71 Montholon`, `~78 la Chastre`, `~80 Rendan`; the last of these and `~20`, `~59`, `~78` from the postscript of f. 50r). They are omitted from `key.tsv` so that `key.tsv`, `distinct_symbols`, `control.py`, and `docs/_validate.py` reflect only the 99 signs occurring in the three bare transcriptions.

## What was happening

In August 1589, the assassination of King Henri III plunged France into a three-way succession crisis (BnF catalogue description of fr. 4715; standard histories of the Wars of Religion). The Protestant **Henri de Navarre (Henri IV)** claimed the throne (`~7 le Roy` / `~13 Navarre`), while the Catholic League under **Charles de Lorraine, duc de Mayenne** (`~36`) proclaimed Henri's imprisoned Catholic uncle **Charles I de Bourbon, cardinal de Bourbon** (`~14`) as "King Charles X". Meanwhile, royalist magistrates and Catholic Bourbon princes gathered at **Tours**, where Henri III had transferred the Parlement of Paris in March 1589.

These three dispatches from **Jerome de Montholon, sieur de Perousseaux** (councillor in the Conseil d'Etat and Parlement, identified in the BnF notice for no. 21 by his interlaced `M. M. I. O.` seals) to **Louis de Gonzague, duc de Nevers** (who was holding a cautious neutral stance in his duchy) capture six weeks of high-stakes diplomacy at Tours in October-November 1589 as Pope Sixtus V's legate **Cardinal Enrico Caetani** (`''84 Caietan` / `le legat`) entered France:

- **30 October 1589 (f. 50r):** With no news from Henri IV for eighteen days, Montholon reports that Sixtus V (`~1`) is rallying the Catholic League (`'87`) and Italian dukes (Ferrara, Florence, Mantua) against him, that Cardinal Caetani is coming to favour the League, and that the Parlement of Paris has decreed Henri incapable of succeeding under the Fundamental Laws and the Edict of Union. Caetani is to make some declaration for Savoy (`~5`); the Duke of Savoy has sent to the Parlement of Grenoble to make a declaration "as the King" and has put a garrison into Aix, whose soldiers have mutinied. People think that he has an understanding with the League, which has lately received 300,000 ecus and ten thousand men; they believe that the King cannot oppose the cutting of the cake. Mayenne has seized La Fere while Saint-Quentin wavers, and an unnamed claimant (`~24`, possibly Lorraine) aims to take Champagne (`''49`). He urges Nevers to confer with Caetani, who goes straight to Paris and is not addressed to Vendome, and notes that in Bordeaux official acts are still issued in the name of the late Henri III.
- **8 November 1589 (f. 81r):** Just days after Henri IV's assault on the suburbs of Paris (`leuenement de Paris`), Montholon reports a private talk with **Charles II de Bourbon, cardinal de Vendome** (`~15`, *Vendosme* in the clerk's gloss; fairly sure, not certain, see "Key" below). Vendome means to put forward his own right to the crown if Caetani refuses to absolve Henri IV. Until then he wants the legate to recognise his uncle, the captive Cardinal de Bourbon (`~14`), as King and to have himself declared **Regent**, so that Spain (`~2`), Savoy (`~5`) and the League (`'87`) do not ruin the House of Bourbon. Of the uncertain times he says that *l'on est comme l'oyseau sur la branche*, one is like the bird on the branch. He complains that Vendome is poorly advised and has chosen **Jacques Gillot** (the Gallican councillor-clerc later famous as co-author of the *Satyre Menippee*) as envoy to the Legate despite suspicions of heresy. Vendome is on bad terms with the King because of a man who is probably Lenoncourt (`~19`; the gloss is doubtful); the King has had other seals made, which he keeps with him, while Vendome holds the old ones. At the end Montholon asks Nevers to speak for the **Chancellor** (`~50`) before the Legate, and to remember why he gave up his office (`desister de sa charge`). Who is meant is not certain: the title is the clerk's; the words on the office fit Francois II de Montholon, Keeper of the Seals until after Henri III's death, and this was our first reading of the code itself.
- **November 1589 (f. 83r):** Montholon warns Nevers that the Cardinal de Vendome (`~15`) and probably **Philippe, cardinal de Lenoncourt** (`~19`; the gloss is doubtful) plan to send envoys within two days to draw Nevers publicly into their camp (`en leur barque`), and reports that the Chancellor (`~50`) and **Julien de Saint-Germain, Abbot of Chaalis** (Catherine de' Medici's confessor) intend to withdraw to Blois to avoid an impending oath demanded of the leading men.

## Blind second check and verification

- **Second full copy (2 January 2027, `work/second_copy_2027-01-02.tsv`):** three readers who saw neither the key nor our text copied all 76 lines from enlarged strips. Of the 4,461 published signs 4,280 agreed. Each difference was settled on the enlarged image. The reader who settled them was not blind: the sheets showed the decoded text beside each place. A later check of 15 of the 76 lines, chosen by lot, by readers who saw neither text nor key found no certain error in 910 signs; where the image did not decide, the sign is named as doubtful in the head of the transcription. After the correction the copies differ from the transcriptions only in those doubtful or damaged places and in dots the copiers themselves marked as uncertain. This is an independent AI check; no person has compared the signs with the scans.
- **First check, 30 December 2026 (`work/readers.tsv`), not enough:** A second agent transcribed 47 of the 76 manuscript lines (all 15 lines of f. 83r, 12 lines of f. 50r, and the 20 lines of the unread lower half of f. 81r; 2,752 cipher tokens) directly from 1-bit PNG crops with no key or prior reading. Raw exact token agreement was **2,477 / 2,752 (90.0%)** (f. 83r: 93.4%; f. 81r: 90.0%; f. 50r: 86.2%). Three genuine visual catches by Reader B were adopted (`81r-16` `noublires` with `1`, `81r-19` `catholiques` spelled out in letters, `81r-30` single `83` in `mauuais offices`). A subsequent blind audit of zoomed 1-bit strips by a cold verifier also caught four misread tokens on `f. 50r-08` (`'75 '46 50 '46 '16` = `faire quelque declaration` and `'26 '46 50` = `lequel`, closing a formerly unread cluster and two editorial marks), spotted the `f. 62r` gloss `Car. de bourbon` for `~14`, and pointed to the `f. 78r` glosses settling `~2 = Espagne` and `~5 = Savoye` (and showing that `f. 62r` line 4 glosses `~2`, not `~24`).
- **Mechanical replay (`docs/_replay.py --check`):** 1,259 / 1,289 valued words exact by the script, 1,258 by our count (97.6%; 1,258 / 1,301 = 96.7% including 12 words that are an open code; the difference is `expedit[i]ons`, f. 50r-21), 4,418 / 4,425 valued units exact (99.8%), **0 unmarked differences** (`reproduces (every difference marked)`).
- **Random-key permutation control (`control.py`, `fr-1600-letters`, N = 2,000):** real score `-1.8784` vs null mean `-4.1900` (sd `0.3483`, max `-3.1837`), **z = +6.64**, **0 / 2,000 exceed**.
- **Repository validation (`docs/_validate.py`, `fr-1600-letters`):** real `-1.875`, random keys `-4.193` (**z = +6.4**, p = 0.005, n = 200), shuffled refit `-2.831` (**z = +182.8**, n = 6), annealer power `-1.892`, **verdict: pass**.

## Transcription doubts

- f. 50r-03, `se liguer`, and f. 50r-10, `lon`: the dot over `50` and the dot over `29` are not sure (the second stands at the worn edge) - read: `'50 se`, `'29 lon`; checked: image, decode, transcription.
- f. 50r-21, `expedit[i]ons`: the signs give *expedititons*; the clerk wrote `95` once too often - read: `expedit[i]ons`; checked: image, decode, transcription; counted as a gap.
- f. 81r-01, first sign, the man whom Montholon has seen: our first text, the second copy and a third blind copy have `~25`; we changed it to `~15` because the figure is hooked like other first figures of `~15` and because line 09 comes back to *Vendosme* with a clear `~15`. The image alone does not decide, and `~25` is a code of its own on f. 70r and f. 78r, with no name we can read - read: `Vendosme`; checked: image, decode, transcription.
- f. 50r-07, after `auque`: one number struck out or corrected, not legible - read: `auque[l]`; checked: image, decode, transcription; `50` is expected.
- f. 50r-09, `dont les [..] sont mutines`: a cancelled number stands between `50` and `23 83`; `''96` is clear - read: `[..]`; checked: image, decode, transcription; some kind of soldiers.
- f. 50r-16 `aler [de]fendre`: `16` has no dot - read: `[de]`; checked: image, decode, transcription.
- f. 50r-20 and f. 83r-01, `71` for `70 1`: the 0 is not there - read: `[pr]etend`, `[pr]oche`; checked: image, decode, transcription.
- f. 81r-11, `passions`, `causent`, `sinistres`: the clerk wrote over a first number; `70`, `73` and `95` are the shapes that make words - read: as given; checked: image, decode, transcription.
- f. 81r-17, `touche [l]edit Vendosme`: `23 75 63 95`, the second number corrected (73 or 75) - read: as given; checked: image, decode, transcription.
- f. 81r-20 and 81r-32: the first bar number has a hooked 1; `~15` is kept, `~25` was seen by the second reader - read: `Vendosme`; checked: image, decode, transcription.
- f. 81r-21, `par force, l'asseure`: the mark over `25` is long and slanted; taken as the dot of `'25 la` - read: as given; checked: image, decode, transcription.
- Right edges of f. 81r lines 17, 25, 31 and 33 and of f. 83r lines 2 and 14: one or two signs faint or lost - read: `t[o]us`, `sacha[nt]`, `pres[i]dent`, `mieu[x]`, `fauoris[er]`, `contrai[n]te`; checked: image, decode, transcription.
- f. 83r-07, `de pres [o] il vous plaist`: the page has `85`, o, where *si* is wanted - read: as given; checked: image, decode, transcription; slip of the clerk.
- f. 83r-15: two groups struck out before `ouembre` (the first may be `'14 ce`) - read: omitted; checked: image, decode, transcription.
- `'61`, `'76`, `'80`, `'82`, `~24`, `~44`, `''41`, `''51`, `''55`, `''89` (and `''96`, above) - read: `[..]`; checked: image, decode, transcription; the signs are clear on the scans. `~44` has a gloss on f. 51r and on f. 70r that we cannot read (*Retz* is possible); none was found for the others.

## Correction of 2 January 2027

**What was wrong.** (1) The clear postscript of f. 50r, as published here on 30 December 2026 (PR #5325), was given as a short extract with words that are not on the page. (2) Four codes had the wrong name, three of them with the remark "glossed", which was not true. (3) The cipher signs had been copied too freely: 87 of 1,287 on f. 50r, 61 of 2,415 on f. 81r and 11 of 759 on f. 83r were wrong, left out or not on the page. Our check at the time covered 47 of the 76 lines and a few lines more, and it repeated the false gloss for `~50` on f. 50r; the rest of the signs, the clear text and the glosses were never compared with the page in full. The mistakes were ours.

**How it was corrected.** One reader who had not seen our text copied the clear French, and three others, who had not seen the key, listed every gloss over a barred or double-dotted number on f. 3r, 24r, 28r, 30r, 44r, 51r, 58r, 60r, 62r, 70r, 77r, 78r and 80r from enlarged images. Three more copied all 76 cipher lines a second time. Each difference was settled on the image, for the cipher signs by a reader who saw the decoded text beside them. This is an independent AI check; no person has compared the readings with the scans.

**Clear text.** Of the postscript, 3 phrases were not on the page or said the opposite, and about three quarters of it had been left out; the other clear lines (f. 81r) differ in 3 spellings, and their closing day, given as viii, is blotted: `[vij / viij / xij]`. The date 8 November is the catalogue's.

| Leaf | Published | On the page |
|---|---|---|
| 50r | J'ay neaumoins nouvelles de Navarre | L'on n'a aucune nouvelle de Navarre |
| 50r | le fils de garde des sceaux | le pere de ~59 [gloss: grand p(rieu)r] |
| 50r | Sy Nevers trouve le sien et prent son chemin a Nevers | Sy Nevers envoioit le prier de prendre son chemin a Nevers |

**Key.**

| Code | Published | The clerk's gloss |
|---|---|---|
| `~15` (11 places) | Conti, from context | *vendosme*, f. 78r and f. 77r |
| `~19` (2) | Soissons, "glossed f. 78r, f. 77r" | perhaps *Lenoncourt*, f. 77r and f. 78r: doubtful, two readers who did not know our text could not read it surely; *Soissons* stands over `~22`, f. 51r and f. 78r |
| `~21` (1) | princes du sang, "glossed f. 44r" | *prince de C...*, f. 44r, read as Conti |
| `~50` (2) | garde des sceaux, "glossed f. 50r" | *chan(celi)er*, twice on f. 78r; f. 50r has no `~50` |

**How sure *Vendosme* is.** Fairly sure, not certain. On f. 77r the word stands over a plain `~15`, under one bar with `~19`; on f. 78r the word is clear, but the figure could be 15 or 25. In the letter of 8 November `~15` is plain in lines 09, 17, 22, 29 and 31, and the first figure is hooked, so that 25 is possible, in lines 01, 20 and 32. The passage on the regency (line 20) has the hooked figure; the same sentence names him with the plain one in line 17. The published key had a separate row, `~25 Vendosme`, said to be glossed on f. 78r and f. 70r. It was dropped: on f. 70r the gloss over `~25` looks like another word, which we cannot read, and no sign read as `~25` is left in the three letters.

For `~50`, one reader who saw only the word, without the page, took it for *Sancy*; the clerk's *h* looks like an S, and the same two signs begin his *Champagne* on that page. A second reader, with the page, read *chancelier*.

**Signs.** The table in `work/second_copy_2027-01-02.tsv` gives each place. The ones that change the sense:

| Line | Published | On the page |
|---|---|---|
| 50r-04 | pour fauoriser, avec ce que le parlement | pour fauoriser Ligue, ce que le parlement |
| 50r-06 | c[o]auteurs de[s] se fondans dans leur arest | comme fauteurs de [..], fondans leur arest |
| 50r-08/09 | declaration pour le Pape ... led[ite] declaration [du] le Pape | declaration pour Savoye ... faire declaration comme le Roy |
| 50r-10 | que [..] qui a receu | que se n'est sans intelligence avec Ligue, qui a receu |
| 50r-11 | homes d'equipages qui pour adpartir le gateau a loy, ils croyent le Pape | homes ses jours passes, qui pour a faire partir le gateau, a quoy ils croyent le Roy |
| 50r-12 | duc de Mayne (`''88`) | [..] de Mayne (`''89`) |
| 50r-15/16 | il amene ung ministre ... sa mere a mande | il mene ung ministre ... sa mere la mande |
| 50r-19 | ne s'adresse a Vendosme | n'est adresse a Vendosme |
| 81r-16/17 | ce qui touche en [..] Vendosme, duquel le desir est que le Roy | ce qui touche [l]edit Vendosme, duquel le desir est, ou le Roy |
| 81r-33/34 | pour le mieux [..] atendant ce qui aura este a Paris | faire pour le mieu[x]. L'on est comme l'oyseau sur la branche, atendant ce qui aura este fait a Paris |
| 81r-37 | l'on le souuiene de ce qui l'a fait desister | l'on se resouuiene de ce qu'il a fait desister |

**What it touched.** The wrong name for `~15` changed the sense of the letter of 8 November: two men, Vendome and Conti, had been made of one. On f. 50r the Duke of Savoy, not the Pope, sends to Grenoble and garrisons Aix. The count goes from 1,251 of 1,281 words to 1,258 of 1,301: more words are read, but the words that had been smoothed over are now counted as gaps, and the three groups of numbers left unread before are read, two of them with a supplied letter.

## Remaining gaps

- Eleven open nomenclator codes (`'61` on f. 50r-16 and f. 81r-36; `'76`, `'80`, `~44`, `''55` on f. 50r-13; `'82` on f. 50r-06; `''89` and `''51` on f. 50r-12, the second likely Picardie; `''96` on f. 50r-09; `~24` on f. 50r-20, claimant eyeing Champagne; `''41` on f. 83r-03, a town on the Legate's route) - blocker: no-key-material; the original 1589 Vieuville-Nevers key sheet or another glossed Nevers dispatch would be needed to settle them.
- Thirty-one words where the clerk left out or changed a sign, or where the edge or a blot has taken one; each is marked with `[ ]` in the readings - blocker: needs-physical-access for the edges and the blot on f. 50r-07; for the clerk's own slips only a draft or second copy of the letters would help.
- Eight codes without a gloss (`'29 lon`, `'49 sa`, `'51 ses`, `'84 jours`, `'87 Ligue`, `'94 quoy`, `'96 ruine`, `''84 Cardinal`; 33 occurrences) - blocker: no-key-material; each rests on several occurrences and on the alphabetical order.

## Escalation

- [x] siblings: inspected 12 glossed sibling folios in BnF Francais 4715 (ff. 3r, 24r, 28r, 44r, 51r, 58r, 60r, 62r, 70r, 77r, 78r, 80r) and BnF Francais 3633 f. 22 to extract and verify every attested code of the 1589 Vieuville-Nevers cipher.
- [x] clear-pages: checked the clear-text postscript on f. 50r (lines 23-31, which glosses `~7 le Roy`, `~20 Cardinal de Gondi`, `~27 Nevers`, `~35` or `~36 du Maine`, `~59 grand prieur`, `~78 la Chastre`, `~80 Rendan`, `''35 Paris`, `''37 Langres`, `''45 Nevers` and `''49 Champagne`) and the framing clear lines of f. 81r, as well as the versos (`f. 50v`, `f. 81v`, `f. 83v`, address leaves only) to confirm no full contemporary decipherment is bound alongside the bare letters.
- [x] known-keys: applied the Vieuville-Nevers 1589 cipher reconstructed by Satoshi Tomokiyo from BnF Francais 3633 f. 22 and checked the BnF Nevers cipher-key volume (fr. 3995) inventory on Cryptiana, which does not preserve this key sheet.
- [x] print: searched Gallica, online calendars, scholarly literature on the 1589 Tours Parlement and Nevers correspondence, and Tomokiyo's *Cryptiana* (`nevers.htm`, `BnFfr4715.htm`); no full printed edition of these three Montholon letters was found.
- [x] key-rebuild: extended the nomenclator from ~16 published codes to 58 resolved codes in `key.tsv` via sibling gloss extraction (47 with a gloss or from Tomokiyo, 3 with a doubtful gloss), strict alphabetical bracketing (`'11..'52` and `'57..'99`), and cross-letter contextual checking.
- [x] retry: re-examined every unread cluster, doubtful sign, and open code on 4x 1-bit PNG crops and against the 47-line blind second reading plus cold-verifier strip audit (`work/readers.tsv`), on 2 January 2027 against a second full copy of all 76 lines (`work/second_copy_2027-01-02.tsv`), then re-ran `docs/_replay.py`, `control.py`, and `docs/_validate.py`.
