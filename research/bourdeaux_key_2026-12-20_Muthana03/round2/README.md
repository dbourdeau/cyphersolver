# Bourdeaux, Berlin 1806–07 (NA 2.01.08 inv. 260): key extension, round 2

Round 2 of this folder (round 1 is `../README.md`), 20 Dec 2026, by Muthana03 with Claude Code (Opus 5.5 and subagents); no person has checked it. File paths are relative to this folder; the round-1 inputs it reuses are in `../data/` and `../report/` (run the tools from a copy that has both). Images are not included.

## 0. What changed since round 1

* **14 cipher/clear pairs added** (all of the untranscribed pairs left in round 1 §5): **4,802 cipher groups** transcribed by eye (137 marked `?`, 2.9 %), plus the 14 clerk copies (3,360 scored clear words). The witness base goes from 6 to **20 despatches**, and from 2,893 to **7,695 groups**.
* **Strong entries** (seen agreeing in ≥2 despatches, or agreeing with the 1808 table): **303 → 516**. Of these, **224 → 436** are not in `applied_key.tsv`. By round 1's class definition (aligned-multi + aligned+1808): 326 → 530. 222 of the 436 were not strong in round 1.
* **Held-out validation** (leave one despatch out, now 20 folds): word precision of the strong key **0.778 → 0.775** (unchanged). Share of the clear words decoded **43 % → 51 %**, correctly decoded words **34 % → 40 %** of the clear text. Groups never seen in the training key **25 % → 12.5 %**. Permuted-key control maximum 0.21–0.29 (before: 0.27–0.33).
* **Blind test of round 1.** The 14 new despatches were unseen by round 1, so the round-1 key decoding them is a true blind test. Strong key: precision 0.778 on 1,529 decoded words, against 0.832 on 757 words for the 1808 HIGH table. So round 1's claim of about 3/4 precision holds out of sample.
* **1808 St Petersburg letters.** On N° 10 (the 1808 held-out letter), the Berlin strong key decodes **151 words at 0.768 (about 116 correct)**. The 1808 HIGH table decodes 72 at 0.889 (64 correct); round 1 decoded 125 at 0.784 (98 correct). It reads more of the letter, at lower precision; see §4d. `targets/bourdeaux1808` contains **no uncopied letter**: all three letters there have clear copies. So "better than the 1808 table" is measured on those three letters against their copies.
* **Corrections to the round-1 §5 survey:**
  * 0540R–0543R is **94/1807**, which is already a repo target, not a new pair.
  * 49/1807 starts on **0377R**, not 0378L.
  * 62/1807 starts on **0423R** (not listed in round 1).
  * 0427R is a separate clear letter (N° 63).
  * The despatch at 0176 is **N° 94 of 21 Oct 1806**.
* **Round-1 open point resolved:** for `865`, a new witness (68/1806, *Samedi*) supports the existing key value *samedi* against round 1's single *seroit*.
* **Tools:** `tools/pipeline.py` generalises alignment, consolidation, leave-one-out and the blind test to any number of pairs. `tools/cmp1808.py` runs the 1808 comparison and `tools/summarize.py` builds the before/after table. `tools/bands.py` and `tools/bands_p152.py` crop line bands. The aligner (`align.py`), consolidation rule (`consolidate.py`) and scorer are **unchanged** from round 1. Re-running round 1's leave-one-out with the new driver reproduces the round-1 figures exactly (`report/ho_round1_reproduced.tsv`).

## 1. System

Unchanged from round 1 §1. This is a French nomenclator: groups of 1–3 digits with a superscript section mark (`~` A–D, `"` D–I, `v` I–O, unmarked O–S, `:` S–V, `+` names/titles, `=` rare). Frequent words have homophones. There are about 1.4–1.5 groups per word, and a null preamble of about 8–15 groups and a null tail of about 13–20 groups. The new pairs show the same layout. A second cipher sheet is often filed *after* the clerk copy and ends with the signature.

## 2. Positive control

Same as round 1. `bourdeaux1808/dudout/inv319-fr/scripts/mesure_fr.py` (LCS of decoded words against the clear ÷ decoded words; permuted-key controls, seed 1808). The 1808 HIGH table reproduces 0.8302 (57/1806) and 0.8065 (94/1807). It also reproduces 0.8889 / 72 words on 1808 N° 10, the published held-out figure.

## 3. New cipher/clear pairs (transcribed here)

I fetched the scans through the IIIF service at 5000 px. The fetch script waited 3.5–4 s between requests, with a lock so that parallel workers never overlapped. 56 page images were fetched, all with HTTP 200; there were no bot checks. I transcribed every group by eye from 3–4-line crops at 1600 px, keeping superscript marks and free-standing dashes (`-`, ignored by the scorer). Uncertain digits and marks carry `?`. The clerk copies are transcribed as written (original spelling, clerk brackets kept, the tokenizer drops them). Headings, place/date and signature are left out, and so are clear postscripts that were not enciphered (0167R, 0533R).

