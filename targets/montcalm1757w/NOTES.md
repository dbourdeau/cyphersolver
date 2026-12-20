# Montcalm’s War code (“code W”) and the cipher texts of 4 November 1757

Status: read (written up: docs/montcalm1757w.html; the page still says "read in part" and needs re-review against the record check of 18 December 2026 below)

Class: read (read from existing decipherment; the partial key index is drawn from the same adjacent plaintext). Both declared units meet the read bar: 640 of 648 words, 427/431 and 213/217, every hole blocked from outside (record check of 18 December 2026). The key stays partial. The partial key is rebuilt from the period interlinear decipherment, and the French prose is that decipherment, transcribed and normalized. This is a source-and-key contribution, not an independent solution.

**The anonymous period clerks who deciphered these passages read them first.** Andrew Beling, with AI agents, transcribed the archival copies, rebuilt the code evidence and translated the texts in November 2026.

## Documents and limits of coverage

Service historique de la Défense (SHD, the French army archives at Vincennes), GR A1, volume 3457: Montcalm to the war minister Paulmy, Québec, 4 November 1757, pièce 179, and the attached cipher sheet, pièce 180. The copies made for the Public Archives of Canada, now Library and Archives Canada (LAC), MG4 B1 série A1, reel C-12578, preserve both the figures and the interlinear plaintext. [Letter start, frame 523](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12578/523); [cipher start, frame 525](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12578/525); [food passage, frame 530](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12578/530); [annex, frame 537](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12578/537).

Declared reading units: **all cipher extracts** of 179 (copy pp. 505–506 and 510–513, 610 groups), and **all of the cipher annex** 180 (pp. 517–518, 306 groups). The clear sections of 179 are outside the claimed text and are not described as fully transcribed. Supporting 1756–1759 letters and one page of the Lévis 1759 cipher are supplied as research evidence in `support/`, not counted as documents read here.

Each declared unit has the full figure transcription (`transcriptions/`), the period decipherment line by line (`line_by_line_*.txt`, `contemporary_*.txt`), normalized French (`reading_fr_*.txt`) and English (`translation_en_*.txt`). The texts discuss Louisbourg’s defences; the bread and meat crisis; and the defence of Québec between the Montmorency falls and the Saint-Charles. The annex also discusses planned expeditions and supplies for the western posts.

## Historical context

The cipher passages are what Montcalm hid from the clear text: an officer’s report that Louisbourg’s works “ne vaut rien”, the quarter-pound bread ration with cod and horse for beef, Vaudreuil and Bigot asking him “de vous à moi” to press the King, and, on the annex, a plan to force an English landing onto the shore between the Montmorency falls and the Saint-Charles and hold it with redoubts, lines and cannon. According to the Dictionary of Canadian Biography (W. J. Eccles on Montcalm and Vaudreuil, C. P. Stacey on Wolfe, J. F. Bosher and J.-C. Dubé on Bigot), that shore was fortified under Montcalm’s direction in 1759 and the French army held it at Beauport; Wolfe’s attack there on 31 July 1759 failed, his landing at the Anse au Foulon led to the battle on the Plains of Abraham on 13 September 1759, where Wolfe was killed and Montcalm mortally wounded, and Québec capitulated on 18 September. Louisbourg had surrendered on 26 July 1758. The 1757 sheet anticipates the 1759 Beauport line, but nothing read here shows that the 1759 works were built from it; the 1758–59 proposals of Montcalm, Lévis and others were not read, and the same biography notes that as late as March 1759 Montcalm thought Québec had little to fear from the river.

## System and key

“Code W” is our working label for the War Department numerical code, not the title of a recovered key sheet. Numbers stand for letters, syllables, words and names, without alphabetical order. `key/W_1757_attestations.tsv` indexes 318 clearly numbered groups from the 1757 cipher/decipherment pairs, keeping conflicting values and sic observations with their counts (`KEY_SCOPE.md`). `key/uncertain_digits.tsv` withholds two uncertain numbered occurrences, so that a miscopied group does not create a false homophone. The expanded 430-entry alignment table from the exploratory work is deliberately not presented as a key.

The digit rechecks corrected p. 511, 13? to 83; confirmed 886 and the problematic literal 63 on p. 517; and left two groups unsettled: p. 506, 6?0 (670 or 690: the middle stroke is open like this copyist’s 7s, though two earlier readers saw a 9) and the middle digit of p. 518, 2?5. On p. 510 the first group is a clear 159, and the copyist’s “+” stands after 139 (“toujours”), so his margin “sic pro 159 = une” means “une livre de bœuf”; the reading and translation follow the correction. Supporting p. 167 (1758) reads 60 and 83, not 670? and 13?. The 1756 group ?59 remains uncertain. Details in `DIGIT_AUDIT.md`.

