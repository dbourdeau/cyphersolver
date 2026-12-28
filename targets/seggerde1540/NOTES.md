# seggerde1540 - cipher passages of two letters of May and July 1540 (HStAM 3 Nr. 774), deciphered with the archival key on f. 4: read in part, 58 of 70 cipher words

Status: read in part, open avenues (28 Dec 2026, after a four-way collation with a fourth independent blind copy of
images 35, 46 and 47: 58 of 70 cipher words (0.829) by the strict count, at least two copies agreeing undoubted and no
other reading as many, the July letter 50 of 60 (0.833) and Schmidt's May letter 8 of 10 (0.800); after the third copy
52 of 70, after the second copy of 25 Dec 2026 48 of 70, before it 61 of 70. The write-up withdrawn on 25 Dec 2026 is
restored in this tier; the target stays open: the flat Z sign (p) and six July words are workable gaps, listed under
"Open avenues" on the page.)

**Document.** Joachim von Seggerde (court marshal) and Balthasar von Stechau (Großvogt of Wolfenbüttel) to Duke Heinrich the Younger of Brunswick-Wolfenbüttel, dated at the end "Montag nach Margarethe" (read "Donnerstag nach Margarethe" in the addendum of 26 Dec 2026, below; pencil date on f. 22: 15 July 1540). Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv Landgraf Philipps), Nr. 774, ff. 22-27, Arcinsys images 41-50 (https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v3200165). The file is part of the papers of Duke Heinrich captured by Hesse in 1542/1545 ("Aktenbeute"). Images are not copied into this repository; links only.