| despatch | cipher pages (scan) | copy (scan) | groups | `?` | copy words | file |
|---|---|---|---|---|---|---|
| 68/1806, 12 Aug | 0086R, 0087L, 0089R | 0087R | 231 | 8 | 148 | `tr_P0086` |
| 69/1806, 16 Aug | 0090R, 0091L, 0093R, 0094L | 0091R–0092L | 406 | 11 | 268 | `tr_P0090` |
| 84/1806, 23 Sep | 0142R, 0143L, 0145R | 0143R–0144L | 362 | 8 | 231 | `tr_P0142` |
| 85/1806, 27 Sep | 0148R, 0149L, 0151R | 0149R–0150L | 345 | 6 | 244 | `tr_P0148` |
| 87/1806, 30 Sep | 0152R, 0153L, 0155R | 0153R–0154L | 370 | 8 | 225 | `tr_P0152` |
| 91/1806, 7 Oct | 0164R, 0165L, 0167R | 0165R–0166L | 422 | 7 | 284 | `tr_P0164` |
| 94/1806, 21 Oct | 0176R, 0177L, 0181R, 0182L | 0177R–0178L | 422 | 15 | 270 | `tr_P0176` |
| 49/1807, 27 Jun | **0377R**, 0378L | 0378R | 191 | 9 | 132 | `tr_P0378` |
| 52/1807, 4 Jul | 0387R | 0388R | 107 | 1 | 64 | `tr_P0387` |
| 62/1807, 1 Aug | **0423R**, 0424L, 0426R, 0427L | 0424R, 0425L–R | 639 | 22 | 436 | `tr_P0424` |
| 66/1807, 8 Aug | 0445R, 0446L | 0446R | 236 | 11 | 144 | `tr_P0445` |
| 70/1807, 15 Aug | 0459R, 0460L, 0462R | 0460R–0461L | 411 | 8 | 271 | `tr_P0459` |
| 91/1807, 24 Oct | 0530R, 0531L, 0533R | 0531R–0532L | 370 | 14 | 234 | `tr_P0530` |
| 92/1807, 31 Oct | 0534R, 0535L | 0535R–0536L | 290 | 9 | 189 | `tr_P0534` |
| **total** | | | **4,802** | **137** | | |