Not the Vaudreuil table. Brice Dudout’s `targets/vaudreuil1760/` (with the April 1759 letters, formerly `vaudreuil1759a`–`c`, now its `cat1388/`–`cat1390/`) reads Vaudreuil’s letters to the Marine minister with the 1757 Vaudreuil numerical table, ANOM COL C11E 10 (Archives nationales d’outre-mer, colonial series), LAC sheet e001295274 (`targets/vaudreuil1760/key/key274.json`). Code W is a different code: of the 243 numbers present in both that table and our attestation index, none has the same value (checked 13 November 2026). Casgrain’s *Collection des manuscrits du maréchal de Lévis*, III (1890), p. 64 prints Paulmy’s letter of 10 April 1757 sending Montcalm “un petit chiffre”. Whether that is code W is uncertain: Paulmy offers it for a private and secret correspondence, apart from Montcalm’s ordinary letters to the war minister, while code W is used in the ordinary dispatches and is already in Montcalm’s cipher postscript of 3 November 1756 (`support/W1756-11-03_A1_3417_duplicata.txt`).

Follow-up done on 13 November 2026 by one of our AI agents (not yet rechecked by a second one): the third numerical sheet of the same volume, LAC e001295276 (`targets/vaudreuil1760/NOTES.md` says the volume holds a 1758 Montcalm table without naming the sheet; that table is sheet e001295272, not this one), was transcribed twice and compared. It is a second handwritten copy of the Vaudreuil table on e001295274 (592 of 680 cells agree) and agrees with code W on 1 of 238 shared numbers, no better than 200 shuffled tables. It is not W.

## Prior readings, editions and our contribution

