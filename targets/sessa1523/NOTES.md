# Duke of Sessa → Charles V, February–April 1523 — RAH Salazar A-27 (9/27), DECODE R9660–R9666

Status: read (2 Jan 2027). R9660, 20 February 1523: 1,702 of 1,990 cipher words (85.5%), by Mikael Hammarlind (issue #5901), with the key of sessa1524; grade B. R9665, 26 April: 16 of 17 (94.1%). R9661-R9664 were deciphered at the time and are in Bergenroth; they are not transcribed here. R9666 is clear.

Older notes below say that R9660 is "decoded, not read". That was so until 1 January 2027; the section "R9660 read, 2 January 2027" has the present state.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **R9665's three cipher
runs read** (two confirmed by the contemporary glosses). **R9660 is decoded, not read**: open groups and spelled
letters in nearly every line, only phrases can be built (10% of sentences clean, `docs/_check_reading.py`). The
~57% below is the share of tokens given a value, withdrawn as a reading figure; about 2% of the transcribed cipher
tokens read (estimated).

23 Oct 2026, re-read (REREAD_BRIEF batch b34, Claude Opus 5.5; `R9660_reread_log.md`): **R9660 kept decoded, not
read.** No text of it is reachable: the seven DECODE records of RAH 9/27 (R9660-R9666) and the neighbours R9656-R9659,
R9667-R9669 hold no decipherment; f. 141r is marked *Dup.da* (the duplicate); CSP Spain 2 has no Sessa letter of 20 Feb.
The sessa1524 key values of passes 16, 17 and b23 were applied for the first time (`reading_r9660_b34.txt`,
`research/reading_audit/b34_sessa_apply.py`): hole rate 0.28 -> 0.21; values that fail in an R9660 context (`cas`,
`rac`, `sir`, `le`, `nuf`, `foh`) left open here. Only the first cipher paragraph of f. 141r builds sentences:
`R9660_reading.md` (partial, 0.273 plain / 0.727 explicit holes), `R9660_en.md`.

Catalogue entry 146 ("Luis Fernández? (Sesa) to unknown recipient, 7 ciphertexts"). Worked 2026-09-21.

## 1. Identification: seven despatches of the Duke of Sessa to Charles V

RAH signatura 9/27 is **Colección Salazar y Castro A-27**. "Luis Fernández" is Luis Fernández de Córdoba, 2nd Duke
of Sessa, imperial ambassador in Rome (not his secretary); every letter is headed *S. C. C. M.*, so the recipient
is the Emperor. "Sesa" is right for the first letter only, which is dated from his duchy. Dates are read from the
letters' own date lines; CSP = Bergenroth, *Calendar of State Papers, Spain* vol. 2 (1866).

| DECODE | ff. | date line | CSP vol. 2 | status |
|---|---|---|---|---|
| R9660 | 141–147 | "En Sesa a xx de hebrero de 1523" | not calendared | cipher, **no decipherment** |
| R9661 | 149–152 | "En Roma, miercoles iiij de março 1523" | no. 534 (from the f. 190 copy, "cipher with contemporary deciphering") | duplicate of CSP 534 |
| R9662 | 308–326 | [12 Apr 1523] | no. 541, "a duplicate of the preceding despatch" | duplicate of CSP 540 |
| R9663 | 327–341 | [11 Apr 1523] | no. 540, ff. 327–343, "autograph in cipher, contemporary deciphering" | in print (calendar) |
| R9664 | 418–422 | "De Roma xxv de abril 1523" | no. 544, ff. 424–430 deciphered | duplicate of CSP 544 |
| R9665 | 437–438 | "De Roma xxvj de abril 1523" | not calendared | short, mostly clear |
| R9666 | 439–441 | "De Roma … abril 1523" | no. 545 (27 Apr, arrest of Cardinal Soderini of Volterra) | clear, "autograph" |

So four of the seven are the letters (or duplicates of letters) whose content Bergenroth calendared in English from
the court's decipherments kept in the same volume (ff. 190, 342–343, 424–430). Those decipherment leaves are not in
the DECODE records, so DECODE marks the ciphertexts "Non-decrypted".

## 2. The cipher is the 1524 Sessa cipher

The same code groups as [sessa1524](../sessa1524/NOTES.md) recur on every page: `gap` que, `sof` de, `suf` de la,
`qib` el, `mus` la, `kef` lo, `dim` se, `cob` si, `ka` le, `coh` Su Santidad, `bas` V.Md., `Jap` papa, `pu3 qes`
franceses, `lip` ningun-, `put` forma, `log` muy, `sis` despues, `njn` ha, the `f~` clear/cipher switch and the
`v db` null opener. The key rebuilt there (about 110 groups plus the letter alphabet, from the court's decipherments
of 1523–25 letters) applies unchanged.

## 3. Sample reading (R9660, uncalendared)

The second cipher paragraph of f. 141r read by eye with the 1524 key: [reading_f141_sample.txt](reading_f141_sample.txt) (superseded by section 5). About
half the tokens resolve at once (*muy despues … a V.Md. de la … forma que el papa … de franceses … a ver a Su
Santidad* [clear: *mas con color*] *… de ningun …* [clear: *disposicion de entender*] *… lo que V.Md. …*).

## 4. Where it stops

Outcome: **identified; four letters already in print (calendared from contemporary decipherments); the two
uncalendared cipher letters (R9660, 20 Feb; R9665, 26 Apr) read in part only.** A full reading of the ~50
cipher-bearing pages is a transcription job with the existing key (the token-tile method of sessa1524), not a
cryptanalytic one; nothing about the cipher remains unknown beyond the groups already open in sessa1524. Next
step if resumed: tokens.py over R9660 ff. 141–147, then read against key_working.md; for the calendared letters,
compare Bergenroth's abstracts with the ciphertext as a check on the key.

Images: `img/` (DECODE, fetched with the saved cookie; RAH permission required, git-ignored). Metadata: `decode/`.

## 5. Follow-up (21 Sept 2026): R9660 and R9665 run through the key

**R9665 (26 Apr 1523): read in full.** Three short cipher runs in a clear letter ([reading_r9665.txt](reading_r9665.txt)).
f. 437r: *Su Santidad por esta bula es declarado contra Francia*, confirmed token for token by a contemporary margin
note, which also gives the one new group `hef` = *por*. f. 437v: interlinear decipherments of the time, *…al de Ancona*
(Cardinal Accolti, "muy buen servidor de V. Mt.") and *Su Sd. mejoro ayer*.

**R9660 (Sessa, 20 Feb 1523): transcribed in full, read in part.** A fair copy in a clean hand, ff. 141r–147r, about
2,050 cipher tokens: [reading_r9660.txt](reading_r9660.txt) (two parts). About 57% of tokens resolve; most of the rest are code groups
(~150 distinct, listed with contexts at the end of each file). The margin notes are the copyist's restored omissions,
not decipherments. New values from the two halves (they independently agree on `boz`, `z`, `q`) are in targets/sessa1524/key_working.md
pass 15; each half's values were then retried on the other (e.g. `yim` = duque reads in both).
Content: Adrian VI stands irresolute towards the French and refuses to join the league or give French envoys a
safe-conduct; the viceroy Lannoy's visit to Rome; Francis I's plan to take a third of church revenue in France; the
Swiss envoys' pay; the Duke of Bari (Francesco Sforza); Modena and Reggio against Alberto Pio da Carpi, committed to
Cardinals Volterra, Monte and Iacobacci; Soderini (Volterra) making war on the Medici "como enemigo" with the Pope's
favour; Siena after Petrucci's death (Francesco and Fabio Petrucci); the Datario, the bishopric of Tortosa; Rimini settled.

## Remaining gaps
- R9660: 98 words or places with an open code group or unread, 49 doubtful words, and 129 places where groups with a key value have no word in the text - blocker: open-codes; `R9660_interlinear.txt` shows each place
- R9660 f. 143v lines 1-3: the signs are transcribed, no reading yet (12 groups) - blocker: open-codes
- R9660 decipherment (of this duplicate or of the first copy), if it survives - blocker: needs-physical-access; RAH volume 9/27, not imaged (seven DECODE records only; RAH Biblioteca Digital refuses automated access)
- R9660 doubtful signs: which signs *xan* and *xar* stand for on ff. 145r and 145v, and lines 143v l. 16, 145v l. 11 and 146r l. 8, which the re-read of 12 Nov 2026 did not check - blocker: illegible; not settled from the posts, the DECODE image has to be opened
- R9661-R9664 cipher text re-read (CSP 534, 540, 541, 544) - blocker: needs-physical-access; read at the time and calendared by Bergenroth; the full decipherments are those same unimaged leaves
- groups open in the sessa1524 key (vo, per, hay) - blocker: needs-physical-access; inherited, no attestation in any decipherment on DECODE

## Escalation
- [x] siblings: all seven records R9660-R9666 fetched and dated; the sessa1524 sibling key identified from shared groups
- [x] clear-pages: every page of R9660-R9666 opened; the only glosses are R9665's (read) and R9660's copyist insertions (not decipherments); the decipherment leaves ff. 190, 342-343, 424-430 are not in these seven records (neighbouring DECODE records R9656-R9659, R9667-R9669 searched 23 Oct 2026: none)
- [x] known-keys: sessa1524 key_working.md applied; it fits unchanged
- [x] print: Bergenroth CSP Spain vol. 2 matched by folio (nos. 534, 540, 541, 544, 545); R9660 and R9665 not calendared
- [x] key-rebuild: 15 values added from R9660/R9665 context and the R9665 gloss (key_working.md pass 15)
- [x] retry: both halves of R9660 re-read with the pass-15 key; remaining groups have single or context-poor occurrences
- [x] retry: 23 Oct 2026 (b34) pass 16/17/b23 values applied to R9660, f. 141r paragraph re-checked at full size and built into sentences; rest kept decoded, not read

- [x] retry: 1 and 2 January 2027, the whole letter read with key KS4 of sessa1524 and the values of `gloss_values_5898.tsv` (Mikael Hammarlind)

Outcome class: an audit on 21 Sept 2026 set this target to "already solved" because the court deciphered these
letters at the time. That applies to R9661-R9664 and to R9665's short runs, but not to R9660: it has no decipherment
bound with it and is not in Bergenroth. Its reading here (section 5, ~57%) is this project's own, so the class
stays "read in part". (2 January 2027: both letters are above the bar of 75%, so the class is "read".)

## Sign-by-sign re-read of R9660 ff. 141v-146v, 12 Nov 2026 (Brice Dudout)

The gap "R9660 spelled runs that do not form words as transcribed, ff. 141v-146v" was attempted: the six pages were
re-read sign by sign on DECODE R9660 at full size against the b34 (a) lines. Part 1's sign written ꝍ is two signs
(a 6 with a top bar = r; a z-hook over o = s, part 2's ꝛo); a flat-topped g with a flag is d (pudiera, pedir, sin
duda, auditor); a reversed c with a stroke is q (conquistar, asiento que, ynquietud); the angle sign is ñ (compañia,
engañados, cuñado, dañaria); part 2's "ges" is qes = es (es justo, escusa, esperanças, restitucion). 124 lines change;
the transcription and 25 doubtful signs were frozen by SHA-256 before decoding. One pre-registered measure on those
lines, with one fixed key built from b34's own values: -2.423 against -2.453 per character for b34 (a), all 400
controls below (a quote-tracking bug in the frozen script skipped about half the portion; fixed, -2.507 vs -2.518,
controls below; the fix was made after the first result, and the frozen run itself passed both pre-set criteria; the gain over
b34 under one key is small, 0.03 and 0.01 per letter: the measure shows the re-read is not worse and carries Spanish, not an
improvement of substance). By the README rule a word that holds a value used from context only (x = r in resolve / restante /
Volterra, ε = i in hizieron, 9 = d, xir = cardenal) is a hole, not read: ff. 141v-146v go from 2,479 to 2,634 of the tokens sure
(69.7% -> 73.4% of 3,556 / 3,587), and 82 -> 188 more are "probable" with a context-only value; the contributor's own figure,
sure + probable, is 72.0% -> 78.7% (re-read lines 70.5% -> 80.0%). Either way R9660 stays under the bar
(`_check_reading` clean share unchanged, 0.175 -> 0.167); most of what is left is the ~100 unattested code groups. The
context-only values are not added to the key. Order of events (frozen hashes dated 12:16-12:18) by the contributor's record;
the check of signs was made with b34's (b) readings in view, so it is not a blind reading. Details: [`dudout/README.md`](dudout/README.md).

### Integration check (12 Nov 2026)

Reproduced: `scripts/measure_reread.py` (-2.4227 vs -2.4533, controls max -2.7277, p 0.0025) and
`measure_reread_fix.py --per-line-quotes` (-2.5066 vs -2.5181) give the stated figures; the frozen SHA-256 prefixes match.
`scripts/count95.py` on the shipped reading file gives 2,656 sure + 190 probable + 741 unresolved of 3,587 (79.3% sure or
probable, 74.0% sure only), not the 2,634 + 188 + 765 (78.7%) of `count95.txt`: the committed figures are kept, the
difference (0.6 point) is noted. Corrections: strict share used as the headline (sure only; probable = context-only values
are holes), the quote bug named as a change made after the result. Not checked: the sign changes against the DECODE
images (login).

## Values from three other deciphered letters, 1 January 2027 (Mikael Hammarlind, issue #5898)

The gap "about 100 code groups unattested in any deciphered Sessa page" gets smaller. Mikael Hammarlind, with Claude, took values from three letters of Sessa that carry a decipherment of the time, or have a copy that does ([issue #5898](https://github.com/dbourdeau/cyphersolver/issues/5898)):

| letter | deciphered copy | second copy, marked "Non-decrypted" in DECODE |
|---|---|---|
| Rome, 29 Aug 1523, CSP Spain 2 no. 595 | R9787 | R9775 |
| 13 Sept 1523, CSP no. 599 | R9836 | R9835 |
| Rome, 28 Oct 1523, CSP no. 606 | R9841 | R9840 |

So R9775, R9835 and R9840 were read at the time; nothing in them is a first decipherment. M. V. Prizmic used R9836 and R9841 before for key values (so the contributor).

`gloss_values_5898.tsv` lists each group with its value, its source and its places in R9660. Examples: *rap* = duque de Milán, *goc* = Próspero (Colonna), *lo ror* = mil ducados, *Jam* = orden, *gab* = provee-. With them whole clauses of R9660 come out, among them 142v.3-5: no diligence has been enough, and now Próspero thought that all should contribute [..] thousand ducats a month, and that Florence should begin.

- **Checked here:** nearly all his groups stand in Brice Dudout's transcription where he says. Three line numbers are corrected (*gab* 143v.10, *kaz* 145r.12, *hel* 143v.8).
- **Kept apart:** *vum* (cifra) and *vun* (claro) are two groups. *lo* is mil here, while perez1526 has ñ for it.
- **Not new:** *kaz* (-mente) was in the sessa1524 key and *qu* (efecto) in perez1526.
- **Tentative:** values that rest on the sense are marked so in the file, and a word on them is a hole.
- **Not checked:** the DECODE images and the glosses. R9660 was not counted again; it stays decoded, not read.

## Read share over cipher words only (16 Nov 2026)

README Conventions now count the read share over the words written in cipher only. `R9665_reading.md` marks the three
cipher runs in ⟦ ⟧ and quotes clear words around them, so the cipher was taken as the ⟦ ⟧ spans: "Su Santidad por esta
bula es declarado contra Francia", "[?los] al de Ancona", "Su Santidad mejoro ayer". That is 17 words, 16 read;
[?los] is doubtful (the clerk's gloss is partly covered and the alignment of the name is tentative).

- R9665: 0.96 (whole excerpt, clear included, not the measure) -> **0.941** (16/17). Read -> **read in part**.
- R9660: decoded, not read, unchanged.

The target stays read in part. Every sign of R9665 has a value from the key or the gloss; the doubtful word is
under a partly covered gloss on the leaf (reading_r9665.txt). Remaining gaps and Escalation are unchanged.

## R9660 read, 2 January 2027 (Mikael Hammarlind, issue #5901)

Mikael Hammarlind, with Claude, read the whole letter and posted it as connected Spanish ([issue #5901](https://github.com/dbourdeau/cyphersolver/issues/5901)). Transcription: Brice Dudout (ff. 141v-146v) and this folder (f. 141r). Key: KS4 of sessa1524, with the values from R9787, R9836 and R9841 and some from perez1526.

| file | what |
|---|---|
| `R9660_reading.md` | the letter, cipher in ⟦ ⟧, holes marked; *kor* = menos put in from his later correction |
| `R9660_en.md` | English, made at the review from his Spanish |
| `R9660_interlinear.txt` | his line file: signs with values, rebuilt for the review by automatic alignment |
| `hammarlind/` | his key table, his list of differences from Dudout, his word count |
| `count_r9660.py` | our word count |

**Count.** The text has 1,849 cipher words, of which 1,702 are sure. Two kinds of gaps are not marked in it: 192 groups with a key value, at 129 places, that have no word in the text, and the 12 groups of f. 143v lines 1-3. Each place or group is one hole: **1,702 of 1,990 = 85.5%**. His own count is 1,710 of 1,850 (92.4%). The review first gave 1,705 (85.7%); with both halves of a split bracket such as [van ler] taken as holes it is 1,702.

**Key test at the review.** Of 2,619 groups with a KS4 value that are sure and aligned, 2,351 agree with the key and 128 more differ only in spelling (94.7%). The other 140 were not gone through one by one.

**Not the same as `dudout/`.** The counts there (73.4% sure, 78.7% with probable words) are of an earlier decode with another test; they stay as they are.

**Changed against section 5.** In his text *yim* is arçobispo (the Archbishop of Bari, not the Duke), from R9840 compared with R9841; his key table calls it tentative and in conflict with KS4 (duque). *gam* is quanto, not como.

**Not checked.** The DECODE images; the values from R9787, R9836 and R9841 against those records; about 11 words whose value rests on the sense alone (*leh* muerte, *3im* aun, *fih* respondi-, *sat* determina-). Ff. 144r and 147r are almost wholly clear and are not in the reading. The letter has no decipherment of its time that is known, and is not in CSP Spain 2; the first copy has not been found.

## Transcription doubts

No image was opened for this section. "Image" means the contributor's own look at the DECODE image, as he reports it; the full list is in `hammarlind/differences_vs_dudout.md`.

- *kor* (141r) - read: menos; checked: image (not at the review), decode; the contributor's later correction, "Al menos, con la certeza".
- *gez* or *qeg* (142r.17) - read: qeg, enbaxador; checked: image (contributor), decode, transcription; Dudout has gez.
- *lax* or *gib* (142r.7) - read: gib; checked: image (contributor), decode, transcription; he does not say which group of Dudout it replaces.
- *boz* or *hoz* (145v.7) - read: hoz, prometi-; checked: image (contributor), decode, transcription; Dudout has boz.
- *bop* or *vop* (146r.14) - read: vop, Columna; checked: image (contributor), decode, transcription; Dudout has bop.
- *lym* or *hin* (146v.2) - read: hin, poco; checked: image (contributor), decode, transcription; Dudout has lym.
- *xan*, *xar* (145r.7, 145v.18, 145v.22) - read: buen, camino; checked: image (not settled), decode, transcription; Dudout has ꝛan ꝛan at 145v.22 and no such sign at the other two places; the contributor cannot settle it. Open.
- f. 143v lines 1-3 - read: no reading; checked: image (not opened), decode, transcription; 12 groups, open.