(The copy word counts here are whitespace tokens. The scorer's own counts, after normalisation, are in §4c.) In every pair, the despatch number and date on the cipher match the copy. Each alignment stays in step from the preamble to the tail, with no mid-text run of nulls that would point to a skipped or doubled line. The pairs are listed in round-1 §5; the corrections are in §0.

**Transcription quality check.** I re-read two bands blind (47 groups, two different transcribers) and compared them with the files. 42 agree. The 5 that differ (all in one band of 62/1807, 0426R lines 8–10) are 4 marks (`"` vs `v` vs none vs `:`) and 1 digit (515/545). So the single-pass error rate is roughly 5–10 % of groups, mostly marks, as in round 1. The aligner absorbs part of this: a misread group usually ends up as a *conflict* or a *single*, not as a strong entry.

Transcription doubts, listed by the transcribers and kept in the files as `?`:
* Marks sitting between two numbers. The clerk writes the mark over the end of its number; ambiguous cases carry `?`.
* A baseline dot or colon versus `:` (e.g. `493:?`, `385~?`, `368:?`).
* Overwritten digits: 0149L `324v?`, 0424L `384?` and `885?`, 0176R `114?`.
* 0091L `593?` and `93?`, which have a dot inside the number.
* Faint ink on 66/1807 (first-line marks `210=`, `359=`, `206=?`).
* The repeated run `446" 391" 237"` in 85/1806, which matches no word twice (nulls or punctuation?).

## 4. Key extension

**Method** (unchanged from round 1):
* The Viterbi aligner (`tools/align.py`) aligns each despatch's groups to its clear tokens. A group can map to a word, a syllable piece, a 2-word merge, or a null. The prior is the 1808 tables (HIGH/MED/LOW, Dudout opus + v1), plus Berlin feedback from the previous iteration.
* `tools/consolidate.py` collects every occurrence of every code. A code is *aligned-multi* if its plurality value has ≥2 occurrences and ≥60 % agreement. It is *aligned+1808* if it agrees with the 1808 table, *single* if it has one occurrence, *conflict* otherwise, and *null?* if the plurality is null.
* Four iterations over all 20 pairs (`tools/pipeline.py full`), converged at iteration 2.

**Result** (`report/berlin_key.tsv`, 1,993 distinct codes; round 1: 1,208). Each row lists every occurrence as `despatch:piece(word)`, the number of distinct despatches agreeing, the round-1 class and value, and a `provisional` flag (`no` only for strong entries):

| class | round 1 | round 2 |
|---|---|---|
| aligned, 2+ witnesses (≥60 % agree) | 263 | 483 |
| aligned, agrees with 1808 table | 63 | 47 |
| aligned, single witness | 430 | 574 |
| conflicting alignments (unread) | 211 | 396 |
| aligned to no clear word (null?) | 241 | 493 |
| **strong** (agreeing in ≥2 despatches, or = 1808) | **303** | **516** |
| strong and not in `applied_key.tsv` | 224 | 436 |

(Round 1 reported "247 strong new" using the class definition. By that definition the round-2 figure is 450.)

**Transitions from round 1:**
* 298 round-1 strong codes stay strong.
* 148 codes are promoted to strong, and 84 codes first seen in the new pairs are already strong.
* 28 round-1 strong codes drop out of the strong classes. For 25 of them the plurality value is unchanged and the agreement only fell below 60 % once more witnesses arrived (e.g. `493` *qu'il* 15/26, `226"` *était* 6/13, `179:` *-ti-* 8/14). The other three changed plurality:
  * `429` *en* is now 6/13 against 7 nulls.
  * `778` *roi* is split between *roi* and the merge *le Roi*.
  * `602+` *Prusse* is split between *la* and *la Prusse*.
* 7 stay strong with a changed value, mostly spelling or segmentation: `258v` lettres/lettre, `390v` mise/mis-, `619v` ministre/mi-, `800~` couriers/courier, `512"` effet/ef-. Two are real changes: `341+` *-s* → *dans* (4/4) and `349:` *il* → *til-* (3/5). Treat these two as provisional.
* Most new conflicts come from the 2-word-merge option. The aligner sometimes reads one code as "*le Roi*", "*Prusse de*" or "*Haugwiz de*", which splits the evidence for `778`, `950+` and `602+`. This is a limitation of the consolidation, not evidence of homophony.

Strongest entries (by number of despatches agreeing):

| code | value | agree/occ | despatches | =1808 | in round 1 |
|---|---|---|---|---|---|
| `654` | et | 40/43 | 19 | yes | strong |
| `352v` | de | 34/36 | 19 | yes | strong |
| `115` | de | 43/44 | 18 | yes | strong |
| `38~` | de | 43/46 | 17 | yes | strong |
| `236` | pour | 34/34 | 17 | yes | strong |
| `131"` | dans | 34/34 | 16 | yes | strong |
| `459v` | -ment | 32/36 | 16 | yes | strong |
| `425"` | que | 37/37 | 15 | yes | strong |
| `491` | que | 33/42 | 15 | yes | strong |
| `345v` | a | 30/31 | 15 | yes | strong |
| `416` | qui | 28/31 | 15 | yes | strong |
| `624` | roi | 28/29 | 15 | — | strong |
| `119:` | les | 27/27 | 15 | — | conflicting alignments |
| `805~` | a | 27/30 | 15 | yes | strong |
| `199"` | les | 26/26 | 15 | yes | strong |
| `660"` | des | 26/26 | 15 | — | strong |
| `122"` | la | 35/35 | 14 | yes | strong |
| `58"` | de | 25/26 | 14 | yes | strong |
| `266v` | lon | 24/24 | 14 | yes | strong |
| `307` | plus | 22/24 | 14 | yes | strong |
| `210` | par | 19/19 | 14 | yes | strong |
| `42:` | la | 18/19 | 14 | — | strong |
| `422` | au | 16/16 | 14 | yes | strong |
| `322~` | avec | 23/23 | 13 | yes | strong |
| `277` | la | 22/25 | 13 | yes | strong |
| `414` | que | 21/25 | 13 | — | strong |
| `61:` | son | 21/21 | 13 | — | strong |
| `257v` | les | 20/22 | 13 | yes | strong |
| `348` | le | 19/20 | 13 | yes | strong |
| `608:` | une | 19/19 | 13 | — | strong |

"in round 1" is the round-1 class of the code: strong, single, conflicting or unseen.

### 4a. All 436 strong entries not in `applied_key.tsv`, by section
Each entry reads code, value, then agreeing/total occurrences. "=1808" means the 1808 table has the same value; "new" means the entry was not strong in round 1. Every other row of `report/berlin_key.tsv` is **provisional**: single witness, conflict, or null?.

**~ (A–D)** (86): 43~ a (10/12, =1808); 47~ -cep- (4/5); 59~ ac- (3/3, new); 87~ article (2/3, new); 91~ au- (19/25, =1808); 93~ avoient (3/4, new); 100~ bat- (2/2, new); 142~ agrea- (2/2, new); 175~ -ba- (2/3, =1808); 178~ beau- (2/2, =1808); 195~ qu (5/5, =1808); 230~ a- (2/2, new); 243~ at- (4/10, =1808); 250~ ayant (8/8); 287~ abandonne (2/3, new); 297~ ainsi (10/10, new); 314~ apres (4/5); 316~ armee (5/6, =1808, new); 317~ ar- (4/5, new); 344~ au (5/6, new); 347~ n (3/3); 350~ aux (5/5, new); 376~ aller (3/3, new); 384~ ami- (4/4); 388~ ap- (8/10, =1808); 399~ avis (2/2, new); 422~ en (4/4); 424~ ne (4/5, =1808); 429~ il (5/6, =1808); 431~ -sa- (2/2, new); 466~ ces- (10/10); 467~ ceux (2/2, =1808, new); 476~ com- (1/1, =1808, new); 477~ con- (5/5, new); 497~ croit (3/4); 508~ se (2/2, new); 517~ bien (2/2, =1808); 534~ -ca- (6/8); 538~ cas (2/2, new); 553~ -con- (13/13, =1808); 558~ confirment (3/3, new); 574~ -ce (7/7, =1808); 581~ et (16/17, =1808); 592~ -bi- (6/8, =1808); 595~ bles- (3/3, new); 598~ bon- (4/4); 614~ cas (3/3, new); 615~ cause (2/2, new); 617~ celle (5/6); 619~ cet (3/5, =1808); 623~ -ci- (3/4, new); 625~ com- (5/6, =1808); 643~ contribution (4/4, new); 648~ -cri- (5/6, new); 651~ -d (23/26, =1808); 693~ ceder (2/2, new); 694~ celui (3/3); 698~ cherche (2/3, new); 700~ ci (4/6, =1808); 708~ conclure (2/2, new); 709~ conditions (5/6, new); 726~ croire (2/2, new); 730~ la (17/18, =1808); 757~ -but (4/5, new); 772~ ces (9/9); 773~ cette (11/11); 795~ contre (5/6, =1808); 799~ cour (2/5, =1808); 800~ courier (7/8); 803~ crois (2/2, new); 808~ n (2/3, new); 834~ demain (2/2, new); 836~ depeche (3/3, =1808, new); 837~ der- (2/3, =1808); 841~ de- (6/6, =1808); 850~ dire (4/4, new); 864~ mena- (2/2, new); 867~ du (14/14, =1808); 904~ de- (2/3, =1808, new); 911~ deman- (11/14, =1808); 918~ devant (1/1, =1808); 927~ di- (2/2, new); 930~ dit (8/8, =1808, new); 934~ doit (3/3, =1808); 980~ de (15/16, =1808); 988~ demarche (3/4)

**" (D–I)** (89): 2" difficile (1/1, =1808); 17" -dra (4/4, =1808); 28" e- (3/4, new); 42" y (2/2, =1808); 68" depuis (8/8); 74" deux (2/3, new); 76" -di- (8/11, =1808, new); 90" don- (9/12, new); 100" mille (5/5, new); 116" l (17/18, =1808); 118" -te (3/3, =1808); 136" declare (5/5); 138" deduc- (2/3, new); 142" de- (2/3, =1808); 148" dessein (2/3, new); 159" dis- (2/2, new); 160" dispositions (3/4); 170" dou- (3/4, =1808); 172" -dre (3/3, new); 175" du (18/23, =1808); 183" ecrite (2/3, new); 194" on (6/10, =1808); 199" les (26/26, =1808); 200" ou (1/1, =1808, new); 219" -prits (2/2, new); 225" etat (4/4, new); 232" im- (2/2, new); 233" e- (2/2, new); 240" fait (9/10, new); 243" -fe- (2/4, =1808); 251" four- (2/2, new); 270" ma (4/4, =1808); 278" un (6/9, =1808); 288" embar- (3/3, =1808); 299" espe- (3/3, =1808); 301" et (4/5, =1808, new); 302" ete (5/5, new); 303" etre (4/5); 304" e- (3/3, new); 306" eu (6/6, new); 348" pas (4/4); 349" une (2/2, =1808, new); 354" espe- (2/3, new); 359" egard- (2/4, =1808, new); 363" elle (3/5, =1808); 368" en- (2/2, new); 379" ete (16/16); 409" fut (3/3); 425" que (37/37, =1808); 436" e- (2/2, new); 454" et (9/9, =1808); 455" etant (2/2, new); 459" evident (2/2, new); 470" faire (18/22); 473" faveur (1/1, =1808, new); 478" flatte (4/5, new); 489" garnisons (3/3); 509" de (3/3, new); 512" ef- (2/3); 520" en (4/4); 531" et (3/5, =1808); 532" etat- (2/4, =1808, new); 537" -s (3/4, new); 538" eux (4/4, =1808); 557" forcer (1/2, =1808); 577" de (26/29, =1808); 581" un (2/2, new); 583" de (10/11, =1808); 598" gens (3/3, new); 601" -ges (3/3); 615" guerre (8/9, =1808); 660" des (26/26); 663" que (15/15, =1808); 727" jamais (3/3); 728" -tier (4/6, new); 741" de (1/1, =1808, new); 793" hommes (5/7, new); 801" hy- (3/3, new); 805" -lie (1/2, =1808); 881" je (11/14, new); 883" au (9/9, =1808); 893" s (5/5); 902" es- (2/2); 942" hos- (1/1, =1808, new); 955" j (2/2, =1808, new); 957" ici (11/11); 964" samaj (3/3, new); 989" inter- (3/3, new); 997" -fective- (2/2, new)

**v (I–O)** (80): 28v lesquels (2/2, new); 29v leur (11/11, =1808); 46v l (13/13, new); 65v instructions (2/2, new); 68v influence (1/1, =1808); 73v -te (6/6, =1808); 103v -ler (4/4, new); 109v limites (3/3, new); 118v -te (5/5, =1808); 122v m (3/4, new); 130v il (15/18); 135v -pa- (2/4, =1808); 142v in- (4/7, =1808); 175v laquelle (4/4, =1808); 176v -le- (8/9, =1808); 180v -les (18/18, =1808); 185v lieu (3/4); 196v y (4/4, new); 199v me (4/6, =1808); 208v ils (2/3, =1808); 209v in- (5/5, new); 221v invi- (2/2, new); 223v -jou- (2/4, =1808, new); 258v lettre (4/6); 284v est (4/4, =1808, new); 301v jour- (6/7, =1808); 305v jusqu (2/3, =1808, new); 335v lettre (3/5, new); 343v lon (19/20, =1808); 348v l (13/16); 364v memel (5/6); 370v mais (7/7); 385v met- (2/2, new); 397v moyens (3/3, new); 414v ne (3/3, new); 424v -le (10/11, =1808); 435v lui (4/4, new); 438v sincerement (1/1, =1808, new); 440v ma- (3/3, new); 446v maison (2/2, new); 451v me (2/2, new); 459v -ment (32/36, =1808); 474v moin- (3/3, new); 475v mon (5/5, =1808); 476v monsieur (12/15, =1808); 489v nation (3/3, new); 512v lui (4/4, new); 523v maitre (4/5, new); 528v me (7/7, =1808); 537v me- (2/3, new); 538v -mes (8/8); 551v mois (2/3, new); 553v monsieur (13/16, =1808); 560v n (4/10, =1808, new); 577v de (3/3, new); 589v lui (11/12, =1808); 601v maniere (3/3, new); 618v mili- (3/4, new); 619v mi- (4/11, =1808); 628v mois (1/1, =1808, new); 631v mot (3/4, =1808); 662v -se- (5/5, =1808); 676v mais (8/8, new); 678v manifeste (1/2, =1808, new); 679v -ma- (2/2, new); 695v millions (11/11); 720v naturel (2/2, new); 721v ne- (2/3, new); 752v o- (2/2, new); 759v -gne (2/3, =1808, new); 813v en (11/11, =1808); 822v nom- (2/2, new); 873v oppose (1/1, =1808, new); 878v ordres (3/4, new); 889v ce (6/7, new); 903v nouvel- (3/3, new); 966v et (10/10, =1808); 968v que (8/9); 982v objet (2/2, new); 989v vouloir (1/1, =1808)

**unmarked (O–S)** (87): 8 ont (6/10, =1808); 103 opinion (4/4, =1808); 114 a (18/21, =1808); 120 a (17/17, new); 121 -den- (3/3, new); 133 par (10/12, =1808); 138 -passer (2/2, new); 146 -pi- (2/2, new); 154 point (1/1, =1808); 159 pour (10/10, new); 165 pre- (2/2, =1808); 174 projets (3/5, new); 184 que (11/15, =1808); 186 quil (4/4, new); 201 on (3/3); 210 par (19/19, =1808); 219 -per- (6/7, =1808, new); 220 permettre (1/1, =1808, new); 230 plus (8/8); 259 qu (4/6); 262 question (4/4); 275 du (18/21); 285 pays (3/3, new); 291 pas (5/5); 302 plai- (3/6, =1808); 311 possible (4/4); 324 pro- (10/11, =1808); 337 quar- (5/5, new); 338 -quel (2/2, new); 362 paix (7/8); 376 peut (5/5); 390 pour- (5/5, new); 414 que (21/25); 417 quoique (4/5, new); 431 me (5/5); 441 parceque (3/4, =1808); 451 personnes (4/4, new); 453 peutetre (11/11, =1808); 461 point (14/14, new); 472 -pres- (10/11, =1808); 474 pretend (2/3, new); 475 prevenir (2/2, new); 476 prince (4/5, =1808); 483 propositions (2/3, new); 487 puis (1/1, =1808, new); 494 quon (11/11, =1808); 500 en (4/5); 512 rapporter (1/1, =1808, new); 513 re- (6/9, new); 514 re- (2/2, new); 531 reponse (4/4, new); 558 satis- (1/1, =1808); 568 se (5/5, =1808); 575 ses (25/26); 589 ras- (4/5, =1808); 618 re- (4/4, new); 624 roi (28/29); 653 ce (8/9); 663 -te (2/3, new); 691 reste- (5/6, new); 693 retarde (2/2, new); 694 retour (1/1, =1808, new); 702 -rait (4/4, new); 705 ruine (1/1, =1808, new); 709 sa (5/6); 726 sentent (1/1, =1808, new); 730 d (5/6, =1808); 739 ne (18/19, =1808); 788 sans (6/10, =1808, new); 804 -ser- (8/8); 819 rapport (7/9); 843 reso- (1/1, =1808); 846 resultat- (1/1, =1808, new); 848 retraite (3/4, new); 879 sem- (3/4, =1808); 888 -s- (2/2, new); 890 a (4/4); 891 de (9/9, new); 896 si- (10/21, =1808); 904 soit (6/6, new); 908 sont (3/3, new); 909 sous- (5/5); 926 sup- (3/3); 932 surtout (3/3); 949 ti- (2/2, new); 959 traite (4/5, new); 983 son (4/4)

**: (S–V)** (63): 42: la (18/19); 48: le (18/18, =1808); 60: somme (3/3, new); 61: son (21/21); 70: tol- (2/3, new); 85: suite (4/5, new); 86: sur (13/14, =1808); 91: -tant (5/6); 116: -tal (3/3); 119: les (27/27, new); 128: si- (6/6, new); 162: sui- (2/2, new); 163: sur (18/20, new); 172: tel (2/2, new); 178: -tes (7/7); 181: -to- (2/3, new); 188: tous (3/3, new); 191: trans- (2/2, new); 216: sont (5/5, =1808); 253: ter- (11/13); 257: -tion (12/15, =1808); 261: -toit (3/3, =1808); 263: to- (3/3, new); 265: tout (12/15, =1808); 284: trop (5/5, new); 302: -te (2/3, new); 314: -ve- (2/2); 339: vers (5/5, new); 348: en (6/11, =1808); 349: til- (3/5); 351: que (8/8, =1808); 391: -ve- (8/9, new); 424: ce (6/6); 453: ultimatum (2/2, new); 454: une (4/5); 496: representations (2/2, new); 504: -ne- (10/12); 507: d (8/9); 513: tres (2/2, =1808, new); 530: un (9/10); 531: une (10/11); 532: -re (2/3, new); 549: ver- (3/3, new); 587: -nus (2/3, new); 592: troupes (7/7); 607: un (8/8); 608: une (19/19); 625: -venir (4/4, new); 626: ver- (3/3); 655: a (7/7); 656: de (8/8, =1808); 665: ne (4/4, new); 669: -ves (2/2, new); 670: veut (4/4); 678: voeu (1/2, =1808, new); 684: vont (2/2, new); 782: -vu (2/2, new); 833: -voir (5/5, =1808, new); 852: vous (4/4); 894: l (7/8); 928: vou- (7/7); 965: -la (4/5, new); 984: -vo- (2/2, =1808)

**+ (names/titles)** (28): 6+ voulant (2/3, new); 22+ probable (2/2, new); 45+ y (2/3); 50+ que (3/3, =1808, new); 74+ soixante (4/4, new); 191+ ce (3/3, new); 250+ sa (1/2, =1808, new); 298+ six (3/4, new); 324+ sa (4/5, =1808); 341+ dans (4/4); 418+ a (14/14); 422+ -se (4/4, new); 454+ russie (1/1, =1808, new); 508+ berlin (2/2, new); 529+ russe (2/3, new); 530+ saxe (8/8); 583+ berlin (8/8); 587+ dresde (2/3, new); 604+ rus- (3/3, new); 645+ la (4/5, new); 663+ l (3/3); 732+ baviere (2/2, new); 736+ allemagne (3/3, new); 738+ la (6/9, =1808); 748+ paris (13/13, new); 752+ la (5/7, =1808); 872+ que (2/2, =1808); 891+ -sien (2/3, new)

**= (rare)** (3): 92= il (5/5); 169= en (3/4, new); 212= et (7/7)

### 4b. Disagreements with the existing key
* `62~`: the existing key has *aux*; Berlin has **af-** 6/7 (affaires ×4, affaire, affecté) and *afin* once. This round-1 finding is confirmed by two new witnesses (49/1807, 70/1807).
* `572`: existing *-sent*, Berlin **sen-** 7/7 (sensible, eussent, s'en ×2, sensation, sens, sentoit). This is segmentation only.
* `865`: existing *samedi*. Round 1 had one Berlin witness for *seroit*; a new witness (68/1806) has **Samedi**. The existing value is supported, and the code stays in conflict (1/2).
* `950+`: existing *L'*. Round 1 had **de** 5×; now *de* is 5/12. Five of the other seven are 2-word merges ending in *de* (*Haugwiz de*, *Maj de*, *Prusse de* ×2, *Roi de*). One is *l'* (84/1806) and one *Russie* (92/1807). So *de* stays the likely value, but the code is formally in conflict.
* The round-1 list of 1808 MED/LOW values contradicted by Berlin still holds: `429` (now null-heavy), `575` ses, `61:` son (21/21), `470"` faire (18/22), `418+` à (14/14), `42:` la (18/19), `655:` à, `212=` et (7/7), `732` il (conflict 4/11), `590` re- (conflict 4/7), `250~` ayant (8/8), `617~` celle, `694~` celui, `772~` ces (9/9).

### 4c. Validation (leave one despatch out)
For each of the 20 pairs, I rebuilt the key from the other 19, aligning them with no Berlin feedback at iteration 0 and three iterations in all. I then decoded the held-out despatch with the **strong** classes only and scored it with `mesure_fr.py` against its clear copy, using 100 permuted-key controls. "Before" means:
* for the six round-1 pairs, round 1's own leave-one-out (key from the other 5);
* for the 14 new pairs, the round-1 final key applied blind, since round 1 never saw them.

"Strong cov" is the share of the held-out despatch's groups that the training key has as strong.

| held out | groups | strong cov before→after | words decoded before→after (of clear) | precision before→after | control max after | 1808 HIGH prec (words) |
|---|---|---|---|---|---|---|
| 57/1806 | 776 | 36% → 47% | 221 → 276 (542) | 0.79 → 0.77 | 0.21 | 0.83 (106) |
| 94/1807 | 474 | 30% → 42% | 109 → 155 (326) | 0.76 → 0.70 | 0.23 | 0.81 (62) |
| 65/1806 | 219 | 42% → 51% | 61 → 78 (149) | 0.70 → 0.77 | 0.24 | 0.67 (27) |
| 81/1806 | 415 | 36% → 47% | 117 → 148 (282) | 0.85 → 0.83 | 0.24 | 0.82 (66) |
| 65/1807 | 419 | 36% → 48% | 123 → 154 (327) | 0.76 → 0.73 | 0.25 | 0.80 (86) |
| 97/1807 | 590 | 36% → 50% | 163 → 216 (411) | 0.77 → 0.77 | 0.22 | 0.85 (81) |
| 68/1806 | 231 | 42% → 49% | 83 → 93 (159) | 0.70 → 0.73 | 0.21 | 0.71 (42) |
| 69/1806 | 406 | 41% → 48% | 120 → 136 (285) | 0.78 → 0.77 | 0.22 | 0.87 (47) |
| 84/1806 | 362 | 41% → 47% | 119 → 141 (247) | 0.79 → 0.84 | 0.23 | 0.83 (65) |
| 85/1806 | 345 | 43% → 52% | 131 → 154 (263) | 0.86 → 0.88 | 0.25 | 0.88 (59) |
| 87/1806 | 370 | 42% → 48% | 113 → 120 (235) | 0.79 → 0.79 | 0.21 | 0.72 (54) |
| 91/1806 | 422 | 42% → 51% | 135 → 151 (305) | 0.81 → 0.79 | 0.21 | 0.86 (76) |
| 94/1806 | 422 | 40% → 47% | 126 → 144 (287) | 0.69 → 0.69 | 0.22 | 0.86 (70) |
| 49/1807 | 191 | 39% → 45% | 52 → 59 (137) | 0.75 → 0.76 | 0.29 | 0.89 (18) |
| 52/1807 | 107 | 46% → 50% | 33 → 34 (70) | 0.61 → 0.68 | 0.28 | 0.78 (23) |
| 62/1807 | 639 | 41% → 49% | 211 → 241 (476) | 0.81 → 0.80 | 0.22 | 0.84 (101) |
| 66/1807 | 236 | 35% → 44% | 66 → 79 (156) | 0.77 → 0.75 | 0.23 | 0.84 (31) |
| 70/1807 | 411 | 43% → 48% | 139 → 149 (291) | 0.78 → 0.77 | 0.25 | 0.83 (66) |
| 91/1807 | 370 | 36% → 47% | 110 → 137 (249) | 0.81 → 0.80 | 0.24 | 0.97 (60) |
| 92/1807 | 290 | 37% → 48% | 91 → 110 (200) | 0.74 → 0.76 | 0.24 | 0.69 (45) |

Pooled (precision weighted by decoded words; "correct" is precision × decoded words):

| key | precision | decoded / clear words | correct / clear words |
|---|---|---|---|
| **before**, strong | 0.778 | 2,323 / 5,397 (43 %) | ~1,808 (34 %) |
| **after**, strong | 0.775 | 2,775 / 5,397 (51 %) | ~2,151 (40 %) |
| before, strong + single | 0.706 | 2,803 (52 %) | ~1,978 (37 %) |
| after, strong + single | 0.729 | 3,041 (56 %) | ~2,217 (41 %) |
| 1808 HIGH table (reference) | 0.825 | 1,185 (22 %) | ~978 (18 %) |
| permuted-key controls, max per despatch | after 0.21–0.29 (before 0.27–0.33) | | |

The same figures split by subset:
* **Six round-1 pairs:** strong coverage 35 % → 47 %, unseen groups 27 % → 12 %. Precision 0.780 → 0.762, decoded 39 % → 50 %, correct 30 % → 38 %.
* **14 new pairs:** strong coverage 41 % → 48 %, unseen 24 % → 13 %. Precision 0.778 → 0.783, decoded 46 % → 52 %, correct 35 % → 41 %.

Conflicts take a larger share of held-out groups than before: 16–24 % now against 11–18 %. The extra witnesses push some codes below the 60 % rule. I tried one variant without adopting it: also call a code strong if its plurality has ≥3 occurrences and ≥50 % agreement (`tools/consolidate_v50.py`, `tools/variant.py`). Scored on the same 20 folds, it gives precision 0.761, decoded 55 %, correct 42 %. That is slightly more words at slightly lower precision. It was chosen after seeing the main result, so it is not a validated improvement.

**So the extra pairs raise held-out recall by about a fifth (43 → 51 % of words decoded) at the same ~0.78 precision, but blind, the key still reads only about half of a despatch, and about 1 decoded word in 4–5 is wrong.**

Example, 62/1807 held out (key from the other 19; `report/heldout_62-1807_reading.txt` and `_groups.tsv`). Of its 639 groups, 49 % are read by strong entries and 56 % with singles and 1808; 10 % are bracketed, 14 % null? and 19 % conflict. Notation: `¹` single witness, `°` 1808 only, `[a…b]` bracket, `·` null?, `□` unread.

> les □ □ l … · de m etre four-¹ □ sur l audi□ des de-¹ · □ aupreslempereur a □ et que □ □ de □ un □ eux confirment … que sa em-¹ l opinion la plus de □ □ du roi · … il a dit □ □ aude-¹ · que leur maitre etait un hommes sans moyens¹ … a revenir dans cescontre · peutetre … six … sentoit … les m aude la guerre … sur la nation¹ □ qu plai· … de ce prince … la contribution que les · … de la guerreleforcerd … etait cellecique du roi · … pourvoir de maniere a ne □ □ ·ler son peuple¹ … lempereur dit aux de-¹ … pour la nation¹ mais que les pluspressant¹ … lui avoient · □ □ pour ainsi dire les conditions aux quelle … conclure¹ la paix …

Clear copy: *« Les détails qui viennent de m'être fournis sur l'audience des députés Prussiens auprès l'Empereur à Dresde, et que je tiens de l'un d'eux, confirment pleinement que Sa Maj. Impériale emporte l'opinion la plus défavorable du Roi … Il a dit entr'autres aux députés que leur Maître étoit un homme sans moyens, sans volonté … l'obligeroit à revenir dans ces contrées peut-être dans six mois. Il a ajouté qu'il sentoit combien les maux de la guerre pesoient fortement sur la nation; qu'il plaignoit les victimes de l'ineptie de ce Prince … la contribution que les frais de la guerre le forçoient d'exiger; qu'au reste il ne répétoit celle-ci que du Roi; que c'étoit à lui à y pourvoir, de manière à ne point fouler son peuple … »*

A blind reader would now get the gist: Napoleon's hostile verdict on the King, said to the Prussian deputies, and the contribution. Names, negations and many verbs are still missing.

### 4d. The 1808 St Petersburg letters (`targets/bourdeaux1808`)

`targets/bourdeaux1808` holds three letters (N° 5, N° 9, N° 10 of 1808), **all with clear copies**; it has no uncopied 1808 letter. I scored the Berlin key on all three with the same measure. Only **N° 10** is a fair test, for two reasons:
* it was held out from the 1808 table, so the 1808 HIGH result there is itself a held-out figure;
* the Berlin key never saw it. Its only 1808 input is the prior, which was built from N° 5 and N° 9.

On N° 5 and N° 9 the 1808 table is in-sample. (`tools/cmp1808.py`; 200 controls; "correct" = score × decoded.)

| letter | key | precision | decoded words (of clear) | ≈correct | control max |
|---|---|---|---|---|---|
| **N° 10 (held out)** | 1808 HIGH (170 codes) | **0.889** | 72 (282) | 64 | 0.39 |
| | Berlin round 1, strong | 0.784 | 125 | 98 | 0.28 |
| | **Berlin round 2, strong** | 0.768 | **151** | **116** | 0.23 |
| | Berlin round 2 + 1808 HIGH fill-in | 0.765 | 153 | 117 | 0.21 |
| | Berlin round 2 strong + single + HIGH | 0.742 | 163 | 121 | 0.20 |
| N° 5 (1808 training) | 1808 HIGH | 0.960 | 175 (429) | 168 | 0.32 |
| | Berlin round 2, strong | 0.813 | 240 | 195 | 0.21 |
| N° 9 (1808 training) | 1808 HIGH | 0.907 | 86 (330) | 78 | 0.40 |
| | Berlin round 2, strong | 0.728 | 162 | 118 | 0.23 |

**Answer:**
* On the held-out 1808 letter, the round-2 Berlin key decodes **about twice as many words** as the 1808 HIGH table (151 against 72), with **more correct words** (≈116 against 64) and a larger gap over permuted controls (+0.54 against +0.50).
* Its **precision is lower** (0.77 against 0.89) and stays below the 1808 protocol's 0.85 threshold.
* So it reads more of the letter but less reliably. It does **not** pass the pre-registered 1808 criterion that the HIGH table passed.
* Adding the 1808 HIGH codes for codes the Berlin key lacks changes almost nothing. The two keys largely overlap where both are confident.

## 5. Despatches without a clear copy

Round 1's page survey found none in inv. 260. This round looked closely at the pages of the 14 pairs and noticed no uncopied cipher either. Among the neighbouring pages: 0178R–0179 is a clear copy of another letter (to a maréchal), 0180 is blank, and 0427R is a separate clear letter (N° 63). 0088 and 0376 were looked at and judged not part of their pairs; no cipher on them was reported. All cipher sheets listed in round 1 §5 are now transcribed and paired. With 57/1806 and 94/1807 (repo targets) that makes **20 pairs, so inv. 260's known cipher/clear pairs are exhausted**. Round 1's caveat still applies: the survey was made at 500 px, so a short cipher passage inside a clear letter could have been missed.

## 6. Bracketing

Not re-evaluated. `tools/decode.py` still marks unread groups `[lo…hi]` between strong neighbours in the same section (10 % of groups in the 62/1807 example). Round 1 measured that the bracket holds the true 2-letter prefix only 39 % of the time. Brackets are therefore shown, never read as text.

## 7. Blockers and caveats

* All 4,802 new groups are **single-pass** transcriptions by eye, made by five parallel workers using the same conventions. A blind re-read of 47 groups found 5 discrepancies, mostly marks. No second pass was made; that is the cheapest next improvement.
* Of the 1,993 codes, **1,477 are provisional**: 574 single-witness, 396 conflict, 493 null? and 14 weak. Only the 516 strong entries are offered as key values. The two strong value changes `341+` *dans* and `349:` *til-* should also be treated as provisional.
* The consolidation rule (≥2 occurrences and ≥60 % agreement, or agreement with 1808) now loses codes whose plurality is clear but noisy, and the 2-word-merge option splits evidence. Improving this, for example with merge-aware counting or by checking conflicts against the images, is the next step. It must be validated on held-out folds, not on the in-sample alignments.
* The clerk copies paraphrase in places; nulls cluster at "Au dîner d'hier …" (69/1806) and "de bonne part que" (49/1807).
* With 20 of 20 known pairs used, further witnesses would have to come from other volumes, such as Bourdeaux's other inventories or the 1808 inv. 319 pairs beyond N° 5/9/10.
* The `targets/bourdeaux1806/verify.py` assertion failure noted in round 1 was not reproduced by the maintainers' review (20 Dec 2026): it passes on this branch and on main.

## Files
* `report/berlin_key.tsv`: the full round-2 key. It gives class, provisional flag, agreeing and total witnesses, despatches agreeing, the existing and 1808 values, the round-1 class and value, and all evidence.
* `report/tr_P*.tsv`: the 14 new transcriptions (side, line, groups). `data/fr_P*.txt`: the clerk copies. `data/g_P*.txt`: the group streams. `data/al2/`: the final alignments for all 20 pairs.
* `report/ho2_results.tsv`: the round-2 leave-one-out results. `report/blind1_results.tsv`: the round-1 key blind on the new pairs. `report/ho_round1_reproduced.tsv`: round 1's leave-one-out, reproduced. `report/summary.txt`: the before/after table.
* `report/heldout_62-1807_reading.txt` and `_groups.tsv`: the blind reading example.
* `data/key2_it*.tsv`: the consolidation iterations. `data/ho2_*/`: the per-fold keys and alignments.
* `tools/`: round-1 tools, plus `pipeline.py`, `cmp1808.py`, `summarize.py`, `final_key2.py`, `mdlists.py`, `fetch2.sh`, `fetch_locked.sh`, `bands.py`, `bands_p152.py`, `consolidate_v50.py` and `variant.py`. All Python that reads downloaded files was run with `python -I`.
