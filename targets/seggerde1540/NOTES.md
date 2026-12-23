# seggerde1540 - cipher passages of a Brunswick letter of July 1540 (HStAM 3 Nr. 774), decoded with the key on f. 4 (decoded, not read until a reading_review is recorded)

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

## Word ledger (cipher words of the July letter, our count)

60 cipher words: **49 sure, 10 probable, 1 unresolved** (81.7% sure, 98.3% sure + probable).

- Probable (10): Rauens{p}urg x3 (p sign value inferred, see above; the person is not identified); {Plato} (same sign; Plato von Helversen is a known name of the period, not checked in a source here); {gegengarde}/{gegengard} x2 (decoded letter for letter; the sense "counter-band of soldiers" rests on context); {bür[g]er} (frozen transcription has r r, the sense requires g: our misreading or the writer's); {Amelongsen} (decoded as written; the margin gloss reads Amelunxen); Bulaw (Bülow, written so); Helverssen (decoded as written; family name Helversen).
- Unresolved (1): <bost> in R19 (decoded b-o-s-t; sense not found).
- The blind reader's stricter count (45 sure / 14 probable / 3 unresolved of 62) also marks dan, holen, vberfeld, abgreiffung and schencken on sense; the letters of these words are not in doubt.

## Open

- Check the literature on Heinrich the Younger for a print of this letter or of the margin decipherment.
- Identify Georg von Rauenspurg and settle the p sign; reread R11 (bürger) and R19 (bost) on the image at higher magnification.
- Other cipher passages in the same file: Stephan Schmidt to Stopler, May 1540 (near images 35-38), and the rest of the April letter against f. 3 (passages 9-24), not done here.
