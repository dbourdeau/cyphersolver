# Siena, Concistoro 2308 fasc. 2 no. 14 (DECODE R4802): Sienese envoys to the Priori, before 1439

Status: read in part: 232 of 343 cipher words (67.6%) from the image and the key alone (third reading, 2 January 2027). 34 more words (266, 77.6%) rest on a doubtful sign settled by the sentence. The entries below dated 2026 are the history; their figures and "not separable" are superseded.

## Third reading, 2 January 2027

The key is the one this repository recovered from the signs alone on 24 September 2026. What is new is the reading.

- **Image.** DECODE R4802 at its full size (4000 x 2248), contrast levelled, each line cut into enlarged strips. Not in the repository.
- **Two copies.** `transcripts/no14_v3_copyA.txt` lists every shape the ink allows for a doubtful sign; its maker knew the 2026 key and reading. `transcripts/no14_v3_copyB.txt` was made from the strips and a chart of sign shapes, with no key, language or reading. 1,379 of 1,517 aligned positions agree outright and 25 more share a listed alternative.
- **The look-alike classes separate.** In nearly all places (copy B keeps both options in 13) the copies tell the curved 9 (a) from the loop on a stem (i) and the barred q (i), and the plain b (c) from the b with a loop (l). The 2026 notes called these inseparable.
- **Key.** `key14_v3.txt`. Three values are new or changed: small r = b, bar with a dot = e (was f), cross = i (was a). They came from this same text and were not fixed before a test, so they have no independent proof. `test_new_values.py` puts every letter in each place: for the bar with a dot the letter model prefers e; for the cross it puts e just ahead of i, and *noi* and *salvi* decide for i; for the small r it puts b only fifth, and the value rests on whole words (*debito, brieve, liberacione, Bologna, Bindoto*). Without the three values the counts are 220 (64.1%) and 251 (73.2%).
- **Count.** `count_v3.py` applies the key to `transcripts/no14_v3_words.tsv`. A word cut by a line end is counted once, with the worse status of its halves. S 232 words, every sign clear. D 34, a doubtful sign with its possible shapes listed, settled by the sentence. L 15, a lost sign supplied. O 28, a letter the writer left out or miswrote. U 20 unread. K 12 code signs. C 2 in ordinary script. Only S is in `fraction_read`. `check_reading_v3.py` confirms that the running text and the table agree word for word.
- **Check.** Independent AI check; no person has compared the readings with the scans. The checker went through the word table on the image and lowered the clear words; a second cold check of text, English and page lowered them again, to the figures above.
- **Sentence score.** `docs/_check_reading.py` gives 6 of 28 clean sentences (0.21), for which its label is "not a reading". It counts as holes old Sienese spellings that its word list lacks (*conpangia, inpresa, aferma, guera, liberacione, umilemente*). On explicit gaps and queried words alone it is 16 of 28 (0.57). "Read in part" is our judgement from the text of lines 5 to 13 and 16 to 23; lines 1 to 4 have gaps, and lines 14, 15 and 24 to 26 do not hold together. A reader should confirm the class.