**Lead.** Catalogue 11646, Germany lane of the hunt of 21 Dec 2026 (Daniel Bourdeau's catalogue), which pointed to the key on f. 4 and the reading on f. 3.

## Key and sister letter (existing work, not ours)

- **f. 4 (image 11), "Schlüssel"**: a later archival key sheet (19th-century hand, the same hand as f. 3 and as the user sheet of 1877/1902 on image 3 suggests archive use) giving a simple substitution: a 4, b ɔ-sign, c 7, d π, e ♀-like loop with cross, f σ, g z-with-tail, h θ, i 8-loop, k looped sign with tail, l β, m φ, n reversed E, o loop+cross ("αx"), r 2, s 5, t 9, u 3, v Δ, w ξ, z script H; **p and q blank**.
- **f. 3 (images 9-10)**: the same hand's reading of 24 numbered cipher passages of Stephan Schmidt's letter of 4 April 1540 (f. 2). The finding aid (Küch's inventory text in Arcinsys) says that letter is in transcription in Samtarchiv III 114, 62.
- **Marginal glosses on f. 25r**: "Gebhart Schenck" and "von Mönnichhausen / Amelunxen" stand in the margin beside the two cipher passages R17-R18, in a later hand. So at least these names of the July letter were already deciphered by an earlier reader. Our contribution is the full decoding and reading of all 19 cipher passages of the July letter, with the key applied as found.
- Prior-art checks (22 Dec 2026): catalogue.json, research/leads.json, targets/*/NOTES.md, open and closed PRs and issues of dbourdeau/cyphersolver searched for Seggerde, Stechau, "3, 774", v3200165 and 11646: no hit apart from the catalogue entry. No printed edition of the July letter was found. Küch, Politisches Archiv I (1904), pp. 485-486, no. 774, summarises the July 1540 papers in a few lines (Bremen arming against Balthasar von Esens, Brunswick hostile, reports and news); it prints no text and mentions no decipherment of the July letter. The text of Lenz, Briefwechsel I-III, was searched for both writers: nothing on this letter.

## What was done (22 Dec 2026)

1. PREREG written in French and hashed before any July cipher group was transcribed (`frozen/PREREG.md`, SHA-256 ec7848ee...); RFC 3161 time stamp from freetsa.org, 04:48:48 GMT (`frozen/PREREG.tsr`, query `frozen/PREREG.tsq`).
2. Key frozen (`frozen/key.tsv`, 04:48:59 GMT), then the 19 cipher passages of the July letter transcribed from crops of the Arcinsys images and frozen (`frozen/transcription-juillet.tsv`, 04:56:59 GMT); then passages 1-8 of the April letter (f. 2) and the f. 3 reading of the same passages (`frozen/transcription-avril-P.tsv`, `frozen/lecture-f3-P.txt`, 04:58:21 GMT). Hashes in `frozen/SHA256SUMS`.
3. One run of `measure.py` (output `measure_output.txt`):
   - **Test 1, key against the independent f. 3 reading (April, passages 1-8)**: letter agreement 0.966 against 200 shuffled keys (best 0.322, mean 0.136); pass mark 0.85 and best + 0.30: **passed**. Word agreement 27/33 (reported, not decisive). The differences are real or transcription ones: P1 cipher "nit" where f. 3 has "mit"; P5 "ain" for f. 3 "aen", one unread sign in "bei[ß]"; P7 cipher "kranckhait" for f. 3 "kranckait"; P8 two signs read wrongly by us ("mnit anderdst").
   - **Test 2, July letter (short text, so the light rule)**: mean letter-bigram log-likelihood under a model trained on the f. 3 reading (independent German text): frozen key -2.438, 2,000 shuffled keys max -2.957, mean -3.322 (z = 9.7): **passed**.
4. A blind second reader (an AI agent that saw only the decoded letters with the spaces removed) cut them into words; it agreed on every word division except "aingegen garde" (which it then took as ain / gegengarde) and was stricter on sense: 62 words, 45 sure, 14 probable, 3 unresolved (?lato, burrer, bost).

## Departures from the protocol

- The freeze did not leave the machine before the measure (no push allowed in this session); an RFC 3161 time stamp of the PREREG was taken instead. The key, transcription and reference files were hashed locally only.
- The key is a simple substitution and the July passages are mostly names and short phrases: while matching the letter signs to the key signs (needed to transcribe at all) the decoder could read words in his head before the transcription was frozen. The transcription was nevertheless frozen before any machine decoding, and the frozen file was not changed afterwards (the misreading "2 2" for "bürger" stays in it).
- The p sign: the key leaves p blank. A flat Z-shaped sign (noted Zp) occurs in "Rauens-p-urg" (three times) and "Plato"; the value p is inferred from these names (probable). It may be only a variant of r (2); the distinction is weak on the images.
- Short text: no portion held out from the July letter itself; Test 1 on the sister letter plays that part.
- Copies (25 and 28 Dec 2026): R11-R19 and the May passage have four copies, the first key-aware and three blind ones,
  all by AI agents; no person has compared them with the images. R01-R10 have the key-aware copy only (see "Blind
  second copy and collation", item 6).

## Word ledger (cipher words of the July letter)

**After the four-way collation of 28 Dec 2026: 60 cipher words, 50 read, 10 holes (0.833)** (gar, furstentumb,
betretten, stetten and Iost sure; section "Fourth copy and four-way collation" below).

After the three-way collation of 28 Dec 2026: 60 cipher words, 45 read, 15 holes (0.750) (knecht, kuntschafft and
Schencken sure again; section "Third copy and three-way collation" below).

After the collation of 25 Dec 2026: 60 cipher words, 42 read, 18 holes (0.700); the 12 words that became holes are
marked `[?word]` in `reading.txt` (section "Blind second copy and collation" below). The ledger of 24 Dec follows.

**Strict recount, 24 Dec 2026** (README word rule of 19 Nov 2026: a word is read when the key gives every letter for the
signs as transcribed, nothing supplied; `reading.txt`, clear words in angle brackets, not counted): **60 cipher words,
54 read, 6 holes (0.900)**.

- Holes (6): Rauens[p?]urg x3 and [P?]lato (the p is a value from context for the flat Z sign, which is not on the key
  sheet; section "Escalation pass" below); bur[g]er R11 (r r in the frozen transcription, the sense needs g); [J]ost R19
  (transcribed b-o-s-t).
- Read as written (5 tokens, marked probable on 22 Dec for identification only, no letter supplied): Bulaw (Bülow),
  Heluerssen (Helversen), Amelongsen (the margin gloss reads Amelunxen), gegengarde and gegengard (Garde, a band of
  masterless soldiers; "a counter-band", from context). Who Dietrich von Bulaw, Plato von Helversen and Georg von
  Rauenspurg were is not checked in a source; that does not change what the key gives.
- `research/reading_audit/v10_relabel.py` measures the file at 0.939 (6 holes of 93 "words"): it counts the line labels
  (R01, f., 22r) as words. The figure that counts is 54 of 60.
- Before (22 Dec 2026): 49 sure, 10 probable, 1 unresolved of 60 (0.817). The blind reader's stricter count (45 sure /
  14 probable / 3 unresolved of 62) also marked dan, holen, vberfeld, abgreiffung and schencken on sense; the letters of
  these words are not in doubt, and they read in the clear context.

## Work of 24 Dec 2026 (an escalation pass by this project)

An escalation pass by this project, from the files in this folder; no image was opened (credits above unchanged).

1. **Access.** `arcinsys.hessen.de` (the images of HStAM 3 Nr. 774) is refused by this session's network allowlist, so
   neither the sibling cipher in the file nor the doubtful signs could be looked at. `www.deutsche-biographie.de` (NDB)
   and `www.deutschestextarchiv.de` (the corpus of the `lang/` model `de-1500s`, not cached here) were refused too.
2. **Recount** by the current word rule (ledger above): 0.817 -> 0.900. No new value was assumed; five tokens the key
   spells in full lost a mark that had been put for identification.
3. **Why p is blank on the key sheet (key-structure check).** The f. 3 reading of the whole April letter (24 passages,
   `frozen/lecture-f3-complete.txt`) uses exactly the 21 letters the key gives (a-i, k-o, r-w, z); j, p, q, x and y never
   occur in it. The key sheet was therefore most likely compiled from the April letter by the archivist, and the blank
   p means "not seen there", not "no sign". The flat Z sign of July is the only sign outside the key. Of the letters the
   key does not give (j, p, q, x, y) only p makes words in both places it stands (Rauens_urg, _lato); the writer uses
   the key's b sign for -burg in Oldenburg (R03, R06) and the flat Z in Rauens-_-urg, as in the common Upper German
   spelling -purg. So Zp = p by elimination. The value is taken from the very words it reads and after the held-out test
   of 22 Dec, so it is **not covered by that test**: the four words stay holes until a fresh text with p in this key
   (the May letter, if it has one) is read with p frozen beforehand.
4. **R19 bost.** "Die drei gebrüder von Mönnichhausen ... Ir keiner aber, als bost, allain ist zu hause gewesen": the
   word is a first name. A web search returned the NDB entry on Hilmar von Münchhausen (b. 1512), whose summary says his
   elder brothers Jobst and Johann brought him up, served Heinrich the Younger and fell at Sievershausen (9 July 1553);
   the entry itself could not be opened here (seen in a search summary only, not checked). With three brothers and one
   at home, "bost" is most likely **Jost** (Jobst). The key has no j (none in April either); the writer would be
   expected to use the i sign (looped l), and the transcription has the b sign (reversed c with hook): a writer's slip or
   a misreading here, which only the image can tell. Read [J]ost, a hole.
5. **Language-model scoring** of the candidates for the flat Z sign and for R19 was planned with `de-1500s` and not
   run (corpus host refused, no cache). The f. 3 bigram model of `measure.py` has no p and cannot judge it.
6. **Reading review** (profile `reading_review`): the 19 passages read in their clear context as coherent sentences
   with scattered holes, grade A, by an AI agent of this pass (not the session that made the reading, not blind to it).

## Second escalation pass of 24 Dec 2026 (by this project)

An escalation pass by this project; credits above unchanged; no image was seen.

1. **Recount** by the current README word rule: unchanged, 60 cipher words, 54 read, 6 holes (0.900); `reading.txt`
   and the counts above agree.
2. **Arcinsys.** The record page (`arcinsys.hessen.de`, now reachable) loads and lists 62 images, but every image and
   thumbnail is served from `digitalisate-he.arcinsys.de` (`/hstam/3/774/hstam_3_nr_774_00NN.jpg`), which this session's
   network refused (proxy HTTP 403). So the May sibling (near images 35-38) could not be transcribed, and R11, R19 and
   the flat Z sign could not be reread. That host is what blocks all three gaps.
3. **New pointer from the record.** The content note (Küch's text) says the May 1540 papers are partly in
   **Samtarchiv III 116, 63** (and the transcription of the April letter is in Samtarchiv III 114, 62). The May cipher, or
   a contemporary decipherment of it, may therefore be there too. The Arcinsys search form needs a session token and
   could not be driven by script, so these two files were not located; to do with a browser or by signature.
4. **Language model.** `de-1500s` and `de-1640s` retried: corpus host `www.deutschestextarchiv.de` refused, no cache.
   `de-modern` (partial corpus) used only as a control: it prefers b in Rauens_urg (the key's b sign, which the writer
   uses for -burg in Oldenburg, so the flat Z is not b) and w or d in _lato; a modern model cannot judge -purg or the
   name Plato. Uninformative; no value changed.

## Third escalation pass, 25 Dec 2026 (by this project)

An escalation pass by this project; credits above unchanged. `digitalisate-he.arcinsys.de` and `www.deutschestextarchiv.de`
were allowed for this pass; all 62 images were fetched (git-ignored, `images/`).

1. **Survey of the file.** April letter ff. 2r-v (images 7-8), key f. 4 (image 11), Schmidt's May letter to Johann Stopler
   ff. 18-19 (images 35-37, address on f. 20v, image 38), July letter ff. 22-27 (images 41-50); the other leaves are
   clear letters, covers and archive sheets. The May letter has **one cipher passage, f. 18r ll. 13-14**. The bracketed
   groups on ff. 18v-19r (images 36-37, e.g. "(f. g.)") are clear abbreviations of titles, not cipher.
2. **Transcription first.** The May passage (59 signs, 6 blanks) was transcribed as key sign ids from 3x-5x crops,
   calibrated on Schmidt's April hand where the f. 3 reading fixes each value (g = a 2 with a loop, z = a hook with a C,
   k = an 8-like sign with a tail, m = a long crossed sign, f = a d-like loop), and frozen with `frozen/PREREG-mai.md`,
   `measure_mai.py` and `frozen/SHA256SUMS-mai` in commit ec68492e439 before any decoding. Departures: no RFC 3161 stamp
   (freetsa.org refused) and no push; the decoder knows the key and may have read letters in the head while naming
   signs; the margin note beside the passage was not read before the freeze.
3. **Test (one run, `measure_mai_output.txt`).** Bigram score under the f. 3 model: frozen key -2.514, 2,000 shuffled
   keys max -2.910, mean -3.325, z = 7.3: passed. Decryption (`decryption-mai.txt`): "de mkaiser cicht so hefftig /
   aczelegen alsseine aigntsachen".
4. **A decipherment of the time.** The margin of f. 18r, keyed to the passage by a "+", reads in a hand of the time:
   "Dem Keis[er] nicht so hefftig angelegen als seine aigen sach" (read after the decode). It agrees with the decode in
   every word the key gives (dem, kaiser, so, hefftig, als, seine, sachen) and supplies the three the frozen signs do not.
   This is new, independent evidence for the key; it has no p, so **p stays untested**.
5. **Count of the May passage** (`reading-mai.txt`, its own document): 10 cipher words, 7 read, 3 holes ([n]icht,
   a[n][g]elegen, aig[en]) = 0.70. The overall count is 61 of 70 (0.871).
6. **Image rereads after the decode (recorded, not counted).** R11 (image 46, 24v l. 7): the fourth sign is a 2 joined to
   a large looped C, the compound g of "widerabgreiffung" in the same line, not two r signs (bürger). R19 (image 47,
   25r l. 30): the first sign has the crossing loop of the key's i, as in "monnichhausen" two lines above, not the b
   (iost = Jost). Flat Z (image 41, 22r l. 17): an angular Z with flat top and foot, clearly a sign of its own beside the
   writer's small r. May: the 7-like sign in a[n]gelegen has a dot at its left (Schmidt's n is dotted) and the Hz compound
   begins with a full 2, like Schmidt's g. All these looks were made with the decode known, so the words stay holes
   until a blind copy (a reader who has not seen the decode) records the same signs.
7. **Language model** `de-1500s`: Rauens_urg prefers p (-1.692 per character) over b (-1.977), i, y, q, r and x; _lato
   gives i -1.974 and p -2.007 (no decision); "burger" over "burrer"; "jost" over "bost". No value changed.

## Blind second copy and collation, 25 Dec 2026

By an AI agent of this project; credits above unchanged.

1. **The copy.** An AI agent with no access to the repository, the key, the readings or the decodes copied the cipher
   stretches of images 35 (May passage), 46 and 47 (R11-R19) in sign labels of its own, S1-S25, with a description of
   each label and its doubts (`verification/blind_copy_2026-12-25/`, not edited; its image-47 lines 26-28 are our
   28-30). It found S8/S19 (looped vs plain C) and S11/S12 (dot before 7) hard to tell apart, and was unsure whether
   the free dots (S23) are signs. R01-R10 (images 41-44) were not copied again.
2. **Collation** (`collate.py`, `COLLATION.md`, `result_collation.txt`). The stretches were aligned with our runs and a
   label mapping built only from places that neither copy doubts and that are not next to a sign one copy lacks. It
   is one to one for 15 labels; our g is split into two labels (S10 + S17); S10+S22 and S25 are counted as S10+S17 and
   S24 where SIGNS.md says "maybe same". One label, **S5, covers our w and k** (and once our h): the copy never gives
   w a label of its own, so S5 confirms neither. 236 signs compared: 213 agree undoubted, 10 differ, 6 doubted in the
   blind copy, 7 under S5, 2 next to an extra S19 in *widerabgreiffung*.
3. **Rule** (as servin1923 and trevino1878): a cipher word is sure only if it was read in the first count, every sign
   agrees in both copies under the mapping, and neither copy doubts it. A word that was a hole because its letter came
   from a look at the image after the decode becomes sure only if the blind copy shows the same sign, confirmed and
   undoubted, and the copy's own "maybe same" note does not cover the pair at issue. No difference was settled by a
   look at the image.
4. **Result.** 13 words became holes: July *widerabgreiffung*, *holen*, *gar*, *wenig*, *furstentumb*, *betretten*,
   *knecht*, *vberfeld*, *stetten*, *kuntschafft*, *zerung*, *schencken*; May *kaiser*. None of the five earlier holes
   became sure. Where the blind copy gives sense the first does not, it is recorded and the word stays a hole: in
   *bur[g]er* it shows the g compound (but doubts it), in *[J]ost* the i sign (but S8 is "maybe same" as the b sign
   S19), in *[n]icht* and *a[n][g]elegen* the n sign (S11, "maybe same" as the c sign S12) and in *a[n][g]elegen* the
   g; in *aig[en]* it reads *aigne* (e for the first copy's t). In *holen* its signs give *(k/w)omen*.
5. **Counts.** July 54 -> 42 of 60 (R11-R19 26 -> 14 of 28; R01-R10 28 of 32, unchanged); May 7 -> 6 of 10; overall
   61 -> 48 of 70 (0.871 -> 0.686). A milder reading of the mapping (S5 taken as k, only its w places differences)
   would give 52 of 70 (0.743); it is not used. Either way the target is under the 80% of the "read in part, open
   avenues" tier (README Conventions, 9 Dec 2026: "under 80% with workable gaps, a target stays in progress (or
   *decoded, not read*)"); no counted document is under 60% (May 0.600). Status set to in progress.
6. **One copy for R01-R10.** README Conventions carry no rule that a word needs two copies; the two-copy rule is
   applied, as on trevino1878, only where a second copy exists. R01-R10 (28 read words, images 41-44) rest on the
   one key-aware copy. That is a disclosed limitation, not a hole.

## Decisions of 28 Dec 2026 (session, under the maintainer's delegation of 20 Dec)

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- A place where the first two copies differ, or where one of them doubts, is settled when the third independent blind
  copy reads it undoubted and agrees with one of the two copies' undoubted readings, so that two of three copies agree
  undoubted; otherwise it stays a hole. A word is sure when every one of its groups is settled this way or agreed by
  both first copies. A disagreement brought in by the third copy alone, where the first two agree undoubted, does not
  unsettle a place. This rule is disclosed on any page that carries these figures.
- **Four copies (extension of the two-of-three rule, 28 Dec 2026, as for delmonte1672).** A place where the first two
  copies differ, or where one of them doubts, is settled when at least two copies read it undoubted and agree, and no
  other reading has as many undoubted copies; otherwise it stays a hole. A word is sure when every one of its groups is
  settled this way or agreed by both first copies. A disagreement or doubt brought only by the third or fourth copy
  where the first two agreed undoubted does not unsettle that place. Disclosed on any page that reports these figures.

## Third copy and three-way collation, 28 Dec 2026

By an AI agent of this project; credits above unchanged.

1. **The copy.** An AI agent with no repository access, no key and no sight of the other copies copied the cipher
   stretches of Arcinsys images 35, 46 and 47 (f. 18r, 24v, 25r) in labels of its own, S1-S29, told to keep look-alike
   signs apart (`verification/blind_copy3_2026-12-28/`, its files not edited; its image-35 lines 17-18 are our 13-14).
   R01-R10 were not copied again.
2. **Mapping** (`collate3.py`, `COLLATION3.md`, `result_collation3.txt`; `collate.py` of 25 Dec was refactored into a
   `build()` that `collate3.py` imports, with its output unchanged). Built from the aligned sequences and checked against
   its SIGNS.md: one label per sign of ours, with n as a dot or colon + 7 (S17+S10, S18+S10) and g as flat z + loop
   (S15+S16). It **keeps k (S5, four places) and w (S23, one place, an S with a bar like the key's ξ) apart**, which
   the second copy did not. The value of a label at a place is taken from its other undoubted places (leave one out).
3. **Places** (236 signs of R11-R19 and May): 192 agree in all three copies undoubted; 19 agreed undoubted by copies 1
   and 2 where copy 3 alone differs, doubts or gives no value (still settled: two of three agree); 10 settled 2-of-3;
   15 unsettled.
4. **Words.** Sure again: July *knecht*, *kuntschafft*, *schencken*, May *kaiser* (the k). No word sure after two
   copies became a hole. Still holes: *widerabgreiffung* (its w is S23, a label with no other place), *bur[g]er*,
   *holen* (copies 2 and 3 read m for its l; h, S5 and f for its h), *gar* (copy 3's lone S15 ties g and r),
   *wenig* (S5 doubted), *furstentumb* (copies 2 and 3 s, copy 2 doubted), *betretten*, *vberfeld* (both blind copies
   doubt), *stetten* (copy 3 a), *zerung* (both blind copies g, copy 3 doubted), *[J]ost* (copies 2 and 3 read i, but
   copy 2's i is a reading of its "maybe same" pair S8/S19 and counts as doubted under the 25 Dec rule; taken as
   undoubted it would give 53 of 70, not used); May *[n]icht* (copy 3 c), *a[n][g]elegen*, *aig[en]* (its n now
   settled; the last sign unsettled).
5. **Counts.** July R11-R19 14 -> 17 of 28, R01-R10 28 of 32 (one copy, unchanged): July 42 -> 45 of 60 (0.750); May
   6 -> 7 of 10 (0.700); overall 48 -> 52 of 70 (0.686 -> 0.743). Under the 80% of the "read in part, open avenues"
   tier, and the flat Z gap is workable: status stays in progress; the write-up is not restored.

## Fourth copy and four-way collation, 28 Dec 2026

By an AI agent of this project; credits above unchanged.

1. **The copy.** An AI agent with no repository access, no key and no sight of the other three copies copied the
   cipher stretches of Arcinsys images 35, 46 and 47 (f. 18r, 24v, 25r) in labels of its own (31 labels between S1 and
   S35), told to keep look-alike signs apart; it lists 13 "maybe same" pairs kept apart and marks 9 signs as doubted
   (`verification/blind_copy4_2026-12-28/`, its files not edited; its line numbers are ours). R01-R10 were not copied
   again.
2. **Mapping** (`collate4.py`, `COLLATION4.md`, `result_collation4.txt`; `collate3.py` refactored so that its aligner and
   its two reading functions can be imported, output unchanged). Built from the aligned sequences and checked against its
   SIGNS.md: one unit per sign of ours (table in COLLATION4.md), e.g. k = S5 (large S), w = S24 (tall S with a crossbar)
   and S29 (brace), g = S17+S18 (flat z + e-loop), z = S33+S18, n = S20 (dot-seven), c = S10/S11 (7 without a dot, short
   flag), b = S25, l = S19 (eszett), m = S4. It keeps k and w apart, as copy 3 did; each of its two w labels has one place
   only, so leave one out gives them no value. No unit is a merge.
3. **Places** (236 signs of R11-R19 and May): 184 agree in all four copies undoubted; 27 agreed undoubted by copies 1
   and 2 where copy 3 or 4 alone differs, doubts or gives no value (still settled; at none of them do copies 3 and 4
   agree on another reading); 18 settled (8 of them newly, none unsettled again); 7 unsettled.
4. **Words.** Sure now: July *gar* (g: copies 1 and 4), *furstentumb* (u: copies 1 and 4), *betretten* (b: copies 1 and
   4), *stetten* (e: copies 1 and 4), *Iost* ([J]ost; i: copies 3 and 4); May *aigne* (aig[en]; n and e: copies 2 and
   4). No word sure after three copies became a hole. Still holes: *widerabgreiffung* and *wenig* (the w), *bur[g]er*
   (the g: only copy 4 undoubted), *holen* (the h: copy 1 h, copy 3 f, copy 4 k, copy 2 no value; the l settled as m: copy 4 gives *komen* by the key),
   *vberfeld* (the v), *zerung* (the z); May *[n]icht* (first sign settled as c, copies 3 and 4: a 7 without a dot) and
   *a[n][g]elegen* (the n; its z/g compound is now settled as g).
5. **Counts.** July R11-R19 17 -> 22 of 28, R01-R10 28 of 32 (one copy, unchanged): July 45 -> 50 of 60 (0.833); May
   7 -> 8 of 10 (0.800); overall 52 -> 58 of 70 (0.743 -> 0.829). Over the 80% of the "read in part, open avenues" tier,
   no counted document under 60%, key evidence from outside the text (the f. 4 key sheet, the held-out April test
   against f. 3, the margin decipherment of the May passage), and the flat Z gap and six July words still workable:
   status read in part, open avenues; the write-up is restored.

## Addendum of 26 Dec 2026, not yet folded in

An addendum of 26 December 2026 by Nithin Nagarajan with an AI agent (`addendum_2026-12-26/`, its README and WORKLOG;
not edited here) is still to be folded in, at his request after this pass. It reads the date line as "Donnerstag
nach Margarethe" (15 July 1540, the pencil date; one look at image 50, not blind), gives a second copy of R01-R19 that
saw the key sheet (blind to the transcription and decodes, not to the key; it reads the flat Z as r in all four places),
compares April passages 9-24 with f. 3 (550 of 556 letters agree, 98.9%; no p, q, x or y), and notes a possible cipher
group on f. 19r ("buben"?, one copy, first sign doubted). It changes no count here: its copy of R01-R10 saw the key
sheet and is not counted as an independent copy, and the f. 19r group is not counted.

## Remaining gaps

- Flat Z sign in Rauens[p?]urg x3 (R01, R04, R07) and [P?]lato (R10): 4 words - blocker: workable; p by elimination and
  by the `de-1500s` model, not covered by a held-out test; the May passage has no flat Z sign. To settle: a fresh text
  in this key with p (Samtarchiv III 116, 63, where Küch puts part of the May papers, and III 114, 62, are not located:
  the Arcinsys search needs a browser session).
- Six July words of R11-R19 not settled by four copies - blocker: workable; widerabgreiffung and wenig (the w sign),
  bur[g]er (the g compound), holen (the h, no reading in two copies; the l settled as m), vberfeld (the v), zerung (the z): at the
  resolution of the Arcinsys images the copies differ or doubt at one sign of each, or give it a label with no other
  place (`verification/blind_copy4_2026-12-28/COLLATION4.md`); a person on the original or a sharper image, or a
  further blind copy, could settle them; not settled by an AI look after the decode.
- May [n]icht and a[n][g]elegen: 2 words - blocker: illegible; the margin decipherment of the time gives the words; at
  the scan's resolution the dot that makes the 7-like sign an n is not agreed: the first sign of nicht is settled as c
  (copies 3 and 4 see no dot), and no reading of the n of angelegen is undoubted in two copies; left for a person.

## Escalation

- [x] siblings: the April sister letter (f. 2) opened on 22 Dec 2026 (passages 1-8, the held-out test; its f. 3 reading of
  all 24 passages has no p, j, q, x or y); Schmidt's May 1540 letter to Stopler (ff. 18-19) opened on 25 Dec 2026: one
  cipher passage, transcribed and frozen before decoding, read 7 of 10 with a margin decipherment of the time; it has no
  p. April passages 9-24 (image 8; f. 3 reading, no p): compared with f. 3 in the addendum of 26 Dec 2026, not yet folded in; Samtarchiv III 116, 63 and III 114, 62 (not located);
  DECODE not searched for this key.
- [x] clear-pages: f. 3 is the archivist's reading of the April letter; the margin glosses of f. 25r (Gebhart Schenck,
  von Mönnichhausen / Amelunxen) and the margin decipherment of f. 18r agree with the decodes; no clear copy of the July
  letter is known.
- [x] known-keys: the key on f. 4 is the key of this correspondence and is the one applied; no other key of Seggerde,
  Stechau, Schmidt or Heinrich's chancery of 1540 is known to this project.
- [x] print: Küch, Politisches Archiv I (1904), pp. 485-486, no. 774 (summary only, no text); Lenz, Briefwechsel I-III
  (nothing on this letter); 24 Dec 2026 web searches for Plato von Helversen, Georg von Rauenspurg and the Münchhausen
  brothers in 1540: nothing printed on the letter.
- [x] key-rebuild: the flat Z sign valued p by elimination from the key's letter set and its two contexts; `de-1500s`
  prefers p in Rauens_urg (25 Dec 2026); not covered by a held-out test.
- [x] retry: every hole retried against the key, the context and (25 Dec 2026) the images; the image looks came after the
  decode and are recorded, not counted.
- [x] second copy, 25 Dec 2026: a blind copy of images 35, 46 and 47 by an AI agent without the key, collated sign by
  sign (61 -> 48 of 70; see "Blind second copy and collation"); images 41-44 not copied again.
- [x] third copy, 28 Dec 2026: a further blind copy of images 35, 46 and 47, told to keep look-alike signs apart,
  collated three ways under the session decision of 28 Dec 2026 (48 -> 52 of 70; see "Third copy and three-way
  collation"); images 41-44 not copied again.
- [x] fourth copy, 28 Dec 2026: a further blind copy of images 35, 46 and 47, collated four ways under the four-copy
  extension of that decision (52 -> 58 of 70; see "Fourth copy and four-way collation"); images 41-44 not copied again.

## Transcription doubts

- flat Z sign "Zp" (R01, R04, R07, R10) - read: p by elimination; checked: decode, transcription, image 41 (25 Dec 2026:
  a distinct angular sign, not the r).
- "2 2" in R11 (24v l. 7) - read: bur[g]er, a hole; checked: decode, transcription, image 46 (after the decode: the g compound); blind copy: the g compound S10+S22, doubted.
- first sign of R19 (25r l. 30) - read: i (Iost, Jost), settled by the third and fourth blind copies on 28 Dec 2026 (a hole before); checked: decode, transcription, image 47 (after the decode: like the i sign); blind copy: S8 (the i sign), which it calls "maybe same" as S19 (the b sign).
- May M1 sign 9 and M2 signs 2-4 and 8-9 - read: holes until 28 Dec 2026; after the fourth copy [n]icht and a[n][g]elegen stay holes and aig[en] reads aigne; checked: image 35 (after the decode), decode, transcription, margin decipherment; blind copy of 25 Dec 2026: n, the g compound and e (nicht, angelegen, aigne), with the n/c pair called "maybe same": holes.
- signs of R11, R19 and May doubted or differing in the third copy of 28 Dec 2026 (`verification/blind_copy3_2026-12-28/COLLATION3.md`) - read: as settled by the four-way rule; checked: image (the copy was made from it), decode, independent transcription (third blind copy): R11 sign 4 S15+S20? (doubted); R19 sign 1 S7 (i); May [n]icht S10 (c), a[n][g]elegen S17?+S10 (n, dot doubted) and S15+S20 (no value), aig[en] n and S19 (no value): none of these holes was settled two of three.
- signs of R11, R19 and May in the fourth copy of 28 Dec 2026 (`verification/blind_copy4_2026-12-28/COLLATION4.md`) - read: as settled by the four-way rule; checked: image (the copy was made from it), decode, independent transcription (fourth blind copy): R11 sign 4 S17+S18 (g, undoubted, the only undoubted g: unsettled, bur[g]er a hole); R19 sign 1 S7 (i, with copy 3: settled, Iost); May [n]icht S10 (c, with copy 3: settled as c, a hole), a[n][g]elegen S20? (n, doubted: unsettled) and S17+S18 (g, with copy 2: settled), aig[en] S20 and S22 (n and e: settled, aigne).
- the 10 signs that the blind copy of 25 Dec 2026 reads differently, the 6 it doubts and the 7 under its label S5 (R11-R19, May; `verification/blind_copy_2026-12-25/COLLATION.md`) - read: as the first copy, with the blind reading recorded; checked: image (both copies were made from it, no look after the decode settled them), decode, independent transcription (blind copy); their words are holes, not settled by a look at the image.

## Open (22 Dec 2026, kept)

- Check the literature on Heinrich the Younger for a print of this letter or of the margin decipherment.
- Identify Georg von Rauenspurg and settle the p sign; reread R11 (bürger) and R19 (bost) on the image at higher magnification.
- The rest of the April letter against f. 3 (passages 9-24, image 8), not done here (the May letter was opened on 25 Dec 2026).
