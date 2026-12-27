# Kerlérec to the Marine minister, 1759: three cipher despatches without a period decipherment (nos. 206, 207, 215)

Status: read in part, open avenues (538 of 578 cipher words, 93.1%, 26 Dec 2026 with one sign settled by context; image alone 537 of 578, 92.9%, recount of 20 Dec 2026; written up, docs/kerlerec1759.html, page re-read owed after PR #2906). The count of 20 December replaces the earlier integration and preliminary figures.
The [ledger](readings/word_spans.tsv) gives the key output. French prose and translation supply context.

## Three dispatches, counted from the transcriptions on 20 December

Andrew Beling with AI agents (GPT-6) prepared and checked this revision. The independent check
traced each of the 41 open words from the ledger to the raw decryption and both languages.
No. 207 alone cleared 95% numerically; since 26 Dec 2026 no. 215 does too (177 of 186, see "26 Dec 2026: a doubtful sign settled by context"). The three dispatches remain grouped as a partial
reading. The earlier grades and counts below refer to the earlier files.

| No. | Cipher words | Read | Fold | No key | Other doubts |
| --- | ---: | ---: | ---: | ---: | ---: |
| 206 | 290 | 263 | 17 | 2 | 8 |
| 207 | 102 | 98 | 2 | 0 | 2 |
| 215 | 186 | 177 | 7 | 0 | 2 |
| Total | 578 | 538 | 26 | 2 | 12 |

Run python3 -I scripts/verify_spans.py --list here. It consumes all 1,100 source positions in order,
including folded edges. It checks the lower numbers against the filed group lists, rebuilds each
word from the December 20 key and refuses any mismatch. An @ is a lost span, * is an unknown
value and ^ marks an exclusion. The last column can only withhold a word. Literal text retains
spellings and inflections, including the use of u/v and i/j alike.

An independent AI reader made a new division into words, checked here against a separate alignment of
key output with the French. Clear insertions (religieux, Monseigneur twice, Enseigne) and numerals
300 and 2000 are outside the count. The placeholder after 300 is recorded as a line end. The lost
span and ut in no. 206 are conservatively two holes. The cut end after 411 in no. 215 is counted in
cette, once. The gap after pour on line 8 remains open. Word boundaries at the fold are editorial.
The old parser for 585 words is unavailable. The generic reading_measurements.json includes clear text.
The transcriptions retain doubts, including 264 at f. 81v line 1 and 289 at f. 111r line 17,
confirmed on the photographs. The unresolved 325 and 411 are withheld.

The profile points to the checked French and English files in readings/. Brackets mark losses,
disputed forms and supplied sense in the normalized text. Literal spellings are available in the
ledger. The three key_output files give the unedited values by manuscript line. In that raw layer
the lookup for 300 is france, and a trailing question mark retains a doubtful figure. In the prose
we treat 300 as a numeral, excluded with its following placeholder. The older root text files
accompany the earlier measurements. The command above checks the new files against the key.
Add --write to regenerate the three raw files.

**Two key details.** In no. 226, C13A 41 f. 147r line 1, 407 68 495 has the clerk’s representer.
In no. 194 f. 52r line 1, 68 178/660 gives presente. Two AI readers checked both images.
Use present here, with presen before plural s in the builder’s witnesses. This accounts for both
present in no. 207 and represente in no. 215. For 577 the clerk column has facon, where the old
lookup printed faeon. Its place after par remains doubtful. These updates leave the frozen tests intact.

**Additional image check.** On no. 228 f. 53r the independent reader agreed on 28 of 29 groups
before comparison and confirmed 407 at line 2 group 7 on enlargement. On no. 72 f. 105v lines 3–4,
17 of 17 agreed, including 225 followed by 304 across the break. The manuscript evidence supports
libre, although the sense remains uncertain. The 18 December account below records the earlier pass.

## Earlier work

Class: read in part (read with known key). The key is the Marine ministry clerks' own decipherments of twelve other
Kerlérec despatches (two in the first round, ten more in the follow-up of 14 November 2026, below), cut into
code-and-word pairs, and completed from Pusch's printed code book for the 9 codes (11 groups) the clerks' pages
transcribed so far do not give. This is not an independent solution.

**Who read what.** The ministry's clerks deciphered nos. 194 (1759) and 228 (1760) on receipt, between the lines; those
glosses are the source of our pairs. They left nos. 206, 207 and 215 bare, and no period plaintext of them is known.
Donald E. Pusch, "Kerlérec's Cipher: The Code Book of Louisiana's Last French Governor", *Louisiana History* 49:4 (Fall
2008), pp. 463-480 (JSTOR stable URL https://www.jstor.org/stable/25478601, checked 15 Nov 2026), rebuilt the code book (Table 2, 547 of 700 entries) and says the three despatches "for which no plaintext
versions are extant" could be decoded with it (p. 468 and n. 13). He summarises the content of no. 206 (pp. 474-475:
devoted to Rochemore and those loyal to him, asks for their recall to France, sent by a Spanish priest bound for
Havana) and of no. 207 (p. 475: the Balize stripped of all cannon but two for signalling, its commander directed to
abandon the post if attacked), and shows the first coded lines of no. 215 as an image (p. 465). He quotes no French
from any of them. What we add is the first full text and translation of the three despatches, two transcriptions of
the code from the images, and a key tied to manuscript pairs with folio and line. Andrew Beling, with AI agents,
13-14 November 2026.

## Documents and limits of coverage

Archives nationales d'outre-mer (ANOM, the French overseas archives at Aix-en-Provence), COL C13A 41, Kerlérec to the
Minister of the Marine (Berryer), New Orleans. Viewer: [C13A 41](https://recherche-anom.culture.gouv.fr/ark:/61561/664449.2269381/daogrp/0)
(image numbers below are those of the viewer's first set, 302 views).

| no. | date | copy | folios (images) | code groups legible | lost in the gutter |
|---|---|---|---|---|---|
| 206 | 3 July 1759 | third | ff. 81r-82r (0162-0164) | 555 | at least 18 |
| 207 | 13 July 1759 | first, coded passage only | ff. 97r-97v (0194-0195) | 191 | 2 |
| 215 | 17 September 1759 | second | ff. 111r-111v (0222-0223) | 322 | at least 7 |

The versos run into the binding: one or more groups at the end of each line of ff. 81v, 97v and 111v are hidden. The
clear opening and closing sentences of each despatch, and the clear body of no. 207, are outside the declared units
except where quoted for context.

Files: `transcriptions/no*_pass1.txt`, `no*_pass2.txt` (second pass from the last line of each page upward, different
crops), `no*_reconciled.txt` (one disagreement in 1,068 groups, settled on the image: `readings/RECONCILE.md`);
`decoded_*.txt`, `reading_fr_*.txt`, `translation_en_*.txt`; `readings/no*_1759-*.md` (decode, normalised French,
English, words resting on Pusch, doubtful points); `readings/DOUBTS.md`; `readings/no*_side_by_side.txt` (each line
decoded with the full key and with the clerks' values only, so a reader sees which words rest on Pusch's values).

## What the despatches say

- **No. 206.** Sent in haste by a Spanish friar sailing for Havana. "The standard of revolt and independence" has been
  raised by an "infamous cabal" headed by Rochemore, with *Estrenan* the treasurer (spelled so in the cipher; the
  identification with Destréhan is ours), the family of the major Belile (Belle-Isle) with his son-in-law d'Orville,
  the Swiss captain Grondel, captains d'Erneville and d'Autrive, Mandeville and others. The horrors just done to him
  cannot be put in cipher. He asks for a strong frigate and 300 [?] Swiss troops, with orders to send the rebels to
  France for long imprisonment; the Swiss colonel Volant is furious with Grondel but kept the peace; the minister's
  despatches should be handed to the governor in person; no goods for the Indian trade are arriving.
- **No. 207.** Answering the officers' demand that a captain replace the chevalier de Villiers at the Balize, Kerlérec
  reports telling them that the post no longer commands the river mouth because the channel has moved; it once had
  thirty-odd cannon and now has two, good and bad, to answer ships' signals; and his orders were to evacuate it
  without difficulty at the sight of a certain number of enemies.
- **No. 215.** "Près de la moitié de la" (in clear) Choctaw nation is resolved to receive English traders; two years
  of efforts to bar them through the Alabama nations have failed for want of trade goods; the commandants of Tombecbé
  and the Alabamas report the traders on the march; a Choctaw war is feared that the colony cannot sustain; the
  garrison is short of nearly 900 men of 2,000; powder is nearly gone.

**Words that rested on Pusch's values alone** in the first round (220 of 1,068 groups, 124 codes; since the follow-up
of 14 November only 11 groups, see below): in no. 206 *infâme cabale*,
*indépendance*, *forte frégate*, *troupes*, and the *-ville* of d'Orville, d'Erneville and Mandeville and the *che*
of Rochemore; in no. 207 *évacuer*, *ordres*, *canon*, *tant bons que mauvais*; in no. 215 *traiteurs*, *hommes*,
*poudre*, *guerre*, *grand danger*. Without them those sentences are unreadable. Belle-Isle, Grondel, d'Autrive,
*Estrenan*, *suisse*, *révolte*, *deux*, *trente*, the Choctaw, the English, the Alabamas, *neuf cens* and 2000 are read
from the clerks' values alone. After the follow-up every one of the words listed here has a clerk's pair (all from
clerks' evidence alone except *danger*, cut with Pusch's table as dictionary); the 11 groups still on Pusch alone are
*vie* (twice), *heure*, *libre* (no. 206), *doute* (twice), *ab*(solument), *lors*, *difficulté* (no. 207), *fer[mer]*
and *frappe[r]* (no. 215). Since 18 Dec 2026 each of these also has a clerk's pair ("Finishing pass" below); no word of the three
despatches rests on Pusch's table alone.

## History and significance

Reading (what the despatches say) is above; this section separates established history, with its sources, from our
inference.

- Established. Kerlérec, governor 1752-1763, quarrelled from late 1758 with the newly arrived commissaire-ordonnateur
  Vincent de Rochemore; the quarrel, with officers and civilians taking sides, became known in France as the "affaire
  de la Louisiane" (Pusch 2008 p. 474, citing H. Gourmelon, *Le Chevalier de Kerlérec*, 2nd ed. 2004). In spring 1759
  the seizure of the Dutch ship *Texel* and in June the Rhode Island flag-of-truce schooner *Trois-Frères* (Captain
  Bull, taken at the Balize on 13 June 1759) set Rochemore's party against the governor; an officers' petition signed
  among others by d'Erneville, Grondel, d'Hauterive and d'Orville called Bull a spy and asked for the Balize command;
  Grondel, a captain in the Swiss troops, was on bad terms with his colonel Volant; the major Simarre de Belle-Isle
  backed Rochemore (Marc de Villiers du Terrage, *Les dernières années de la Louisiane française*, 1904, pp. 94-100).
- Established. A "feuille au Roi" of 9 October 1759 lists the persons Kerlérec complained of (Rochemore, his secretary
  Bellot, Belle-Isle, Destréhan, Fontenette, d'Erneville, d'Orville, Mandeville, Reggio) with the penalties approved;
  Rochemore was recalled, and in 1762 Belle-Isle and d'Erneville were cashiered and Kerlérec ordered Bossu, Grandchamp,
  Grondel, Rocheblave, Broutin, Mandeville and d'Hauterive back to France (Villiers 1904, pp. 140-142).
- Established. The Balize, built to guard the mouth of the Mississippi, had been left behind by the shifting mouth:
  in a letter quoted by Villiers, Kerlérec wrote that the island of the Balize, once a league offshore, was now a league
  and a half inland and the post useless (Villiers 1904, pp. 47-48).
- Established. Louisiana lacked trade goods and powder through the war and its Indian alliances depended on the goods
  (Pusch 2008 p. 475; Villiers 1904 p. 108, quoting no. 228 of 1760 on the Cherokee war and the English passage to the
  Choctaw); in February 1759 Pitt sent Amherst authority to attack Louisiana (Pusch p. 475 n. 32).
- Inference. The "horrors" of no. 206 are the late-June events of the Bull affair and the officers' petition
  (chronology from Villiers); the names in no. 206 largely match Villiers's cast (d'Erneville, d'Autrive/d'Hauterive,
  d'Orville, Grondel, Volant, Belle-Isle, Destréhan, Mandeville), though Villiers also names Reggio and Trent, who are
  not in the decode, and seems to make d'Orville Reggio's son-in-law where the cipher makes him Belle-Isle's. Whether
  the 9 October 1759 list drew on no. 206 cannot be told: no. 206 was the third copy of a letter whose other copies are
  not found, and Kerlérec complained of the same men in clear letters too.
- Inference. No. 207's Balize passage is Kerlérec's answer to the petition's demand for that command.

## System and key

Kerlérec's two-part numerical nomenclator, used unchanged 1755-1762 (Pusch 2008): about 700 numbers for letters,
syllables, words and names; nine letters have two homophones, which the code clerk usually wrote one above the other.

- `key/pairs_build.tsv`: 492 code groups from no. 194 (6 May 1759, C13A 41 ff. 51r-52v) and no. 228 (12 June 1760,
  C13A 42 f. 48r), each with the clerk's plaintext, folio, line and position; `key/pairs_heldout.tsv` the same for the
  held-out pages of no. 228 (ff. 48v-49r), aligned after the test. About 700 pairs in all.
- `key/key_manuscript.tsv`: our table, one row per code (164 codes), the clerks' reading, the number of pairs and the
  first locations. It is the key from the clerks' glosses, segmented with Pusch's table: the running gloss was cut into
  per-code pieces by an aligner that used his Table 2 as its dictionary, so it is not independent of Pusch.
- Comparison with Pusch (`key/compare_pusch.tsv`): 156 codes agree, 5 are spelling variants, 2 differ (198 *pre* where
  he has *considérable*, probably a clerk's slip for 190; 285 *tom* in *Tombekbé* where he has *ton*), 1 is not in his
  table (203, a slip for 230); 384 of his entries have no pair here.
- `key/pusch_values_used.tsv`: the 124 values taken from Pusch 2008 for codes used in nos. 206, 207 and 215 that have
  no clerk's pair, each with its page in his Table 2. His full table is not reproduced here.
- Code 208 is *cu* (Pusch p. 469 prose); an OCR slip in our extraction of his table read *eu*. Corrected after the test.

## Held-out test

Written and hashed before the held-out pages were transcribed (`test/TEST_PLAN.md`, sha256 in `test/TEST_PLAN.sha256`).
Frozen keys: merged key sha256 `b54686fb9b253cd0f1d089539fe0e4ace3ea4f0f0f949e6550ecc2c4b85cba89` (not committed: it
carries Pusch's whole table), key from the clerks' glosses `87f8ad9bc2d2a2e6ab0be7464652e4a90094c7547c018d65f41a52a4bb3ea9ef`
(`key/key_manuscript_frozen.tsv`). Held-out set: no. 228, ff. 48v-49r, 253 code groups scored.

| key | held-out groups decoding to the clerk's word | 200 shuffled keys, mean / max |
|---|---|---|
| merged | 243/253 = 96.0% | 10.8% / 17.8% |
| from the clerks' glosses (segmented with Pusch's table) | 198/253 = 78.3% | 16.4% / 24.1% |

Pass rule (merged key at least 85% and above every shuffle): passed. The merged key of this first test was built
from Pusch's full printed Table 2, which is not in this folder, so the 96.0% cannot be re-run from it; the committed key
files together give 232/253 = 91.7%, and the follow-up clerks-only key 93.7% (section "Follow-up";
`scripts/reproduce_figures.py` re-runs every figure). Caveat: Pusch's table was built partly from no.
228, so the merged key is not independent of the held-out despatch. Villiers 1904 p. 108 quotes the ministry's plaintext
of the same held-out lines, which agrees with our transcription of the gloss. Statistical validation of the reading
(`validation.tsv`, `docs/_validate.py`): pass (recorded in profile.json).

A second AI agent of ours, not shown the readings, confirmed 30 of 30 key pairs and 42 of 42 sampled groups on the page
captures and reran the test with identical numbers; its nine corrections are applied here.

## Prior readings and searches

- Period decipherment: none on any of the three leaves. C13A 41 (all 1,010 views of its three image sets) and C13A 42
  (all 638 views) were paged at thumbnail crops on 14 November 2026: no duplicate or triplicate of nos. 206, 207 or 215
  and no further coded passage beyond those Pusch lists. The bare code at C13A 42 ff. 42-47 (images 0085-0096) is the
  "Première" copy of no. 228, deciphered in its "Seconde" copy that follows it. Thumbnail paging can miss a single
  short coded line in a clear letter.
- Pusch 2008: see the top of these notes.
- Villiers du Terrage 1904 (archive.org full text, searched): narrates the June 1759 events from other papers; no
  summary of the coded parts of these three despatches.
- *Mississippi Provincial Archives: French Dominion*, vol. 5 (1984): its calendar of documents (p. 9, seen in the
  Internet Archive preview) lists for 1759 only Kerlérec's letter of 6 May; none of 3 July, 13 July or 17 September
  1759 is printed.
- Gourmelon 2003/2004: search-only on HathiTrust; not read.

## Integration check (14 Nov 2026)

Checked when pull request #586 was integrated (round 13).

- Counts reproduced with an own parser of the reconciled transcriptions: 555, 191 and 322 legible groups (1,068);
  3 without a value (107, 209, 591); 220 resting on Pusch's values alone (101 in no. 206, 56 in no. 207, 63 in
  no. 215); 27 gutter marks (18, 2, 7).
- Decoding: `scripts/decode.py` with the union of `key/key_manuscript.tsv` and `key/pusch_values_used.tsv` resolves
  552 of 555, 191 of 191 and 322 of 322 groups and gives the lines of `decoded_*.txt`.
- Held-out test. The sha256 of `test/TEST_PLAN.md` and of `key/key_manuscript_frozen.tsv` match the recorded values.
  Re-run with the key from the clerks' glosses: 198 of 253 = 78.3%, 200 shuffles mean 16.4%, max 24.1%, identical.
  The merged-key figure (243 of 253 = 96.0%) could not be re-run: the frozen merged key is not in the folder. The
  union of the two key files that are in the folder gives 232 of 253 = 91.7% (50 shuffles, max 20.2%). That the plan
  and keys were frozen before the held-out pages were transcribed is by the contributor's record.
- Strict word count, coded text only (the clear opening and closing lines and the editorial identifications left out;
  a bracketed word, a word with a restored part, and a word silently restored over an encoding slip listed in
  `readings/DOUBTS.md` are holes): no. 206 278 of 295 words (94.2%), no. 207 100 of 103 (97.1%), no. 215 179 of 187
  (95.7%). The contributor's count, with the clear lines included and the silent restorations counted as read, is
  370 of 388, 129 of 133 and 218 of 223. The profile now carries the strict figures.
- Images not sampled: the ANOM viewer answered with a bot check ("Making sure you're not a bot") and this session had
  no browser route. The transcription rests on the contributor's two passes and their second agent's 42 groups.
- Outcome method stays "read with known key": the key is Pusch's printed code book for this correspondence, with 164
  of its codes tied here to the clerks' pairs. Pusch decoded the three despatches and summarised two of them; no
  French text of them is in print, so this is not a reading from an existing decipherment.
- One key, one entry: the Kerlérec code book is not one of the Canada codes (`targets/montcalm1757w`,
  `targets/montcalm1758i`, `targets/vaudreuil1760`); no target in the repository uses it. Catalogue entries 829 and 830
  (Kerlérec despatches of 1756-57 in the Loudoun papers, not seen) should be in the same code book by Pusch's account
  of its use from 1755 to 1762. Update, 24 Nov 2026 (issue #894, Andrew Beling with AI agents): by writer and date
  829 is probably despatch no. 135 of 28 Jan 1757 (ANOM COL C13A 40 ff. 27r-28r, transcribed here) and 830 no. 127 of
  12 Dec 1756 (C13A 39 ff. 190r-191). No. 127's first line shares 105 299 = "toutes" with no. 135: same code. The
  Huntington sheets themselves are still not seen and their numbers are not compared, so both entries stay open,
  narrowed.
- Why the folder stays `Status: in progress`: two things can still be worked. Pusch counts 30
  glossed despatches; only nos. 194 and 228 are transcribed here, so the 124 codes taken from his table alone, and
  perhaps the three open codes, could be tied to clerks' pairs from the others. And lead 1207 is being vetted in
  pull request #580; the lead is closed or narrowed there, not here.

## Follow-up (14 Nov 2026): clerks' pairs from ten more glossed despatches

Done because about a fifth of the decode rested on Pusch's values alone, and the first round's "clerks' key" had been
cut into pieces with his table. Andrew Beling, with AI agents.

**Despatches added.** Pusch's Table 1 (p. 476) lists the despatches he worked from; ten with the clerk's decipherment
written above the code lines were transcribed from the ANOM images (IIIF server, one request every six seconds; the
images are kept locally, not committed), group by group with folio and line, without any key in view:

| no. | date | ANOM COL C13A, folios | code groups | file |
|---|---|---|---|---|
| 72 | 24 June 1755 | 39, ff. 104r-105r (ff. 105v-106v not done) | 384 | `transcriptions/glossed_more/glossed_no072_1755-06-24.txt` |
| 86 | 9 Oct 1755 | 39, ff. 60r-62r | 525 | `glossed_no086_1755-10-09.txt` |
| 87 | 10 Oct 1755 | 39, ff. 63r-64r | 243 | `glossed_no087_1755-10-10.txt` |
| 91 | 18 Oct 1755 | 39, ff. 69r-70v | 487 | `glossed_no091_1755-10-18.txt` |
| 103 | 1 Apr 1756 | 39, ff. 146r-148r | 472 | `glossed_no103_1756-04-01.txt` |
| 135 | 28 Jan 1757 | 40, ff. 27r-28r | 365 | `glossed_no135_1757-01-28.txt` |
| 145 | 28 Aug 1757 | 40, ff. 34r-35v | 586 | `glossed_no145_1757-08-28.txt` |
| 226 | 8 Dec 1759 | 41, ff. 147r-149v | 778 | `glossed_no226_1759-12-08.txt` |
| 236 | 30 Mar 1760 | 42, ff. 10r-11v | 414 | `glossed_no236_1760-03-30.txt` |
| 245 | 21 Dec 1760 | 42, ff. 83r-85v | 747 | `glossed_no245_1760-12-21.txt` |

5,001 code groups in all. Each page had one full reading and a second zoomed check of every group containing a 3, 5
or 7 (the hands' 3 and 5 are the main risk); doubtful digits are marked `?` and commented in the files. Not yet
transcribed from Pusch's list: nos. 117, 127, 138, 141, 143, 144, 146, 150, the despatch of 12 and 23 August 1758
(C13A 39-41).

Four glossed despatches of 1761 (C13A 42) were transcribed by Brice Dudout (`bdudout`) with Claude agents, with no key
in view (PR #2562, 16-17 Dec 2026): `transcriptions/glossed_more/glossed_no247_1761-03-01.txt` (37 cipher lines, 359
groups), `glossed_no256_1761-06-08.txt` (103 lines, 1,141 groups), `glossed_no263_1761-07-12.txt` (31 lines, 344
groups) and `glossed_no277_1761-09-15.txt` (79 lines, 794 groups); group counts leave out the `#clear` words written
inside cipher lines. They are AI readings, not checked by a person: the second check of 247 and 256 was done in strips,
not group by group, and that of 263 and 277 was not independent. A maintainer's spot check on the ANOM images (view 0407,
no. 247, all 14 lines; view 0436, no. 256, lines L1-L10) agreed with the files. They are not yet searched for codes 107,
209 or the Pusch-only groups.

Four more of 1762 (C13A 43) followed in PR #2586 (17 Dec 2026), by the same hands and with no key in view:
`glossed_no279_1762-02-10.txt` (22 cipher lines, 213 groups), `glossed_no284_1762-04-28.txt` (50 lines, 514 groups),
`glossed_no308_1762-06-24.txt` (133 lines, 1,112 groups) and `glossed_no332_1762-07-26.txt` (42 lines, 347 groups),
2,186 groups in all (`#clear` words left out). A second AI agent checked each reading after seeing the first (not
blind); no person checked them. A maintainer's spot check of view 0160 (no. 308, lines L1-L7) agreed with the file,
including the second reader's correction 168 -> 158 in L5. Not yet searched for codes 107, 209 or the Pusch-only groups.

No. 127 located, 24 Nov 2026 (issue #894): 12 Dec 1756, ANOM COL C13A 39 ff. 190-191, images 0378-0380, headed
"N.o 127. / Troisième", addressed "Monseigneur". Only its first line is read: `105 299 232 299 222 207 (49 above) 310
139 230 (180 above) 197 60 260`, under "Toutes mes lettres sont remplies de"; the rest is not transcribed. That line
was read twice by the contributor's AI agents and once at integration by an AI agent; no person has checked it. Image
route (plain curl works, no bot check):
`https://recherche-anom.culture.gouv.fr/iiif/pool2/anom-rediffusion/MINISTERES/SEM/C13/C13A_39/FRANOM50_C13A_39_0378/FOND.TIF/full/max/0/default.jpg`
(no. 135, f. 27r: `.../C13A_40/FRANOM50_C13A_40_0054/FOND.TIF/full/max/0/default.jpg`).

**Segmenting without Pusch's table** (`scripts/clerks_segment.py`). The clerk's running plaintext is aligned with the
code stream using only values already established from clerks' glosses (to start, the 164 codes of
`key/key_manuscript.tsv`). A code not yet known is assigned when it stands between two groups that matched known values
and the clerk's text between them is exactly the piece left over: the pieces must tile the clerk's word. The values so
forced are added and the alignment repeated until nothing changes; a consistency pass then withdrew 10 forced values
that the clerk's text at the code's other occurrences contradicts as often as it supports (233, 620, 128, 227, 532,
103, 192, 293, 155, 420). Codes still unknown were aligned with Pusch's table as dictionary. Every pair carries its
basis in `key/pairs_more.tsv` (one row per group) and `key/clerks_values.tsv` (one row per code):

- (a) from clerks' evidence alone: 257 new codes, 1,011 group pairs;
- (b) cut with Pusch's table as dictionary (the plaintext is still the clerk's): 44 codes, 61 pairs;
- seed codes confirmed again: 3,994 group pairs agree with the 164 values of nos. 194 and 228.

Pusch's table (Louisiana History 49:4, 2008, Table 2, pp. 477-480) was not used to derive (a), only to check it afterwards: 213 of the 257 (a) values equal his entry (248
have one; `scripts/compare_a_with_pusch.py --pusch <table>` with our local copy of his table, which is not in this
folder; against the 106 of his values that are here, `key/pusch_values_used.tsv`, 99 agree); most
of the rest differ by a plural s, a spelling (*tems*, *ainsy*, *incessament*) or the clerk's abbreviation (378 written
*M.* for *monsieur*); a few are alignment artefacts at a clerk's spelling (47 forced as *chat* from "Isle aux Chatts",
33 as *sguerrier*) or misread digits in the new transcriptions, which the consistency pass does not always catch. The
same method tests the first round's seed: removing each of the 164 seed codes in turn and realigning the new pages
re-derives 145 of them with the same value; most of the others differ by a plural or spelling, and 198 comes out as
*considérable* (two pairs) against the seed's one pair *pre*, which supports Pusch over that pair (the first round
already called it a probable slip for 190). So the seed key, cut with Pusch's help, is now confirmed by pieces cut
without it, with that one exception.