- The period French decipherment is written between the lines of the archival copy. The anonymous decipherers are credited; their identity and the date of the decipherment are not asserted beyond the source.
- *Documents relative to the Colonial History of the State of New-York* (NYCD), X (1858), pp. 669–671 prints an English translation of the covering letter and omits the cipher paragraphs (“a paragraph in cipher, which is omitted”); the attached cipher sheet is also absent from that edition (`support/NYCD_omission_check.md`). We say only that this edition omits them.
- Phrase searches of the OCR of Casgrain’s Lévis collection (I–XII), Chapais 1911 and the available years of the *Rapport de l’archiviste de la province de Québec* (RAPQ, 1920–1942) found none of these passages. OCR negatives do not establish a first publication. The 1924–1927 RAPQ volumes were searched on 14 November 2026 (see the follow-up below).
- Casgrain’s edition (vol. III, 1890) also prints cipher/plain pairs of two other Montcalm codes (B and I); those tables are different systems and are not used for W.
- *Collection de manuscrits … relatifs à la Nouvelle-France* (CMNF), IV (1885), p. 153 already prints the memoir’s French prose. Its residual groups 583 878 110 103 83 give «peuples» with the 1757 values, the last word of its preceding clear sentence; that identifies a word, it does not reveal a new passage. Its 31-group footnote remains only partly resolved. [CMNF scan](https://archive.org/details/collectiondemanu04blan).

`support/research_summary.md` and `support/research_readings.md` keep the earlier exploratory record. These notes, the revised transcriptions and the digit audit supersede its older claims (320 clean entries, 13 = s, 670 = rt, confident digit readings). Supporting evidence: [1756 postscript](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12577/934), [May 1758](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12578/1022), [September 1758](https://heritage.canadiana.ca/view/oocihm.lac_reel_c12579/172), [Lévis 1759 cipher sample](https://heritage.canadiana.ca/view/oocihm.lac_reel_c10523/345).

## Remaining gaps

- Unsettled 1757 numerals, p. 506 6?0 (670 or 690, read “rt”) and p. 518 2?5 (read “em”) - blocker: needs-physical-access; the LAC copy is ambiguous and the readers disagree, so both are withheld from the key; the French originals at Vincennes would settle them.
- Conflicting 1757 values, chiefly 63 written over “s” where the usual reading is “vivres”: the sibling letters now show 63 = vivres and 83 = s throughout 1758, so this is a slip; whether the encipherer's or the copyist's - blocker: needs-physical-access (the original at Vincennes).

- The eight holes of the two readings (18 December 2026): seven small words supplied where the cipher has no group (179: [de], [des], [et]; 180: [Y], [de], [de], [et]) and the word wanting after "malheurs" on copy p. 511, where the copyist wrote "++sic" with no correction - blocker: needs-physical-access; no group stands under them in the LAC copy, so no key value can give them; only the originals at Vincennes (SHD GR A1 3457 pièces 179-180) would show whether the copy dropped figures.

- A clean held-out test of the extended table needs code W figures it has never seen. The ones known to exist are Montcalm's letters at Vincennes: SHD GR A1 3498 (23 Feb 1758, with the memoir on the limits "en chiffre") and GR A1 3540 (12 Apr 1759, piece 40; the LAC copy gives only the clear between brackets) - blocker: needs-physical-access (SHD order or visit).

Outside the declared units, and not counted as gaps in them: the clear text of the covering letter and a fuller prior-publication check (RAPQ 1924–1927 searched on 14 November 2026; other printed collections not exhausted). The full Lévis 1759 sequence is now transcribed (follow-up of 3 December 2026); its 200-group passage on Vaudreuil (copy pp. 308-310, ANOM original p. 373) that the period interlinear French does not render is decoded in part: on the original, 156 of 200 groups are read with their value unchanged, 8 as spelling variants, 12 otherwise, 20 supplied and 4 not read (follow-up of 3 December 2026). What would close it: more code W text with a decipherment, for the 22 groups without a value.

## Escalation

- [x] clear-pages: the period interlinear decipherments of both declared units located on LAC C-12578 and transcribed.
- [x] siblings (14 Nov 2026): the War ministry copies on reels C-12577 to C-12579 (1756-1759) searched again in full by
  their OCR (every frame; figure-line scan loosened to three groups a line, and a search for "chiffr", "déchiff" and
  "sic pro"), hits checked by eye. No code W letter beyond the four already in `support/` (1756, May 1758, Sept 1758;
  Lévis 1759 is on the F3 reel) and no bare W passage was found. The four were aligned with their period decipherment
  using the 1757 index: same value on 502 of 526 indexed groups (9 May 1758), 19 of 20 (1756) and 36 of 37 (September
  1758), but only 65 of 93 on Lévis's copy of 10 Nov 1759 p. 307, whose decipherment drifts against the figure lines;
  52 groups not in the 1757 index get values in a separate table, `key/W_sibling_values.tsv`.
  Two new pieces of context: d'Argenson's minute of March 1756 sending Montcalm "un chiffre", and Montcalm's letter
  of 12 Apr 1759 whose copy gives the cipher passages in clear between brackets (no figures). See "Follow-up of
  14 November 2026".
- [x] known-keys (14 Nov 2026): W (1757 index plus sibling values) compared with every French code table of 1755-1760
  held in the repository and with sheets e001295272 and e001295274: no table agrees above chance (largest: 1 exact
  agreement, against shuffled maxima of 2-3). No original W key located.
- [x] print (14 Nov 2026): RAPQ 1924-25, 1925-26 and 1926-27 found on the Internet Archive and searched, with Casgrain's
  Lévis collection I-XII and his *Montcalm et Lévis* (1891), whitespace-normalised: none prints the 4 Nov 1757 cipher
  passages or the defence-of-Québec sheet. No claim that the text is unpublished everywhere.
- [x] key-rebuild: 318 clearly numbered values indexed from the period plaintext; conflicting values and uncertain digits withheld or qualified.
- [x] retry (14 Nov 2026): both unsettled numerals looked at again on the full-size frames; neither is settled, and no
  sibling uses 670, 690 or an "em" group. The sibling letters settle the 63 conflict (63 = vivres five times in 1758,
  s = 83 eight times), so the 63 for "s" on p. 517 is a slip, not a homophone. A comparison with the French originals
  was not possible (not online).

The LAC copies supplied adjacent plaintext, so this was source alignment, not ciphertext-only cryptanalysis. Further key recovery should use the French originals (the Lévis cipher pages are now transcribed: follow-up of 3 December 2026).

## Independent recheck, 13 November 2026

A second AI agent of ours, which had not seen our conclusions, rechecked 25 table entries against the reel images (24 confirmed, 1 unsettled: the p. 506 group above) and read p. 511 and p. 517 lines 1–11 digit for digit, with no differences. It also found the p. 510 sic placement and two loose translation phrases (“out of every eight days”; “and an expedition”), now corrected. It is not a person and not an outside check.

## Internal prose review, 12 November 2026

One of our own AI agents (the coordinating model, not a person) read both complete normalized French texts against their English translations. The final clause of 179 now reads conditionally: without the provisions taken from the English, the country would have been lost. Words supplied in 180 stay marked in the English as in the French. The profile records grade A reviews limited to this prose comparison and selected digit crops; they are not an exhaustive check against the images, and not an outside or human check. The independent digit check was also by an AI reader, with the interlinear plaintext visible.

## Coverage and validation

`measure_reading.py` counts editorial holes in the two normalized French reading units, treating every unmarked word as known: **640 of 648 words unmarked** (427/431 in 179, 213/217 in 180; `reading_measurements.json`, re-run 18 December 2026; the first run gave 637 of 648, 424/431 in 179, when the glossed period spelling "bonheur" counted as three holes). This is the share of words in our edition of the period decipherment that carry no uncertainty mark. It is not cipher-group coverage and not a measure of accuracy. Until 18 December 2026 both units stayed “read in part” because of the withheld digits and source slips above; the record check of that date found that neither is a hole in the readings (see below). The French sentence checker gives 0.946 and 0.950 clean sentence shares, a different measure.

Held-out statistical validation is recorded as not applicable (`docs/_validate.py --na`): the table was built from these same period cipher/plain pairs and the prose is the existing decipherment, so a shuffled-key test would not validate an independent recovery. Testing the table on a new W ciphertext remains possible future work.

## Integration check (14 Nov 2026)

Checked when pull request #574 was integrated (round 13).

- Counts reproduced with an own script over `line_by_line_179.txt` and `line_by_line_180.txt`: 610 and 306 groups (916), 318 distinct clearly numbered groups, each present in `key/W_1757_attestations.tsv` with every value it takes in the two units; the two uncertain-digit groups are outside the index.
- Images: 118 of 118 groups sampled on the LAC reel C-12578 frames agree with the transcription (copy p. 506, all 60 groups; p. 517, lines 1 to 5, 58 groups). The p. 506 group reads more like 670 than 690 to this reader too; it stays withheld.
- Strict word count of the normalized French (a word in brackets or with a query is a hole): 427 of 433 words in 179 (98.6%) and 207 of 211 in 180 (98.1%). The contributor's count is 424 of 431 and 213 of 217. Both units are above the 95% line; the class stays "read in part" as the contributor set it while the Escalation steps below are open (siblings, known-keys, print, retry), and the folder stays `Status: in progress` with no page.
- Outcome method set to "read from existing decipherment": the clerks' decipherment between the lines is complete for both declared units, and the work here is transcribing the figures and checking the decipherment against them. The 318-group index is a by-product of the same pairs (`outcome.parts` keeps "key recovered based on adjacent plaintext" for it). No held-out test exists, and none is claimed.
- Not the Vaudreuil table: 0 of 242 numbers shared with `targets/vaudreuil1760/key/key274.json` agree (the contributor counted 243). Not code I either: `targets/montcalm1758i/results/compare_codeW.tsv`, 0 agreements. One key, one entry holds: W, I and the Vaudreuil table are three codes.
- Not rechecked here: the e001295276 comparison (its files are not in the folder), the OCR searches of the printed collections, the `support/` transcriptions.

## Follow-up of 14 November 2026 (Daniel's four open Escalation steps)

Done by our own AI agent. On 15 Nov 2026 a second AI agent of ours, not shown the conclusions, re-ran the figures
(identical) and compared ten sibling values with the reel images (all ten agree, two with the flags already recorded).
Scripts: `siblings_align.py`, `known_keys_compare.py`.

### Siblings

The earlier search (12 Nov) had run Apple Vision OCR on every frame of C-12576 to C-12580 and C-10523 and scanned for
lines of figures. That OCR was searched again: figure lines with three or more 2-3-digit groups (instead of four), two
such lines a frame, and the words "chiffr", "déchiff", "sic pro". All hits on C-12577 to C-12579 were looked at:

| Frame | Date, piece | Groups | Decipherment between the lines | Code |
|---|---|---|---|---|
| C-12577 0934 | Montcalm to d'Argenson, Montréal, 3 Nov 1756 (duplicata), cipher postscript, copy p. 779 | 27 | yes, group by group under the figures | W |
| C-12577 0869-0870 | [Doreil] to [d'Argenson], 1756, copy pp. 715-716 | (transcribed in `support/`) | yes | D, not W |
| C-12578 0525-0538 | Montcalm to Paulmy, 4 Nov 1757, pieces 179-180 (the declared units) | 916 | yes | W |
| C-12578 1022-1027 | Montcalm to Belle-Isle, Montréal, 9 May 1758, pieces 80 and 80bis | 650 | yes, word by word | W |
| C-12578 1330 | Doreil, July 1758, one line | - | yes | D |
| C-12579 0172 | Montcalm to Belle-Isle, Montréal, 9 Sep 1758, piece 65, cipher end | 46 | yes, word by word | W |
| C-12577 0276 | d'Argenson [minute] to Montcalm, Versailles, [blank] March 1756, piece 62, copy p. 124 | none | - | sends Montcalm his commission "et un chiffre dont vous pourrés vous servir lorsque vous aurés quelque chose de secret à me mander" |
| C-12579 0861 | Montcalm to [Belle-Isle], Montréal, 12 Apr 1759, A1 3540 piece 40, copy p. 75 | none | the copy writes the cipher passages in clear between brackets: margin "Les passages entre crochets sont chiffrés" | W probable, not shown |

Other hits were tables, accounts or the word "chiffre" meaning a number. So no new W cipher text and no bare W
passage on these reels; the 12 Apr 1759 letter is a known plaintext whose figures are not in the copy (original:
SHD GR A1 3540, piece 40). The March 1756 minute is the first trace of the key itself: a cipher sent by d'Argenson with
Montcalm's commission, which fits W being in use in Montcalm's postscript of November 1756 (our inference).

The 1757 index tested on the four sibling texts (`results/siblings_alignment.tsv`, `results/siblings_summary.json`;
each text aligned as a whole with its period decipherment, since these copies write it word by word):

| Text | Groups | In the 1757 index | Same value as 1757 | Not in the index |
|---|---|---|---|---|
| 3 Nov 1756 | 27 | 20 | 19 | 6 (1 uncertain digit) |
| 9 May 1758 | 650 | 526 | 502 (95.4%) | 122 (2 uncertain) |
| 9 Sep 1758 | 46 | 37 | 36 | 8 (1 uncertain) |
| Lévis, 10 Nov 1759, p. 307 only | 120 | 93 | 65 (70%) | 25 (2 uncertain) |

Most of the 1758 differences are spelling (envoy/envoi, ennemy/ennemi, u/v) or the aligner's boundaries. The lower
Lévis figure is expected from his copy, whose decipherment drifts against the figure lines (`support/`); it is not
taken as evidence for or against W there.

`key/W_sibling_values.tsv` (separate from the 1757 index) lists 52 groups the index lacks, with the value the period
decipherment gives them: accepted only when every occurrence aligns with the same stretch and the group occurs twice
or more (9 groups: 89 paix, 244 cinq, 262 projet, 294 nous, 400 h, 527 pi, 592 s, 664 dernier, 671 tre) or once
between two neighbours that agree with 1757. Some single values carry a neighbour's letters (20 "sleshollando" is
probably Hollandois, 24 "causedes", 112 "sdemandent", 274 "le Bat de la Rei[ne]", 587 "xnouvelles"); check before
use. These are the clerks' values, not a decipherment of ours.

### Known keys

`results/known_keys_compare.tsv`: W (1757 index and sibling values, 370 groups) against each French numerical table of
1755-1760 in the repository, exact agreement on shared numbers, with 200 shuffles of the other table:

| Table | Shared numbers | Exact | Shuffled mean / max |
|---|---|---|---|
| `montcalm1758i`, Marine table for Montcalm 1758, sheet e001295272 | 281 | 0 | 0.36 / 3 |
| `vaudreuil1760` (and 1759a-c), Vaudreuil table 1757, sheet e001295274 | 286 | 0 | 0.38 / 3 |
| `kerlerec1759`, Louisiana Marine code (clerks' values) | 69 | 0 | 0.15 / 2 |
| `orvilliers1759`, Guiana Navy code, keys K3 and K4 | 113, 116 | 0, 0 | 0.32 / 2-3 |
| `affry1757`, Foreign Affairs codes M, X, B, U | 197, 41, 20, 20 | 1, 0, 1, 1 (196 = M, from a single sibling value) | 0.06-0.33 / 2-3 |

None of these is W, nor a relative of it. Sheet e001295276 (a copy of e001295274) was compared on 13 Nov. The other
1755-1760 targets in the repository are not French codes (papal, Polish, Prussian, Austrian) and were not compared.

### Print

The Rapport de l'archiviste de la province de Québec for 1924-25, 1925-26 and 1926-27 are on the Internet Archive
(`rapport02queb_0`, `rapport03queb_0`, `rapport04queb_0`; 1923-24 is `rapport04queb`). Their OCR, Casgrain's
*Collection des manuscrits du maréchal de Lévis* I-XII and *Guerre du Canada 1756-1760: Montcalm et Lévis* (1891,
`guerreducanada01casgrich`, `...02casgrich`) were searched with whitespace normalised (the earlier search used OCR with
double spaces) for phrases of both units ("trois mille six cents", "six cents toises", "saut de Montmorency", "entre le
saut", "ne vaut rien", "de vous à moi", "comme à Prague", "quart de livre de pain", "neuf lieux", "4 novembre 1757",
Pontleroy). Every hit was read: none is from the 4 Nov 1757 letter or its sheet. Near misses, recorded so nobody
chases them: Lévis IV prints a memoir on the defence of Québec (date not checked) ("Dans le bassin de Beauport, depuis le Sault de
Montmorency jusqu'à la rivière Saint-Charles"), a different text; Lévis VI has "comme à Prague" about horse broth in
another letter; RAPQ 1923-24 notes a memoir "en chiffre" by Montcalm carried by Bougainville (1758-59), not this one.
HathiTrust and BAnQ were not needed. Downloads: `sources/raw/montcalm_followups_2026-11-14/` (local, hashed).

### Retry

- p. 506, the group after 654 (frame 0526, full size 4016 px): the middle digit has the long straight descender of
  this copyist's 7s ("770" in the same line) and a small closed head that his 7s lack and his 9s have. Still 670 or
  690; withheld. Neither number occurs in the 1757 index or the siblings.
- p. 518, the group read 2?5 (frame 0538): the middle digit is a z-shaped figure with a tail below the line, unlike the
  3s of "341" and "361" in the same line. This reader would say 235, but 235 = "com" on p. 511, not "em"; still
  withheld.
- 63 for "s" (p. 517): settled as a slip by the siblings (above). 139/159 at p. 510: 159 = une three times and
  139 = toujours once in May 1758, which supports the copyist's "sic pro 159".

## Follow-up of 3 December 2026: Lévis to Berryer, 10 November 1759

Andrew Beling, with AI agents. Nothing here changes the declared units 179 and 180, their readings or the 1757 index.
Files: `support/levis1759/` (run `python3 -I run_all.py` there; standard library only) and `key/W_v2_levis1759.tsv`.

**The letter.** The chevalier de Lévis to the Marine minister Berryer, "Canada 10 9bre 1759", ANOM COL F3 15
(Collection Moreau de Saint-Méry), original pages 370-375; copy for the Public Archives of Canada on LAC reel C-10523,
copy pp. 300-318, cipher on pp. 307-318 ([frame 345](https://heritage.canadiana.ca/view/oocihm.lac_reel_c10523/345)).
It reports the defeat of 13 September, the retreat, Montcalm's death and the plans for the winter. **Who read it
first:** the ministry's clerk wrote French over the figure lines; the copyist for the Public Archives of Canada copied
figures and French; H.-R. Casgrain printed the letterbook text (to Belle-Isle, 1 Nov 1759, ending "Semblable lettre à
M. Berryer") in *Lettres du chevalier de Lévis* (1889), pp. 239-249. We add the 1,454 figure groups, the test below,
values for code W, and a passage of the cipher that the clerk's French does not render.

**Transcription.** Two AI readers transcribed the figures of pp. 307-318 blind from the 4160-pixel LAC frames
(`support/levis1759/transcriptions/figures_reader_A.tsv`, `figures_reader_B.tsv`): 178 lines, 1,454 groups each,
1,269 identical. 169 of the 185 differences are one looped glyph that A read as 5 and B as 9. We read it as 5 by rule,
not group by group: the copyist writes the same form in "le 15 Octobre" (p. 318, as in Casgrain's print) and in "500
hommes" (p. 312, in the French under the figures; Casgrain has "cinq cents"). Of the other 16, 15 were settled on the
image and one (309.3.6, A 757, B 737) was marked uncertain after the test; 8 groups carry "?" in
`figures_settled.tsv` (see "Transcription doubts"). The registered test ran on
`figures_settled_heldout_2026-12-03.tsv`, which has 757 at 309.3.6 (a group with no value in the 1757 index, so the
score does not depend on it). `gloss_A_frozen.tsv` is reader A's transcription of the French under the figures; a
cold check compared 24 of its lines with the images and found spelling variants only.

**Registered held-out test: failed.** We froze the 1757 index unchanged (`key/W_1757_attestations.tsv`, SHA-256
7b6d9209...), a scorer and a pass mark, and stamped the manifest's hash with FreeTSA (RFC 3161) at 06:29:02 UTC on
3 Dec 2026 (`support/levis1759/heldout_2026-12-03/`). The token proves when the plan existed. That the transcriptions
were made after it rests on local file times (protocol 01:28 EST; reader files 01:30-01:41; run 01:43). Before the
freeze, the agent had looked at copy pp. 309 and 318 to plan the crops (p. 309 at 01:24 EST), without decoding.
Measure: for each copy page 308-317, the decode of its figures against the French under them (difflib ratio, a-z only),
weighted by length (p. 318 has no French under its 20 groups and gets no score); 1000 shuffled tables. Pass mark: 0.55
and at least the best control plus 0.20. One run: **0.2997, best control 0.2458: failed.** Cause, found after the run:
from p. 308 the French under the figures runs ahead of them, by about three lines on p. 308 and by more than a page from
p. 309, so the page-by-page comparison set each page's figures against another page's French. The protocol had assumed
that figures and French stay on the same page, as they do on p. 307 (the calibration page, 0.6667). The failure is a
fault of the measure; it neither shows nor rules out that the letter is in code W.

**Post hoc, not a pass.** Scored over pp. 308-318 as one text, the same frozen index gives 0.639 against shuffled
tables averaging 0.129, best 0.195 (200 controls; `results/posthoc_whole_text.json`). This measure was chosen after
the failure. It supports, but does not show, that the letter is in code W.

**A passage the French does not render.** The drift has a cause. From copy p. 308 line 13 group 4 to p. 310 line 5
group 2 (200 groups; on the original, ANOM F3 15 p. 373, viewer image 645, figure lines 1.6 to 18.4) the figures decode
with the 1757 index to a passage on Vaudreuil, while the French over them, on the original and in the copy, goes on
with the letterbook text ("en attendant les secours ... Je compte être bien secondé par M. de Bourlamaque"). So the
interlinear French renders the clear despatch, not these figures; whether the ministry deciphered them elsewhere was
not checked. The groups on either side are letterbook text.

**The passage on the original (`support/levis1759/original_2026-12-03/`).** We froze code W v2 as it stood (1757
index plus `key/W_v2_levis1759.tsv`) with a protocol and a FreeTSA stamp (11:41:07 UTC, 3 Dec 2026) before opening the
original at full resolution. A fresh blind AI reader (reader C), who had seen neither the key, our readings nor the
LAC transcription, transcribed the 19 figure lines of p. 373 from ANOM's full-resolution images; the agent that knew the key settled every
group on the image, with reader C's transcription kept beside it. Over the same 222 groups the LAC copy differs from the settled original in 6 (the copyist read
this clerk's 5 as 4 three times, his open 3 as 0 twice, an 8 as 6 once), the original settles 2 groups the copy left
uncertain, and 3 digits stay unsettled. Decoded with
the frozen table, 178 of the 200 groups have a value. **156 of 200 (0.78) are read with their value unchanged, 8 more as
spelling or sound variants, 12 are read otherwise (each listed), 20 are supplied and 4 are not read** (`reading_annotation.txt`). The valued groups spell
the judgement: "j'ai toujours été très bien avec luy ... mais par la place que j'o[cu]pe je ne puis, Monsei[g]neur, me
dis[pens]er de vous faire [connaî]tre le [car]actère du gouvern[eur] ... [ses] intentions [sont] bonnes, mais [il] est
sans talents pour la guerre, sans [ferme]té ..., et peu de portée dans l'esprit ... il n'y [a] [rien] que je ne fasse au
monde pour le porter à agir pour le bien [de la] colonie". The text, the English and every departure are in
`support/levis1759/PASSAGE_308-310.md`. This is decoded in part, not read: the supplied words are guesses and no
person has checked the reading.

**Print.** The passage, or its substance in Lévis's words, was not found in print (Casgrain I-XII, his *Montcalm et
Lévis* of 1891, the 1887 and 1899 calendars, RAPQ 1920-42, NYCD X, Doughty, the Dictionary of Canadian Biography,
Internet Archive full text; RAPQ after 1942, Google Books and Gallica not searched). No clear text by Lévis gives a crib
for its critical clauses; partial parallels and Bougainville's cipher "M. de Vaudreuil, connu sans talent" (18 Mar
1759, Casgrain III p. 104) are in `support/levis1759/CHECKS_2026-12-03.md`.

**Code W v2 (`key/W_v2_levis1759.tsv`).** The letter's figures were aligned with the French as one text (banded dynamic
programming seeded with the 1757 index, `scripts/align_w2.py`), leaving out lines 308.14-310.4 (193 groups; the
passage above plus a few letterbook groups). The French is the clear despatch, not a group-by-group decipherment (it
writes "M. l'Intendant" where the figures spell "M. Bigot"), so only values whose occurrence sits between two 1757
groups that match the French are kept (`grade_w2.py`); three long spans were rejected on review (`select_v2.py`). Of
the 166 groups of the letter not in the 1757 index, 154 occur in the aligned text. 62 get a value: 14 with several
witnesses (7 from two or more places in this letter, 7 also in the 1756-58 sibling values of 14 Nov 2026, counting only
sibling occurrences outside this letter) and 48 with a single witness; where other, unanchored occurrences of the same
group align differently, the grade says how many (25 groups). Two are in conflict and get none (24: "use" here,
"causedes" in May 1758; 411: "fer" here, "ferme" in May 1758). The other groups stay unsettled, with their evidence, in
`support/levis1759/results/W_v2_unsettled.tsv`. With the sibling values, the extended table (1757 index plus
`key/W_v2_levis1759.tsv`) has 417 groups. These additions come after the test and are not covered by it. A clean test
needs code W figures the table has never seen: Montcalm's letters at Vincennes, SHD GR A1 3498 (23 Feb 1758) and
GR A1 3540 (12 Apr 1759), not found online.

**Also checked (3 Dec 2026).** The Lévis papers on Héritage (MG18 K8, reels C-362 to C-365 and C-929, 4,155 frames)
were paged for cipher by an AI agent (thumbnails, then full size for every flag); the only cipher found is three Marine
letters to Montcalm in code I (C-363 frames 768-773 and 799-801), which Casgrain III prints. No other code W text was
found in the frames paged. Record: `support/levis1759/CHECKS_2026-12-03.md`.

## Record check against the read bar, 18 December 2026

Done by one of our AI agents (Claude Opus 5.5), from the files only; no image was opened and no person has checked it. Nothing in the transcriptions, readings, translations or key changes.

- **The count.** `python3 measure_reading.py` on main 23c633451a gives 427 of 431 words in 179 and 213 of 217 in 180: 640 of 648, 0.988. The first run's 424 of 431 counted "de bonheur [= de bonne heure]" as three holes. "Bonheur" is one group (744), written so by the clerk, a period spelling of "bonne heure"; the gloss gives its sense, and `research/reading_audit/v2_score.py` has read a glossed value as read since 16 November 2026.
- **What the holes are.** In 179, [de], [des] and [et]; in 180, [Y], [de], [de] and [et]: each a small word with no group under it in the copy (`line_by_line_*.txt`), so no key value could give it. The eighth is the word wanting after "malheurs" on copy p. 511, where the copyist's "++sic" stands with no correction. All eight are blocked: only the originals at Vincennes would show whether the copy dropped figures.
- **What kept the class partial, and why it does not now.** The contributor kept both units "read in part" for the two withheld numerals and the source slips; the integration of 14 November 2026 kept the class while four Escalation steps were open. Those steps were done the same day (siblings, known keys, print, retry; see the follow-up below). The two numerals, 6?0 and 2?5, are withheld from the key, but the words they stand in ("rt" and "em" in the clerk's French) are given by the period decipherment, so they are not holes in the readings. The 63 written for "s" is a slip that the siblings settle. The held-out test is a test of the key, which stays partial and is recorded apart (`outcome.key`).
- **The four conditions of the read bar.** (1) 0.991 and 0.982, measured from the reading files. (2) No gap untried: every Escalation step is done, and each remaining item needs the originals at Vincennes. (3) Every document covered: the target's documents are the two declared units, all cipher extracts of pièce 179 and all of the annex 180, and both are read. The Lévis letter of 10 November 1759 in `support/` was added as key evidence and stays outside the declared documents; its 200-group passage on Vaudreuil is decoded in part and does not count either way. (4) What stays open is two numerals, a slip and eight omitted or wanting words, all blocked from outside. So the class is read; the key is partial.
- **For the maintainers.** Whether the Lévis 1759 passage should stay support material in this folder, or be a document of its own (a target or a lead), is their call. If they count it as a document of this target, the class goes back to read in part.

## Transcription doubts

For the 1757 units see `DIGIT_AUDIT.md` and "Remaining gaps". For the Lévis 1759 figures (`support/levis1759/`),
groups left with "?" in `transcriptions/figures_settled.tsv`, each looked at on the LAC frame (decode not used to
settle them):
- 307.10.4 `1?9` (A 189, B 199); 309.3.3 `?23` (A 423, B ?23; first digit an odd 4-like form); 309.3.6 `7?7` (A 757,
  B 737; middle digit flat-topped; 737 = "place" in the 1757 index would give "par la place que j'occupe");
  311.5.1 `?85` (A ?85, B 185); 313.5.1 `?49` (A 549, B ?49); 314.4.9 `5?0` (A 5?0, B 580); 316.3.6 `10?` (A 105,
  B 103); 316.7.7 `42?` (A 422, B 423).
- The looped glyph read as 5 by rule in 169 places (see "Transcription").
- On the ANOM original (`support/levis1759/original_2026-12-03/figures_original_settled.tsv`, image 645, settled by
  eye on the image, reader C's blind transcription beside it): 3.7 `77?` (copy 777, reader C 774; a dot between the
  second 7 and the last digit); 8.10 `2?8` (copy 278, reader C 218); 13.4 `88?` (copy 880, reader C 8?2; ink blot).
  The original settles the copy's 309.3.3 as 523 and 309.3.6 as 737.