**What changed in the content.**
- Place and month: the subscription reads *i(n) Bolo(n)ga, d-* [sign] *marco*. The signs give *bologa*: the first five letters are clear, the last is faded at the torn edge, and the *n* has no mark. The last word is taken as the month, *março*, because it follows the place, *d-* and one unread sign; the signs alone could also spell the name Marco, as the 2026 notes had it. The earlier "Rome?" came from *roma* in a note the writer added about a sign, and the signatory "Marco" goes with the month. The envoys leave "on the 10th, tomorrow morning", so the day may be 9 March; the sign before *marco* is not read.
- <7H> is in the field at Forlì (*a ca(m)po a furli*, every sign clear), not at Naples, and an agreement is hoped for.
- "The three powers" was a misreading of *le v(os)tre potencie*, "your powers".
- Letters can be sent to Nicolò di Bindotto.
- The year is still open. It is before the end of 1438 (issue #6010, Mikael Hammarlind). A March with an army before Forlì and Sienese envoys at Bologna is a new test for it; no source was found here that settles it.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): **read in part, lines
L01-L06 only** (424 of about 1,500 tokens, 28%): the envoys arrived safe and are ready to follow the Signoria's
commands; Domenico met a servant of <7H> this morning. **L07-L26 are decoded, not read**: unread runs, queried words
and code signs in nearly every line give a gist, not sentences. The 58.6% is withdrawn as a reading figure.

23 Oct 2026, re-read (REREAD_BRIEF batch b34; `transcripts/no14_L07-L26_reread_log.md`): **L07-L26 kept decoded, not
read.** DECODE R4802 re-fetched (two images, nothing attached); the second pass's text written out as
`transcripts/no14_L07-L26_reading.md` (partial, 0.048 plain / 0.143 explicit holes) with English; the doubtful words rest
on look-alike sign classes (a/i, u/n, o/i) above the 3% limit, and the DECODE image does not separate them.

Split on 14 Oct 2026 from `siena1421` under the one-key rule (George Lasry, 14 Oct 2026). The old entry grouped the
whole bundle of Sienese cipher letters (Concistoro 2308 fasc. 2), each in its own key. This letter has a key of its
own; the other letters with recovered keys are their own entries, each a different cipher with its own page: no. 25
([`targets/siena25/`](../siena25/NOTES.md)), no. 18 ([`targets/siena18/`](../siena18/NOTES.md)), no. 4
([`targets/borghesi1456/`](../borghesi1456/NOTES.md)), nos. 6 and 24 (George Lasry's
[`targets/siena1431/`](../siena1431/NOTES.md)). The unread pieces, the key index and the shared solvers stay in
[`targets/siena1421/`, now the collection index `research/siena2308/`](../../research/siena2308/README.md). The work below was done on 24 Sept 2026 and is carried over from its NOTES;
the transcriptions, `key14.txt`, `prep14.py` and `apply14.py` moved here on 14 Oct 2026.

Work date: 2026-09-24. From catalogue 336 (now narrowed to the unread pieces).

## The document

ASSi Concistoro 2308, fasc. 2, no. 14, DECODE R4802 (ASSi images, git-ignored). Whole-page letter to the "Magnificis et
potentibus dominis Prioribus [et] Capitaneo Civitatis Senarum", 23 full lines + subscription; dorsal list of names.

## Transcription and key

- ~1,300 cipher tokens in 248 point-divided words (agent B, `transcripts/no14.txt`, then `no14b.txt` after splitting
  the old OBAR into OL / OR / O). `no14_signs.tok` measured 14 Oct 2026: 1,291 tokens, 44 distinct; the second reading
  pass counts 1,495 sign tokens with the classes it settled.
- System: Italian, simple substitution with a few homophones (e = TR, 2; o = 6, P; i = Q4, PD, L; a = EQ, Q, TL;
  à = O+")"; q/g = Z), word points kept, two or three code signs for persons (7H, Z7).
- Attack history: plain homophonic anneal (`research/siena2308/wordsolve.py`, 10 x 300k) stuck at nonsense; a hand crib
  ('8 6 RR IB VB Q' = nostra/vostra, 'RR IB EQ IB 6' = stato, 'Y 6 RR IB VB' = vostr-) pinned the key and Italian
  appeared; then the staged solver `homsolve2.py` (order 3 -> 4, frequency-seeded restarts, swap moves) reached the
  same key with no crib at all. So: key recovered from ciphertext only (`key14.txt`).

## Reading

- First reading (agent B, `transcripts/no14_reading.txt`): envoys of Siena on a journey write to the Signoria: "per la
  gracia di dio noi arivamo qui hieri da sera salvi e ... la nostra compagnia, e siamo pronti a seguire lo nostro camino
  ... del vostro stato e dela vostra cità e di tuta Toscana: significhiamo a la Signoria vostra come questa matina,
  trovandosi Domenico con uno servidore di <7H> ... a ragionare per spacio d'ore due ... a <7H> è dispiaciuto ... la
  inpresa ... per <Z7> di (420) ... ancora afferma l'amico vostro che Carlo Malatesti e ogni altro sono [in] questa
  medesima gielosia ... Toscana unita con le ... tre potentie ... discopertamente ... guera con <Z7> per conservacione
  da (420) e per conservacione loro ... <7H> è a Napoli ... li servidori vostri ... Marco". Glyph findings: '8' is two
  glyphs (compact 8 = v/u; tall theta = n); D also covers a delta-c; 'o–o' joined = f; PLUS^dot = i; arcs = nasal
  abbreviation; gn written ngn.
- Second pass (`transcripts/no14_reading2.txt`, COUNT): 1,495 tokens; 876 (58.6%) in words read as sense, 436 (29.2%)
  doubtful, 161 (10.8%) unread, 22 (1.5%) code signs and numerals (<7H> x4, <Z7> x2, (420) x2, 10).
- **Date.** Not in the text read. Carlo Malatesta of Rimini (1368-1429) is alive; Siena and "tuta Toscana" are to join
  "tre potentie" in open war with <Z7>. Candidates: the Ladislaus war 1409-14 or the Visconti war 1423-24. Either way
  c. 1409-29 if he is the lord of Rimini, at or before Meister's 1421 for no. 1: a candidate for the project's oldest-cipher record only if the date
  can be fixed. **Which Carlo is not stated** (Mikael Hammarlind, issue #6010, 1 January 2027): Carlo Malatesta of Pesaro
  died on 14 November 1438 (Dizionario Biografico degli Italiani, Treccani, opened 1 January 2027), so the safe limit is
  the end of 1438. Places to look for the date and the writers, named by him from the inventory and not opened here:
  Concistoro 2406, 2407 and 2410-2412.

## Validation

`mk_validation.py` (split from siena1421's combined script on 14 Oct 2026) writes `validation.tsv` for no. 14 alone;
`docs/_validate.py siena14 --write`: pass (see profile.json outcome.validation).

## Verification v8, 23 Oct 2026

The translation wave could not translate L01-L06. Their running text (`transcripts/no14_L01-L06_reading.md`, the second
pass with its tags as holes) scores **0.0** on explicit holes (0/7), hole rate 0.289: the gist holds, but every sentence
carries doubtful words resting on look-alike sign classes the DECODE image does not separate. **Back to decoded, not
read**; no line of the letter reads: class **not read**, method not solved (the ciphertext-only key kept as an
`outcome.parts` item), `fraction_read` 0.28 -> 0. L08-L26 still not re-compared sign by sign (not-attempted), so the
target is in progress.

## Remaining gaps
- unread words lost to stains, holes and blots: the ends of lines 3 to 5 and 14, one word each in lines 16 (*..ciera*) and 19 (*.ara*), part of line 24 - blocker: illegible; two copies at the full size of the DECODE image; a sharper photograph of the right edge, from Siena, would be needed
- unread groups that are clear on the image but not understood, probably abbreviations: in lines 1, 7, 13, 15, 17, 18, 25 and 26 - blocker: no-key-material; each occurs once or twice, too little to value from the text (20 unread in all with the item above)
- 15 words with a lost sign and 28 with a letter left out or miswritten by the writer, supplied in the reading and not counted - blocker: illegible; holes, blots and the writer's own slips
- code signs <7H>, <Z7>, (420), <13> and three single signs in the note of line 24 (12 places) - blocker: no-key-material; no key sheet in this system in the busta
- the year, the day in March and the senders' names - blocker: needs-physical-access; not in the text read; Concistoro 2406, 2407 and 2410-2412 in Siena are the places to look (issue #6010)

## Escalation
- [x] siblings: the whole busta opened (keys R4746-R4789, letters R4790-R4814, R1858); no other piece in this key
- [x] clear-pages: none; the dorsal list of names is not a decipherment
- [x] known-keys: all 43 key sheets of fasc. 1 compared by eye; none fits
- [x] print: Meister 1902, Cecchini 1952; no printed decipherment found
- [x] key-rebuild: key recovered by homsolve2 from the ciphertext alone, hand crib confirmed it; glyph classes settled on the images
- [x] retry: 23 Oct 2026 (b34) R4802 re-fetched, L07-L26 written out and scored, L07 compared on the image
- [x] retry: re-read sign by sign on the images with the extended key (two passes); doubtful words regraded in the reading files
- [x] retry (23 Oct 2026, v8): L01-L06 running text scored on explicit holes (0.0); decoded, not read
- [x] retry (2 January 2027): whole page recopied twice at full size, three sign values settled, every word graded; read in part