**Keys, frozen before scoring** (`test/TEST_PLAN_followup.md`, hashes in `test/TEST_PLAN_followup.sha256`):
`key/key_clerks_only_frozen.tsv` (seed + a, 421 codes, sha256 `ae4bea1a…2a80`) and `key/key_clerks_enlarged_frozen.tsv`
(+ b, 465 codes, `b4aac5da…521e`). The working copies `key_clerks_only.tsv` and `key_clerks_enlarged.tsv` are identical.

**Effect on nos. 206, 207 and 215** (`scripts/compare_decodes.py`). Of the 220 groups that rested on Pusch alone, 197
now have a clerk's value from evidence alone, 12 a clerk's piece cut with his table, and 11 still rest on him alone
(no. 206: 93 / 4 / 4; no. 207: 46 / 5 / 5; no. 215: 58 / 3 / 2). With the seed, 1,055 of the 1,068 groups decode with
values attested in the clerks' glosses (11 rest on Pusch's printed code book alone and 2, codes 107 and 209, have no value) (`key/key_used_1759_followup.tsv`; `readings/no*_side_by_side.txt` regenerated).
Headline words now on clerks' evidence alone: *frégate* (477, no. 226 f. 147r l. 3, "la fregate l'Opalle"), *troupes*
(138), *infâme cabale* (482 *fa*, 619 *ba*), *indépendance* (337 *dépen*), the *-ville* names (433), *che* of Rochemore
(95), *or* of d'Orville (582), *forte* (218 *for*), *évacuer* (479 *va*, 208 *cu*), *ordres* (247), *canon* (485), *tant
bons que mauvais* (90, 229, 635), *traiteurs* (294 *trai*), *hommes* (42), *poudre* (641, ten pairs), *guerre* (569),
*grand* (589), *manque* (558 *ma*), *quant aux* (675, 344). *Danger* (420) has one clerk's piece cut with Pusch's table
(no. 236 f. 10r l. 8) and one doubtful contrary pair (no. 245 f. 83v l. 11, the digit overwritten, perhaps 450).
*Aucune* (233) has four clerks' pieces *aucun* (basis b) against the one held-out pair *-tien* noted by the verifier.

