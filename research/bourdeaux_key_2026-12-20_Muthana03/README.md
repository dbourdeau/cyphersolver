# Bourdeaux, Berlin 1806–07 (NA 2.01.08 inv. 260): key extension and coverage

By Muthana03, working with Claude Code (Opus 5.5 and a subagent), 20 Dec 2026. No person has checked this. Extends `targets/bourdeaux1806`; lead 7049 (vetted `partly_read` in PR #2870). Scripts expect to sit at this path in the repo (they read `targets/`). Images are not included.

**Round 2 (`round2/`)**: 14 more pairs (20 despatches, 7,695 groups); 516 strong entries; held-out, 51 % of clear words decoded at 0.775 precision (controls at most 0.29). See `round2/README.md`.

File paths are relative to this folder.

## 1. System

French nomenclator, the same code book (largely) as Bourdeaux's St Petersburg despatches of 1808 (`bourdeaux1808`). Each group is a number of 1–3 digits, often with a superscript mark. The mark names a section of the book, which is roughly alphabetical: `~` A–D, `"` D–I, `v` I–O, unmarked O–S, `:` S–V, `+` proper names and titles, `=` rare. The book has homophones for frequent words (≥6 codes each for *de*, *que*, *la*, *le*), whole-word codes, syllable codes, and about 1.4–1.5 groups per French word. Each despatch opens with a preamble of about 10–15 null groups and closes with a tail of about 10–20.

Order inside a section is only roughly alphabetical. Kendall τ between code number and plaintext spelling, measured on the strong entries (permutation-control maximum in brackets): unmarked 0.37 (0.16), `~` 0.33 (0.25), `v` 0.34 (0.26), `:` 0.38 (0.37), `"` 0.21 (0.23), `+` none. So the book is "one-part per section" only loosely, and bracketing (step 4) is weak; see §6.

## 2. Positive control

I used `bourdeaux1808/dudout/inv319-fr/scripts/mesure_fr.py` (score = LCS of decoded words against the clear text ÷ decoded words; 200 permuted-key controls, seed 1808), run through `tools/control.py`. The 1808 HIGH table (`bourdeaux1808/key.tsv`, which `applied_key.tsv` draws on) gives:

| despatch | score | decoded words | control max |
|---|---|---|---|
| 57/1806 | 0.8302 | 106 | 0.4149 |
| 94/1807 | 0.8065 | 62 | 0.4737 |

This matches the published figures exactly (TABLE-FR-v1 gives 0.7017 / 0.6916; opus gives 0.6102 / 0.5915). Note: the repo's `targets/bourdeaux1806/verify.py` currently fails an assertion (line 29). `decryption.tsv` was not regenerated after a transcription fix to `476"`. I did not touch it.

## 3. New cipher/clear pairs (transcribed here)

I fetched scans through the IIIF service (`…/full/5000,/0/default.jpg`), at most one request per 3 s. I transcribed each group by eye from crops; uncertain readings are marked `?`.

| despatch | cipher pages | groups | clear copy |
|---|---|---|---|
| 65/1806 | 0076R, 0077L | 219 | 0077R |
| 81/1806 | 0132R, 0133L, **0135R, 0136L** | 415 | 0133R–0134L |
| 65/1807 | 0441R, 0442L, **0444R** | 419 | 0442R–0443L |
| 97/1807 | 0548R, 0549L, **0551R, 0552L** | 590 | 0549R–0550L |

The pages in bold are second cipher sheets, filed *after* the clerk copy. The vetting note does not list them. All four copies are full clerk transcriptions.

Transcriptions: `report/tr*.tsv` (columns: page side, line, groups).

## 4. Key extension

**Method.** A Viterbi dynamic-programming aligner (`tools/align.py`) aligns the cipher groups of each despatch to the tokens of its clear copy. A group can map to a word, a syllable piece, a 2-word merge, or a null. Costs reward agreement with the prior keys (1808 HIGH/MED/LOW, Dudout opus + v1) and section membership of the mark, and penalise nulls and skips. Alignments over all six pairs (57, 94 and the four above) are consolidated and fed back as a prior; I iterated four times, to convergence. I spot-checked the alignments by hand around every disagreement with the prior.

**Result** (`report/berlin_key.tsv`, 1,208 distinct codes; every row lists each occurrence as `despatch:piece(word)`):

| class | codes | of which already in applied_key |
|---|---|---|
| aligned, 2+ witnesses (≥60 % agree) | 263 | 67 |
| aligned, agrees with 1808 table | 63 | 12 |
| aligned, single witness | 430 | 2 |
| conflicting alignments (unread) | 211 | — |
| aligned to no clear word (null?) | 241 | — |

**New entries not in `applied_key.tsv`: 247 strong** (196 multi-witness + 51 single or weak witness confirmed by the 1808 table), **plus 428 single-witness** (to be treated as provisional).

Strongest new entries (full list per section in §4a):

| code | value | agree/occ | =1808 | evidence (first occurrences) |
|---|---|---|---|---|
| `577"` | de | 16/17 | yes | 57/1806:de(de); 57/1806:de(de); 57/1806:de(de); 57/1806:de(de); 57/1806:de(de); 57/1806:de… |
| `459v` | -ment | 13/15 | yes | 57/1806:-ment(avènement); 57/1806:-ment(empressement); 57/1806:-ment(brusquement); 57/180… |
| `425"` | que | 12/12 | yes | 57/1806:que(que); 57/1806:que(que); 94/1807:que(que); 65/1806:que(que); 65/1807:que(que); … |
| `651~` | -d | 12/14 | yes | 57/1806:-d(grand); 57/1806:d(d'); 57/1806:d(d'); 94/1807:<null>(); 65/1806:-d(Humbold); 65… |
| `624` | roi | 11/11 | — | 57/1806:roi(Roi); 57/1806:roi(Roi); 57/1806:roi(Roi); 57/1806:roi(Roi); 94/1807:roi(Roi); … |
| `739` | ne | 11/11 | yes | 57/1806:ne(ne); 57/1806:ne(ne); 57/1806:ne(ne); 94/1807:ne(ne); 65/1807:ne(ne); 65/1807:ne… |
| `275` | du | 10/12 | — | 57/1806:du(du); 57/1806:du(du); 57/1806:du(du); 57/1806:du(du); 94/1807:du(du); 65/1806:du… |
| `493` | quil | 10/10 | — | 57/1806:quil(qu' il); 57/1806:quil(qu' il); 57/1806:quil(qu' il); 94/1807:quil(qu' il); 94… |
| `660"` | des | 9/9 | — | 57/1806:des(des); 94/1807:des(des); 81/1806:des(des); 81/1806:des(des); 65/1807:des(des); … |
| `265:` | tout | 8/8 | yes | 57/1806:tout(tout); 57/1806:tout(tout); 57/1806:tout(tout); 57/1806:tout(tout); 65/1806:to… |
| `343v` | lon | 8/9 | yes | 94/1807:lon(L' on); 94/1807:lon(L' on); 65/1807:lon(L' on); 65/1807:lon(l' on); 65/1807:lo… |
| `429` | en | 8/8 | — | 57/1806:en(en); 57/1806:en(en); 65/1806:en(en); 81/1806:en(en); 65/1807:en(en); 97/1807:en… |
| `470"` | faire | 8/10 | — | 57/1806:faire(faire); 57/1806:faire(faire); 57/1806:-fai-(affaires); 57/1806:faire(faire);… |
| `575` | ses | 8/8 | — | 81/1806:ses(ses); 81/1806:-ses(Russes); 65/1807:ses(ses); 65/1807:ses(ses); 97/1807:ses(se… |
| `61:` | son | 8/8 | — | 57/1806:son(son); 57/1806:-son-(liaisons); 57/1806:son(son); 65/1806:son(son); 65/1806:son… |
| `695v` | millions | 8/8 | — | 94/1807:millions(millions); 94/1807:millions(millions); 94/1807:millions(millions); 94/180… |
| `414` | que | 7/7 | — | 57/1806:que(que); 57/1806:que(que); 94/1807:que(que); 94/1807:que(que); 81/1806:que(que); … |
| `476v` | monsieur | 7/9 | yes | 57/1806:monsieur(Monsieur); 57/1806:monsieur(Monsieur); 65/1806:monsieur(Monsieur); 81/180… |
| `778` | roi | 7/7 | — | 57/1806:roi(Roi); 57/1806:roi(Roi); 57/1806:roi(Roi); 94/1807:roi(Roi); 94/1807:roi(Roi); … |
| `86:` | sur | 7/7 | yes | 57/1806:sur(sur); 57/1806:sur(sur); 94/1807:sur(sur); 94/1807:sur(sur); 81/1806:sur(sur); … |
| `116"` | l | 6/6 | yes | 57/1806:l(l'); 94/1807:l(l'); 81/1806:l(l'); 65/1807:l(L'); 97/1807:l(l'); 97/1807:l(l') |
| `418+` | a | 6/6 | — | 94/1807:a(a); 94/1807:a(à); 81/1806:a(à); 81/1806:a(à); 65/1807:a(à); 65/1807:a(a) |
| `48:` | le | 6/6 | yes | 57/1806:le(le); 57/1806:le(le); 57/1806:le(le); 57/1806:le(le); 81/1806:le(le); 65/1807:le… |
| `504:` | -ne- | 6/8 | — | 57/1806:-ne-(avènement); 57/1806:ne(ne); 57/1806:-ne(Prussienne); 57/1806:ne(ne); 65/1806… |
| `553~` | -con- | 6/6 | yes | 65/1806:-con-(reconnût); 81/1806:con-(confédération); 81/1806:con-(contenir); 65/1807:c… |
| `896` | si- | 6/11 | yes | 57/1806:prus-(Prussienne); 57/1806:-pul-(impulsion); 94/1807:si-(situation); 94/1807:-si-(… |
| `91~` | au- | 6/8 | yes | 57/1806:au-(auguste); 57/1806:aux(aux); 57/1806:au(au); 57/1806:aux(aux); 57/1806:au-(autr… |
| `133` | par | 5/6 | yes | 57/1806:par(par); 57/1806:par(par); 81/1806:par-(parvenus); 65/1807:par(par); 97/1807:par(… |
| `176v` | -le- | 5/5 | yes | 57/1806:-le-(Tuilleries); 94/1807:le(le); 94/1807:le(le); 94/1807:le(le); 65/1806:-le-(ver… |
| `212=` | et | 5/5 | — | 94/1807:et(et); 94/1807:et(et); 81/1806:et(et); 65/1807:et(et); 97/1807:et(et) |

### 4a. All 247 strong new entries by section
(code value (agreeing/total occurrences), "=1808" if the 1808 table has the same value)

**~ (A–D)** (49): 43~ a (5/7, =1808); 47~ -cep- (2/2); 91~ au- (6/8, =1808); 173~ autre (4/4); 175~ -ba- (1/1, =1808); 178~ beau- (1/1, =1808); 195~ qu (2/2, =1808); 243~ at- (2/5, =1808); 249~ aurait (2/3); 250~ ayant (3/3); 314~ apres (3/3); 347~ n (2/2); 384~ ami- (2/2); 388~ ap- (4/5, =1808); 422~ en (4/4); 424~ ne (1/2, =1808); 429~ il (2/2, =1808); 466~ ces- (5/5); 468~ char- (2/2); 497~ croit (3/4); 517~ bien (1/1, =1808); 534~ -ca- (3/3); 553~ -con- (6/6, =1808); 574~ -ce (3/3, =1808); 581~ et (3/3, =1808); 592~ -bi- (1/1, =1808); 598~ bon- (2/2); 617~ celle (3/3); 619~ cet (2/3, =1808); 625~ com- (1/1, =1808); 647~ crainte (2/3); 651~ -d (12/14, =1808); 694~ celui (3/3); 700~ ci (2/2, =1808); 730~ la (4/4, =1808); 772~ ces (3/3); 773~ cette (5/5); 795~ contre (2/2, =1808); 799~ cour (1/2, =1808); 800~ couriers (1/1, =1808); 837~ der- (1/1, =1808); 841~ de- (1/1, =1808); 867~ du (2/2, =1808); 911~ deman- (1/3, =1808); 916~ desire (2/3); 918~ devant (1/1, =1808); 934~ doit (1/1, =1808); 980~ de (3/3, =1808); 988~ demarche (2/3)

**" (D–I)** (48): 2" difficile (1/1, =1808); 17" -dra (1/1, =1808); 42" y (1/1, =1808); 68" depuis (4/4); 116" l (6/6, =1808); 118" -te (1/1, =1808); 136" declare (2/2); 142" de- (1/1, =1808); 160" dispositions (2/3); 170" dou- (2/2, =1808); 175" du (3/4, =1808); 194" on (2/4, =1808); 199" les (4/4, =1808); 226" etait (3/4); 243" -fe- (1/2, =1808); 270" ma (1/1, =1808); 278" un (2/2, =1808); 288" embar- (1/1, =1808); 299" espe- (1/1, =1808); 303" etre (2/2); 348" pas (2/2); 363" elle (2/2, =1808); 367" en (5/6); 379" ete (3/3); 409" fut (2/2); 425" que (12/12, =1808); 454" et (5/5, =1808); 456" etaient (2/3); 470" faire (8/10); 489" garnisons (2/2); 512" effet (1/1, =1808); 520" en (2/2); 531" et (2/2, =1808); 538" eux (1/1, =1808); 557" forcer (1/1, =1808); 577" de (16/17, =1808); 583" de (5/5, =1808); 601" -ges (2/2); 615" guerre (1/1, =1808); 660" des (9/9); 663" que (5/5, =1808); 727" jamais (2/2); 805" -lie (1/2, =1808); 826" generale- (1/1, =1808); 883" au (2/2, =1808); 893" s (2/2); 902" es- (2/2); 957" ici (3/3)

**v (I–O)** (38): 29v leur (3/3, =1808); 68v influence (1/1, =1808); 73v -te (2/2, =1808); 118v -te (1/1, =1808); 130v il (4/5); 135v -pa- (1/2, =1808); 142v in- (2/3, =1808); 175v laquelle (3/3, =1808); 176v -le- (5/5, =1808); 180v les (4/5, =1808); 185v lieu (2/3); 199v me (4/4, =1808); 208v ils (1/1, =1808); 211v em- (2/2); 258v lettres (2/2); 301v jour- (2/2, =1808); 343v lon (8/9, =1808); 348v l (5/8); 364v memel (3/3); 370v mais (2/2); 424v -le (1/1, =1808); 459v -ment (13/15, =1808); 475v mon (3/3, =1808); 476v monsieur (7/9, =1808); 528v me (4/4, =1808); 538v -mes (2/2); 553v monsieur (4/5, =1808); 589v lui (5/6, =1808); 619v ministre (3/3); 631v mot (2/2, =1808); 662v -se- (3/3, =1808); 695v millions (8/8); 813v en (4/4, =1808); 881v je (2/2); 961v est (2/2); 966v et (5/5, =1808); 968v que (4/5); 989v vouloir (1/1, =1808)

**unmarked (O–S)** (60): 8 ont (2/4, =1808); 103 opinion (1/1, =1808); 114 a (3/3, =1808); 123 -sir (2/2); 133 par (5/6, =1808); 154 point (1/1, =1808); 165 pre- (1/1, =1808); 184 que (4/6, =1808); 201 on (3/3); 210 par (4/4, =1808); 230 plus (4/4); 237 pou- (3/3); 259 qu (4/5); 262 question (2/2); 275 du (10/12); 289 part (4/4); 291 pas (2/2); 302 plai- (2/4, =1808); 311 possible (3/3); 324 pro- (5/5, =1808); 362 paix (2/3); 376 peut (2/2); 414 que (7/7); 429 en (8/8); 431 me (2/2); 432 s (3/5); 441 parceque (1/2, =1808); 453 peutetre (3/3, =1808); 472 -pres- (4/4, =1808); 476 prince (2/2, =1808); 493 quil (10/10); 494 quon (5/5, =1808); 500 en (2/2); 558 satis- (1/1, =1808); 568 se (1/1, =1808); 575 ses (8/8); 589 ras- (2/2, =1808); 590 re- (3/3); 610 -res- (2/2); 614 res- (2/2); 624 roi (11/11); 653 ce (2/3); 703 -ront (2/2); 709 sa (3/3); 730 d (2/2, =1808); 732 il (3/3); 739 ne (11/11, =1808); 778 roi (7/7); 804 -ser- (5/5); 819 rapport (2/2); 828 regarde (2/2); 838 re- (2/2); 843 reso- (1/1, =1808); 879 sem- (2/2, =1808); 890 a (3/3); 896 si- (6/11, =1808); 909 sous- (3/3); 926 sup- (3/3); 932 surtout (2/2); 983 son (3/3)

**: (S–V)** (37): 42: la (5/6); 48: le (6/6, =1808); 61: son (8/8); 86: sur (7/7, =1808); 91: -tant (4/4); 116: -tal (2/2); 178: -tes (3/3); 179: -ti- (2/3); 216: sont (2/2, =1808); 253: ter- (5/6); 257: -tion (5/6, =1808); 261: -toit (1/1, =1808); 265: tout (8/8, =1808); 314: -ve- (2/2); 348: en (3/6, =1808); 349: il (1/1, =1808); 351: que (4/4, =1808); 424: ce (4/4); 454: une (3/4); 468: -ve- (2/2); 504: -ne- (6/8); 507: d (2/2); 530: un (5/6); 531: une (2/2); 592: troupes (2/2); 607: un (4/4); 608: une (5/5); 626: ver- (2/2); 655: a (5/5); 656: de (1/1, =1808); 670: veut (3/3); 784: -ze (2/3); 852: vous (2/2); 894: l (5/6); 904: vivement (2/3); 928: vou- (2/2); 984: -vo- (2/2, =1808)

**+ (names/titles)** (13): 45+ y (2/3); 324+ sa (3/3, =1808); 341+ -s (3/3); 418+ a (6/6); 530+ saxe (4/4); 583+ berlin (3/3); 602+ prusse (3/3); 663+ l (2/2); 666+ hambourg (2/2); 738+ la (3/5, =1808); 752+ la (1/2, =1808); 757+ varsovie (2/2); 872+ que (2/2, =1808)

**= (rare)** (2): 92= il (2/2); 212= et (5/5)

### 4b. Disagreements with the existing key

* `950+`: the existing key has *L'*; Berlin has **de** 5× (before names: *de Hollande / Russie / Westphalie*).
* `62~`: the existing key has *aux*; Berlin has **af-** (affaires ×3, affecté, afin).
* `865`: the existing key has *samedi*; one Berlin witness (94) has *seroit*. Unresolved.
* Spelling or segmentation only: `135` paroit/parait, `572` -sent/sen-, `390v` -mis/mise, `497v` -niere/ni-, `136` Parti/partie.
* The 1808 MED/LOW values contradicted by Berlin alignments: `429` en (not -tres), `575` ses, `61:` son, `470"` faire, `418+` à, `42:` la, `655:` à, `212=` et, `732` il, `590` re-, `250~` ayant, `617~` celle, `694~` celui, `772~` ces.

### 4c. Validation (leave one despatch out)

For each of the six pairs, I rebuilt the key from the other five and decoded the held-out despatch blind. I scored it with the same LCS measure against its clear copy.

| held out | strong-key word precision | words decoded | permuted-key control |
|---|---|---|---|
| 57/1806 | 0.79 | 221 / 542 | ≤0.41 |
| 94/1807 | 0.76 | 109 / 326 | |
| 65/1806 | 0.70 | 61 / 149 | |
| 81/1806 | 0.85 | 117 / 282 | |
| 65/1807 | 0.76 | 123 / 327 | |
| 97/1807 | 0.77 | 163 / 411 | |

The gap over permuted-key controls is 0.41–0.55. Adding single-witness entries raises recall but drops precision to 0.65–0.74; adding conflicts drops it to 0.56–0.65. Group coverage of a held-out despatch: about 37 % by strong entries, about 13 % by singles, about 14 % conflict, about 10 % null?, about 26 % never seen. **So the extended key roughly doubles the words the 1808 table decodes, but blind it reads about 1/3 to 1/2 of a despatch at about 3/4 precision.**

Example, 65/1806 held out (key from the other five; `report/heldout_65-1806_reading.txt`). Of 219 groups, 42 % are aligned (strong), 53 % with singles and 1808, 19 % bracketed, 11 % null?, 16 % conflict:

> … que ces jours … lettres de … ministre du roi a … prus- · monsieur la [fo]res … ve[r]balement que de · son … avec plaisir · que … recon… estpret … tout … depuis envi… jours … tellement satis- · de la … est plus … se que jamais a … au[devant] de tout ce qui peut lui faire plaisir … mot de la part de … et … amicale du roi pour … son avenement … pour sa reconnaissance …

Clear copy: *« … ces jours derniers le Roi a signé les lettres de créance de Mr de Humbold, nommé Ministre du Roi à la Cour de Naples. Monsieur La Forest avait témoigné verbalement que l'Empereur son maître verrait avec plaisir que la Prusse reconnût Sa Maj. Napolitaine … Depuis environ quinze jours, on est tellement satisfait de la France, qu'on est plus disposé que jamais à aller au devant de tout ce qui peut lui faire plaisir. Un mot de la part de Sa Majesté Impériale, et une lettre amicale du Roi pour annoncer son avènement suffiraient pour sa reconnaissance … »*

The topic can be recovered blind, but not the names, the numbers, or who does what to whom.

## 5. Despatches without a clear copy (step 3)

**I paged all 581 scans of inv. 260** at 500 px (`tools/fetch_small.sh`, 3 s apart, plus the earlier thumbnails), made contact sheets, and enlarged every spread that showed number groups. **I found no ciphered despatch without a clerk's clear copy.** Every cipher sheet I found is followed or interleaved by a copy, or is the second sheet of a despatch whose copy sits between its two cipher sheets (the pattern confirmed by alignment for 81/1806 and 97/1807):

| cipher pages (scan) | copy (scan) | note |
|---|---|---|
| 0076R–0077L | 0077R | 65/1806, used |
| 0086R–0087L, 0089R | 0087R | second sheet after copy |
| 0090R–0091L, 0093R–0094L | 0091R–0092L | no. 69; 0093R–0094L ends with the signature, so it is the second sheet (the earlier "0093 uncopied" candidate) |
| 0132R–0133L, 0135R–0136L | 0133R–0134L | 81/1806, used |
| 0142R?–0143L, 0145R | 0143R–0144L | |
| 0148R–0149L, 0151R | 0149R–0150L | |
| 0152R–0153L, 0155R | 0153R–0154L | |
| 0164R–0165L, 0167R | 0165R–0166L | |
| 0176R–0177L, 0181R?–0182L | 0177R … | |
| 0378L | 0378R | |
| 0387R | 0388R (no. 52, signed copy) | |
| 0424L, 0426R, 0427L (0428 is a re-shot of 0427) | 0424R, 0427R | |
| 0441R–0442L, 0444R | 0442R–0443L | 65/1807, used |
| 0445R–0446L | 0446R–0447 | |
| 0459R–0460L, 0462R | 0460R–0461 | |
| 0530R–0531L, 0533R | 0531R–0532L | |
| 0534R–0535L | 0535R–0536L | |
| 0540R–0541L, 0543R | 0541R–0542L | |
| 0548R–0549L, 0551R–0552L | 0549R–0550L | 97/1807, used |
| (57/1806, 94/1807: repo targets) | | |

Caveat: I identified these at 500 px by eye. A short ciphered postscript or a cipher passage inside a clear letter could have been missed. The "(2nd sheet)" attributions follow from the signature position and the filing pattern; except for the four pairs used, I did not check them by alignment.

So **no despatch was "newly read" in the sense of the brief**: inv. 260 appears to contain no uncopied cipher. The coverage figures that would apply to such a despatch are the held-out figures in §4c: about 37–42 % of groups read strongly, 50–55 % with provisional entries, at about 3/4 word precision.

**The useful by-product:** at least **14 further cipher/clear pairs** in inv. 260 have not yet been transcribed. Aligning them in the same way would roughly triple the witness base and is the realistic way to a full key.

## 6. Bracketing (step 4)

`tools/decode.py` marks an unread group `[lo…hi]` between its nearest strong, word-initial, non-frequent neighbours in the same mark section. I tested this on held-out alignments (`tools/brk_eval.py`):

* The section letter range alone holds for 88 % of word-initial non-frequent pieces (935/1068).
* The two-neighbour bracket contains the true 2-letter prefix for only **39 %** (127/329) of unseen groups.

Bracketing therefore gives a rough letter range at best, and the readings show it only as `[lo…hi]`, never as text.

## 7. Blockers and caveats

* All transcriptions are by eye from scans and are single-pass. Marks are the main error source: `"` vs `v` vs unmarked, and `:` vs `;`.
* 430 entries rest on one witness, and 211 codes have conflicting alignments, mostly homophone-heavy syllables and copy variants (the clerk copies paraphrase in places).
* Within-section order is weak, so unseen codes cannot be guessed.
* The 1806 `verify.py` assertion failure is pre-existing; the repo maintainer needs to regenerate `decryption.tsv`.
* I did not transcribe the 14 untouched pairs (§5); that is the next step.

## Files
* `report/berlin_key.tsv`: the full key with classes and evidence
* `report/tr65_1806.tsv`, `tr81_1806.tsv`, `tr65_1807.tsv`, `tr97_1807.tsv`: the new transcriptions
* `report/heldout_65-1806_reading.txt`, `…_groups.tsv`: the blind reading, group by group with status
* `data/al*.tsv`: the final alignments; `data/fr*.txt`: the clear copies as transcribed
* `tools/`: aligner, consolidation, decoder, control and evaluation scripts
