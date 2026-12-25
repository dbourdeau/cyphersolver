# seggerde1540 - cipher passages of two letters of May and July 1540 (HStAM 3 Nr. 774), deciphered with the archival key on f. 4: read in part, 61 of 70 cipher words

Status: read in part, open avenues (25 Dec 2026: 61 of 70 cipher words by the strict count, the July letter 54 of 60 and Schmidt's May letter 7 of 10; the remaining gaps are workable: a blind re-transcription of seven signs and a fresh text with p)

**Document.** Joachim von Seggerde (court marshal) and Balthasar von Stechau (Großvogt of Wolfenbüttel) to Duke Heinrich the Younger of Brunswick-Wolfenbüttel, dated at the end "Montag nach Margarethe" (pencil date on f. 22: 15 July 1540). Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv Landgraf Philipps), Nr. 774, ff. 22-27, Arcinsys images 41-50 (https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v3200165). The file is part of the papers of Duke Heinrich captured by Hesse in 1542/1545 ("Aktenbeute"). Images are not copied into this repository; links only.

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

## Word ledger (cipher words of the July letter)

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

## Remaining gaps

- Flat Z sign in Rauens[p?]urg x3 (R01, R04, R07) and [P?]lato (R10): 4 words - blocker: workable; p by elimination and
  by the `de-1500s` model, not covered by a held-out test; the May passage has no flat Z sign. To settle: a fresh text
  in this key with p (Samtarchiv III 116, 63, where Küch puts part of the May papers, and III 114, 62, are not located:
  the Arcinsys search needs a browser session).
- R11 bur[g]er: 1 word - blocker: workable; the image (25 Dec 2026) shows the g compound, seen after the decode; a blind
  re-transcription of image 46, 24v l. 7 settles it.
- R19 [J]ost: 1 word - blocker: workable; the image shows a sign like the key's i, seen after the decode; a blind
  re-transcription of image 47, 25r l. 30 settles it.
- May [n]icht, a[n][g]elegen, aig[en]: 3 words - blocker: workable; the margin decipherment of the time gives the words;
  a blind re-transcription of image 35, f. 18r ll. 13-14, settles the signs.

## Escalation

- [x] siblings: the April sister letter (f. 2) opened on 22 Dec 2026 (passages 1-8, the held-out test; its f. 3 reading of
  all 24 passages has no p, j, q, x or y); Schmidt's May 1540 letter to Stopler (ff. 18-19) opened on 25 Dec 2026: one
  cipher passage, transcribed and frozen before decoding, read 7 of 10 with a margin decipherment of the time; it has no
  p. Not done: April passages 9-24 (image 8; f. 3 reading, no p); Samtarchiv III 116, 63 and III 114, 62 (not located);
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

## Transcription doubts

- flat Z sign "Zp" (R01, R04, R07, R10) - read: p by elimination; checked: decode, transcription, image 41 (25 Dec 2026:
  a distinct angular sign, not the r).
- "2 2" in R11 (24v l. 7) - read: bur[g]er, a hole; checked: decode, transcription, image 46 (after the decode: the g compound).
- first sign of R19 (25r l. 30) - read: [J]ost, a hole; checked: decode, transcription, image 47 (after the decode: like the i sign).
- May M1 sign 9 (7 for n) and M2 signs 2-4 (7, Hz for n, g) and M2 "En 9" (for e n) - read: holes; checked: decode,
  transcription, image 35 (after the decode), margin decipherment.

## Open (22 Dec 2026, kept)

- Check the literature on Heinrich the Younger for a print of this letter or of the margin decipherment.
- Identify Georg von Rauenspurg and settle the p sign; reread R11 (bürger) and R19 (bost) on the image at higher magnification.
- The rest of the April letter against f. 3 (passages 9-24, image 8), not done here (the May letter was opened on 25 Dec 2026).