**Readings changed** (every value change, group by group, is listed by `compare_decodes.py`): one word. Code 591, open
in the first round, is *autorité* in the clerk's gloss of no. 245 (f. 85r l. 7, "l'autorité du Roy sera bien vangée",
checked on the image): no. 206 now reads *renvoyer les rebelles à son autorité* ("send back those who rebel against
his authority"); one pair. The other eight value changes are spellings or alignment artefacts and change no word of the
readings: 577 *façon* (now three clerks' pairs; the oddity of *par façon* in no. 206 f. 81v l. 1 stays), 138
*troupes*, 593 *incessament*, 378 *M.*, 594 *tems*, 47 *chat* (artefact; *changement* in no. 207 needs *cha*), 293
*bâtiment*, 33 *sguerrier* (artefact).

**Open codes and the "300".** 107 and 209 occur in none of the ten despatches: still open. 591 settled (above). Code
300 is *France* in five clerks' pairs (nos. 87, 103, 145, 226); plain numerals also stand among the code groups (5, 15,
23, 40, 600, each followed by a clear word), so the group at no. 206 f. 81v l. 8, before a gutter loss and *troupes
suisses*, stays undecided between the number and *France*.

**Held-out test, same pages as before** (no. 228 ff. 48v-49r, 253 groups, 200 shuffled keys, `scripts/heldout_test.py`):

| key | held-out | shuffles mean / max |
|---|---|---|
| clerks' key of 13 Nov (164 codes, `key_manuscript_frozen.tsv`) | 198/253 = 78.3% | 16.4% / 24.1% |
| the two committed key files together (`key_manuscript.tsv` + `pusch_values_used.tsv`) | 232/253 = 91.7% | 14.5% / 23.3% |
| follow-up clerks-only key (no value from Pusch's table) | 237/253 = 93.7% | 12.7% / 18.6% |
| follow-up enlarged clerks' key (+ pieces cut with his table) | 238/253 = 94.1% | 12.2% / 18.2% |

The 96.0% of 13 Nov was scored with a merged key built from Pusch's full printed Table 2 (547 entries; Donald E. Pusch, "Kerlérec's Cipher: The Code Book of Louisiana's Last French Governor", *Louisiana History* 49:4 (Fall 2008), pp. 463-480, Table 2 on pp. 477-480 (JSTOR, https://www.jstor.org/stable/25478601)). That key is
held locally, not committed, because it reproduces his published table (sha256
`b54686fb9b253cd0f1d089539fe0e4ace3ea4f0f0f949e6550ecc2c4b85cba89`, as frozen in `test/TEST_PLAN.md`). Re-run on
15 Nov 2026 from the local file it gives 243 of 253 again. Anyone with Pusch's article can re-run it:
`scripts/rebuild_merged_key.py <table.tsv>` builds the key from `key/pairs_build.tsv` and a table of his entries the
user supplies (`scripts/build_key.py`, unchanged), checks the sha256 and scores the held-out pages; with our local
extraction it gives the frozen hash and 243/253 = 96.0% (shuffles max 17.8%). The figure for the committed keys
alone is 91.7%, as the maintainer found. Caveat as before: the held-out despatch no. 228 was among those Pusch used, so his
values are not independent of it; the clerks-only key does not use them.

**Reproducing the figures.** `python3 -I targets/kerlerec1759/scripts/reproduce_figures.py` re-runs from files in this
folder: the hash checks, the four held-out figures above and the coverage and change list for nos. 206, 207 and 215
(output kept in `test/reproduce_figures_output.txt`). `scripts/make_followup_keys.py` rebuilds the two keys from
`key/clerks_values.tsv`. `scripts/clerks_segment.py` rebuilds the pairs: basis (a) needs only the transcriptions and
`key/key_manuscript.tsv` (run without `--pusch`); basis (b) needs Pusch's Table 2 as a local file, which
is not here. `measure_reading.py` gives the word counts (no. 206 now 371 of 387).

### Using Pusch's table

The merged key of the first test (548 codes: 164 from the clerks' pairs, 384 from Pusch alone) is not in this folder
because it reproduces most of his published table: Donald E. Pusch, "Kerlérec's Cipher: The Code Book of Louisiana's Last French Governor", *Louisiana History* 49:4 (Fall 2008), pp. 463-480, Table 2 on pp. 477-480 (JSTOR, https://www.jstor.org/stable/25478601). Its sha256 is
`b54686fb9b253cd0f1d089539fe0e4ace3ea4f0f0f949e6550ecc2c4b85cba89`; on our local copy it scores 243 of 253 on the
held-out pages (96.0%; 200 shuffled keys, at most 17.8%). To rebuild and re-run it:

1. Transcribe his Table 2 (pp. 477-480) into a plain tab-separated file, one row per code: the code number, a tab, his
   value as printed (several values on one row separated by commas). No header, no comment lines, no blank lines
   (`scripts/build_key.py` reads every line as a row). Keep it outside the repository.
2. Run `python3 -I targets/kerlerec1759/scripts/rebuild_merged_key.py <your_table.tsv>`. It builds the key with
   `scripts/build_key.py` from `key/pairs_build.tsv` and your table (clerk's value where a clerk's pair exists, Pusch's
   value elsewhere), prints its sha256 against the frozen value, and runs the held-out test of `test/TEST_PLAN.md`.
3. Compare the hash. Our table was an OCR extraction in which accented letters print as `?` and code 208 reads *eu* (his
   prose, p. 469, gives *cu*; we corrected it only after the test). A table typed afresh, with *cu* for 208 or other
   spelling differences, gives a different hash and may move the score by a group or two; the hash matches only for
   the same values.
4. Cite Pusch for every value marked `P` (Pusch only) or `M+P` in the key, and say the key was rebuilt from his table.

`scripts/compare_a_with_pusch.py --pusch <your_table.tsv>` gives the check of the clerks' basis (a) values against his
table (213 of 257 equal with our copy). Do not commit the table, the merged key or any extracted text of the article.

## Preliminary count, superseded (18 Dec 2026)

AI agent (the working agent) with one helper agent (AI agent) for a blind second transcription; for Andrew
Beling. Images: ANOM IIIF, full size, fetched one at a time at 7 s intervals (27 images; `sources/raw/kerlerec1759_finish_2026-12-18/`,
kept locally). The key was frozen before the search (sha256 of every file in `key/`; `key_used_1759_followup.tsv` =
`93883f9f…ecac`).

- **The rest of no. 228 found and transcribed.** Pusch's Table 1 gives no. 228 as C13A 42 ff. 48-53; only ff. 48r-49r had been
  transcribed. Views 0100-0107 (ff. 49v-53r) carry eight more pages of code with the clerk's gloss to the signature.
  Transcribed twice, blind to each other and to any key: 891 positions including incomplete groups of ff. 49v-52v compared, 863 identical, the rest doubt
  marks or partial groups at the gutter, two settled on the image (f. 51v l. 4 547; f. 52r l. 1 559 59). f. 53r (29 groups)
  had one pass then. `transcriptions/glossed_more/glossed_no228_1760-06-12_ff49v-53r.txt`.
- **No. 72 finished.** ff. 105v-106v (views 0211-0213, 413 groups) transcribed twice the same way: 407 identical, the rest
  doubt marks, one difference settled on the image (f. 105v l. 16 g. 1 509). Appended to
  `transcriptions/glossed_more/glossed_no072_1755-06-24.txt`. The first half (ff. 104r-105r) keeps its single pass with digit check.
- **Codes 107 and 209** occur in none of the 30 glossed despatches (about 18,000 code groups, `transcriptions/`) nor in Pusch's
  Table 2. No further glossed despatch is known: blocker no-key-material.
- **The nine Pusch-only codes are all attested by the clerks** (`key/pairs_2026-12-18_pusch_only_codes.tsv`): 61 *frappe* (3 pairs),
  225 *libre* (2), 253 *difficulté* (2), 368 *lors* (1, and one contrary occurrence that is a writer's slip for 568), 486 *vie* (1),
  513 *ferme* (2), 540 *ab* (6), 580 *heure* (1), 666 *doute* (2). Seven of the nine have a pair in our two-pass pages or
  a pair checked on the image here; 486, 580 and 368 rest on one pair each, each looked at on the image. The clerks-only
  segmentation (`scripts/clerks_segment.py`, no Pusch table), rerun over all 30 despatches, forces 225, 253, 486, 513, 540 and
  580 by itself; it withdraws 61 and 666 only for the clerks' spellings (*frapé*, *doutte*), and withdraws 368, which it
  forces to *lors* once and to *parti* once (the writer's slip for 568): 368 is the weakest of the nine. 107 and 209 never occur. New key version
  `key/key_used_1759_v2026-12-18.tsv` (sha256 `a835919d…30ff`): values unchanged, source P -> M for the nine; no decoded
  word changes. Pusch's printed table is no longer needed for any group of the three despatches.
- **"300" settled as the numeral** (no. 206 f. 81v l. 8), from how the clerks read numbers written among code groups in the
  glossed despatches, and from the nine glossed uses of code 300 (*France*, never after *et* or before a noun):
  `readings/DOUBTS.md`. Counted read.
- **"libre" counted read** (no. 206 f. 82r l. 7): it was bracketed because the value was Pusch's alone and the sense is
  odd. The clerks now write 225 as *libre* twice; the word is read, its sense (*aucune marchandise sauvage et libre*, perhaps
  "and none free") is noted under Transcription doubts. A maintainer may prefer to keep it as a hole (then 271 of 295).
- **Gutter list for a reading-room visit.** The full-size images show the first digit or two of the hidden group at 14 of the
  18 cut lines of f. 81v, and each fits the group the restoration needs (f. 81v l. 10 "22" for 224 *be*, l. 11 "25" for
  258 *u*, l. 13 "20" for 20 *pas*, l. 16 "3" for 370 *ne*, l. 18-19 "4" for 411 *te*, and so on). Partial groups are not
  readings, so the ten restorations stay bracketed and counted as holes. The line-by-line list (folio, line, last whole
  group, what is visible, what is needed) is in the finishing folder's `GUTTER_LIST_reading_room.md` and summarised under
  Remaining gaps.

Recount: no. 206 270 -> 272 of 295 (0.922), total 548 -> 550 of 585 (0.940); `measure_reading.py` (clear lines included)
no. 206 362 of 385 (the two "[?]" marks removed), nos. 207 and 215 unchanged. No. 206 needs 281 for the bar; the 23 holes
left are all blocked from outside.

## Gutter restorations counted as holes (Andrew Beling, 15 Nov 2026, PR #655 thread; applied 1 Dec 2026)

[Contributor's report; the figures are not re-measured here.] After PR #655 was merged, Andrew Beling (with AI agents)
wrote on the thread (https://github.com/dbourdeau/cyphersolver/pull/655, comment of 15 Nov 2026) that nine words of
the readings are restorations: each joins letters decoded on two lines across groups lost in the gutter (no. 206
f. 81v; *moment*, no. 215 f. 111v), the missing piece supplied by sense: sévè[re]s, long[u]es, [pas]ser, mili[t]aire,
éparg[ne]r, [m]oi, pruden[te], cet[te], [mo]ment. For *longues* and *passer* the digits visible at the line end (25...,
20) fit the supplied groups (258 u, 20 pas), but neither group is whole. A tenth, chif[f]re (no. 206 l. 4-5), is joined
the same way. Bracketed and counted as holes on the integration base, he gives: no. 206 271 of 295 (91.9 %; 270 with
*chiffre*), no. 207 100 of 103 (unchanged), no. 215 178 of 187 (95.2 %). The reading files were not changed by him.

Checked here (1 Dec 2026), files only: `reading_fr_206.txt` prints *longues*, *passer*, *épargner*, *moi*, *cette* and
*chiffre* without brackets, so these restorations are counted as read in the strict count of record (no. 206 279 of
295 after 591, no. 215 179 of 187). Not changed here: `reading_fr_*.txt`, `readings/*.md`, `reading_measurements.json`
and the profile shares stay as they are; bracketing the ten restorations and re-measuring is left to the maintainer and
the contributor (proposed share change: 206 279 -> 271 or 270, 215 179 -> 178; total 558 -> 549 or 548 of 585).

**Applied, 1 Dec 2026 (decision by Daniel Bourdeau, 1 Dec 2026).** The ten restorations are now bracketed as supplied
text in `reading_fr_206.txt`, `reading_fr_215.txt`, `readings/no206_1759-07-03.md` and `readings/no215_1759-09-17.md`
(section 2): chif[f]re, sévè[re]s, long[u]es, [pas]ser (the second *passer*, f. 81v l. 13-14), mili[t]aire,
éparg[ne]r, [m]oi (*comme moi*), pruden[te], cet[te] in no. 206, and [mo]ment in no. 215. The decoded files and the
English translations are unchanged (the decodes already show the losses as [??]). The reading files are authoritative
for these words. Recount:

| count | no. 206 | no. 207 | no. 215 | total |
|---|---|---|---|---|
| strict count of record, before | 279/295 | 100/103 | 179/187 | 558/585 (0.954) |
| strict count of record, after | 270/295 (0.915) | 100/103 | 178/187 (0.952) | 548/585 (0.937) |
| `measure_reading.py`, before | 371/387 | 129/133 | 218/223 | 718/743 |
| `measure_reading.py`, after | 362/387 | 129/133 | 217/223 | 708/743 |

The strict count is the integration count of 14 Nov (its parser is not in the folder); the after figure is that count
less the ten words, each of which was unbracketed and counted read, and none of which was among the slip restorations
already counted as holes (`readings/DOUBTS.md`). `measure_reading.py` (clear lines included) was re-run and
`reading_measurements.json` regenerated; it moves by nine in no. 206 and one in no. 215, as expected. The decision expected 549/585 (0.938): that is the contributor's nine-word figure, with *chiffre* left
unbracketed; with chif[f]re, the tenth restoration the decision names, the count is 548/585 (0.937). Class unchanged:
read in part (it was already under the read bar). Credit: Andrew Beling, with AI agents.

## Transcription doubts

For the current count, consult [the word ledger](readings/word_spans.tsv). The earlier decisions
below describe what the readers saw. Even where the proposed sense fits, 325 and the lost end
after 411 remain holes. The checked French and English files retain the doubts. See also the
20 December checks of nos. 72, 194, 226 and 228 above.

From `readings/RECONCILE.md` and `readings/DOUBTS.md`: two passes by the contributor's AI agents (forward, and from the last line upward with other crops), every disagreement looked at again on the image; a second agent, not shown the readings, confirmed 42 of 42 sampled groups. The earlier review had no access to the ANOM images. The later personal spot check is identified below.

- 647 / 642 (215 f. 111r l. 12 g. 12, lower number) - read: 647; checked: image, decode, transcription (pass 2); the one disagreement of 1,068 groups, pass 1 misread.
- **325?** (no. 206, f. 82r line 2, group 11, between 214 and 345) - read: 325?; checked: image, decode, transcription; left as a hole. Both transcriptions
  and Andrew Beling's inspection of the sample favor 325. The 3 is clear, the 2 heavier.
  Compare the rising diagonal and the projection to the left of the bowl on the four clearer
  325s at f. 81r lines 7, 9 and 12 and f. 81v line 6. Compare also 445 and 345 on the same
  line. The apparent loop under the dark stroke could also belong to a 6, as in 266 two
  groups earlier. The adjacent 4 in 345 is heavily inked too. The old transcription comment
  proposing a bold 25 over earlier writing is a hypothesis. Neither the underlying figure,
  the order of the strokes nor the reason for the extra ink can be established from this image.
  The key gives *si* for 325. It remains a hole. A different exposure or a second copy is needed.
- 289 (215 f. 111r l. 17 g. 1, under a blot) - read: 289; checked: image, decode, transcription (both passes).
- 268 or 258 (215 f. 111r l. 11 g. 3, pen stroke across the first digit) - read: 258 (*u*, *traiteurs*); checked: image, decode, transcription; the writing is unclear. Two blind readers (26 Dec 2026) wrote 258 first, both with doubt; one also allowed 6 for the second figure and 3 for the first. Of 258 *u*, 268 *enfin*, 358 *general* and 368 *lors* only 258 gives a word. Counted as read (177 of 186); from the image alone it is a hole (176).
- 666 and 636 (207 f. 97r l. 4 g. 2 and l. 12 g. 2, retouched digits) - read: as written; checked: image, decode, transcription; both need 636 (voi), restored in the reading and counted as holes.
- 229, 408, 344 (207 f. 97r l. 12 g. 8 and g. 10, l. 13 g. 6, digits gone over in darker ink) - read: as written; checked: image, decode, transcription; the readings fit the sense.
- "3oo" (206 f. 81v l. 8, line end, cramped) - read: 300, the numeral (settled 18 Dec 2026 from the clerks' practice with numerals; readings/DOUBTS.md); checked: image (full size, view 0163), decode, transcription; counted read.
- *libre* (206 f. 82r l. 7 g. 1, code 225) - read: libre; value now attested by the clerks twice (*librement*); the sense of *aucune marchandise sauvage et libre* is unclear; checked: image of the clerks' pairs (no. 72 f. 105v l. 3), decode; counted read since 18 Dec 2026.
- f. 105v l. 16 g. 1 of no. 72 (key-building page) - read: 509 (pass B 309?); checked: image, decode, transcription (both passes); settled on the image (flat-topped 5); *me*.
- no. 228 f. 51v l. 4 g. 4 and f. 52r l. 1 g. 1-2 (key-building pages) - read: 547 (last digit blotted) and 559 59 (crossed by the gloss); checked: image, decode, transcription (both passes); settled on the image.
- no. 150 f. 277r l. 20 g. 6 (key-building page) - read: 368; checked: image, decode, transcription; 368 is written where the clerk's gloss needs *parti* (568): a writer's slip, checked on the image; not counted against 368 *lors*.
- partial digits at the gutter (206 f. 81v l. 1 264, l. 11 "25", l. 13 "20", l. 15 "326"; 207 f. 97v l. 1 "54...") - read: only 264 (whole) used; the others not used, their words restored by sense and bracketed as holes; checked: image, decode, transcription.
- clerk's encoding slips (308 for *ha*, 178 over 647, 180 over 130, 185 185, 334, 505, 57; `readings/DOUBTS.md`) - read: kept as written in the transcriptions, restored in the readings and counted as holes; checked: image, decode, transcription (both passes agree on what is written).

## 26 Dec 2026: a doubtful sign settled by context

Andrew Beling's counting rule of 26 Dec 2026: a doubtful sign counts as read when the image limits it to a few shapes,
written down before decoding by a reader who had not seen the decode, the key is independent of the passage, and only one
of those shapes makes sense. No. 215, f. 111r l. 11 g. 3 (the pen stroke across the group): two fresh blind readers, given
enlarged tiles mixed with controls and no key, decode or wanted word, read 258 (one with no alternative, its tile marked doubtful for the blotted bowl; the other with 6
and, for the first figure, 3 as alternatives); their answers were hashed before scoring, and both read the five controls
with 5s and 6s right. The key here comes from the clerks' glosses on other despatches and from Pusch 2008, not from no. 215.
Of the shapes they allowed, 258 gives *u* (*trai-te-u-r-s*, *traiteurs*), 268 *enfin*, 358 *general*, 368 *lors*: only 258
makes a word. The word now counts: **no. 215, 177 of 186 (95.2%); image alone, 176 of 186.** The three despatches: 538 of
578 (0.931). Files: `transcriptions/no215_reconciled.txt` (268/258), `no215_groups.txt`, `readings/word_spans.tsv`,
`readings/key_output_215.txt` (remade by `scripts/verify_spans.py --write`; the group is written 258 in the reconciled transcription, with the doubt in the line above it), the reading. Work by AI agents for Andrew Beling.

**What the count rests on.** The writing is unclear at this place. The rule written and hashed before the readers started asked
for 258 from both with no doubt, and both marked the tile doubtful, so under that rule nothing would change. The three conditions above were adopted later
the same day, when the answers were known. From the image alone no. 215 is 176 of 186 and the three despatches 537 of 578; with this sign, 177 and 538.
In the review of
#4149 the maintainers, with both counts known, counted the sign as read under the README rule of 20 Nov 2026 (a doubtful sign may be
settled on the image together with the decoded text); they did not compare the signs with the images. The readers' brief, tile list and complete answers are in
`verification/blind_look_2026-12-26/`.

## Remaining gaps

- The fold interrupts 26 word positions - blocker: needs-physical-access; the ledger lists every @ with its folio,
  line and group. Check a flatter exposure of C13A 41 ff. 81v, 97v and 111v. Pusch’s reel 48 reference must be
  matched to its own film edition before ordering.
- 107 and 209 occur in no. 206 - blocker: no-key-material; neither occurs securely in the thirty glossed dispatches
  searched or in Pusch’s table. Another glossed use or duplicate could settle them.
- Twelve review flags (thirteen before the stroke through 268 was settled by context, 26 Dec 2026) - blocker: needs-physical-access;
  a better image could settle the blotted 325. To resolve the other slips or omissions we need a second witness. No. 206 has estrenan, conposec,
  aidemajoseul, double et, facon, ut, si under the blot and recefns. No. 207 has diredtement and adoutet. No. 215 has
  om and tosoulement. These are literal forms. Plausible normalizations remain outside the count.

## Escalation

- [x] clear-pages: the clerks' interlinear decipherments of nos. 194 and 228 transcribed and used as the key source.
- [x] siblings: C13A 41 and 42 paged in full for other copies and coded passages; none of these three found.
- [x] known-keys: Pusch 2008 Table 2 compared code by code with the clerks' pairs and used for the remaining codes.
- [x] print: Pusch 2008, Villiers 1904 and the MPA vol. 5 calendar checked; Gourmelon 2003/2004 is search-only on HathiTrust and not readable from here.
- [x] key-rebuild: 492 code groups in `key/pairs_build.tsv` (473 with the clerk's plain text: 443 aligned as matches, 19 free, 11 in conflict; 19 empty), 164 codes, from the clerks' glosses; held-out test passed.
- [x] key-rebuild, follow-up: ten more glossed despatches (5,001 groups), pieces cut from clerks' evidence alone; 1,055 of 1,068 groups now on clerks' values (11 on Pusch alone, 2 without value); held-out 93.7% with no value from Pusch's table.
- [x] key-rebuild, finishing pass (18 Dec 2026): the rest of no. 72 and ff. 49v-53r of no. 228 transcribed twice; the nine Pusch-only codes attested by the clerks; 107 and 209 absent from all 30 glossed despatches; "300" settled as a numeral.
- [x] retry: independent 20 December reading and complete span check. See the ledger above.
