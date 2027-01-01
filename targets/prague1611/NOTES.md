# prague1611: three ciphered letters from Prague to Archduke Ferdinand, 1611 (lead 884)

Status: read in part, open avenues (letters 1 and 2 read from the decipherment of the time, which is also in print;
letter 3 read in part, 89 of 104 cipher words: 13 words of its unprinted decipherment are doubtful, with the word after
"etliche" and code 15; (round-18 review of PR #2905, 20 Dec 2026: the maintainers count conservatively, so in, ins and es, agreed by one AI reader on two short words and one read with context, stay holes)). Letter 3 stops here, as of 18 Dec 2026: machine and AI readers of this clerk's hand were examined
on letters 1-2, where the text is known, and none reads it well enough to settle the thirteen words (see "Where letter 3
stops" below).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Haus-, Hof- und Staatsarchiv, Wien, Hausarchiv, Familienakten 2-3 (archive information system ID 3483953), fol. 1r,
3r, 5r; the archive dates the file "1608 (ca.)". Lead 884 (Austria sweep, vetting of 29 Oct 2026: letter 1 seen,
"partly_read"). Work of 28 Nov to 18 Dec 2026 by AI agents of ours (Claude Opus 5.5); details under "Who did what".
No specialist reading of the disputed words is claimed. Cold-checked on 10 Dec 2026 by an AI agent of ours that did none of that work; the 18 Dec
2026 work (blind reading, reader exam, this follow-up) was cold-checked on 18 Dec 2026 by another AI agent of ours
(Claude Opus 5.5) that built none of it.

## Result
- **All three letters carry the decipherment of the time** written under the cipher block (letter 2's continues in
  the left margin). Letters 1 and 2 are **printed**: Hurter, *Geschichte Kaiser Ferdinands II.*, vol. 6 (1853), nos.
  CCLII-CCLIII, pp. 694-695, as the letters' own text. **Letter 3's decipherment was not found in print** (searches in
  `sources.md`); Hurter's note 5 mentions it as kept in the archive. Its transcription here is new.
- **Date and writer, from Hurter:** letter 1 is undated and Hurter places it, from its content, "unmittelbar vor der
  Krönung des Matthias" (crowned King of Bohemia on 23 May 1611); the content bears this out (a diet that some want to
  exclude Archduke Leopold's line from the Bohemian succession; neither Emperor nor King master in Prague). He heads letter 2 "1611". The writer is unnamed; Hurter reads the seal as the Trauttmansdorff arms
  and names Maximilian von Trauttmansdorff as "wahrscheinlich" the writer: an attribution from the seal, not a
  signature. Letter 3 is undated; its content (the union of the incorporated lands put off to the next diet, the
  Landgrave of Leuchtenberg, named as Rudolf's Obersthofmeister in May-June 1611 in *Briefe und Acten* vol. 9, running
  the court) fits spring 1611, and Hurter's note 5
  on a cipher letter "von gleicher Hand" probably means it: both inferred. Two reports of 25 June and 7 July 1611
  printed in the same vol. 9 tell the two pieces of news of letter 3's middle (Mollart's fief in Savoy, Leuchtenberg and
  the marquisate of Finale; see "Code 15 and Finale in print" below), which puts letter 3 in about May-June 1611 (inferred). The archive's "1608 (ca.)" does not fit the
  letters' content (Matthias king and in Prague, the Bohemian succession diet).
- **The cipher** is a reciprocal letter-swap alphabet (a/o, b/w, c/x, d/p, e/k, f/i, g/y, h/z, l/r, m/n, s/t, u/q,
  ä/ö; a 2-shaped second form of r, a 5-shaped second form of h) with word division kept, code numbers for people and
  places (3 the Emperor, 6 King Matthias, 7 the addressee, 8 Archduke Leopold, 9 the House of Austria, 11 the
  Landgrave of Leuchtenberg, 15 a person the decipherer writes "Malart" or "Malors", probably Ernst von Mollart,
  ꝛꝛ Prague) and some clear Latin
  and German. `key/key.tsv`.
- **Method: read from existing decipherment.** Every word has the decipherment of the time beside it; what is new is
  the transcription of the cipher, the table rebuilt from letter 1 and its tests, and the transcription of letter 3's
  unprinted decipherment. Letters 1 and 2 have been in print since 1853.
- **Extent (read bar, words given by the key or by the decipherment of the time beside it):** letter 1 102 of 102
  cipher words, letter 2 154 of 154, **letter 3 89 of 104 (0.856)**: overall 345 of 360 (0.958), read in part
  because letter 3 is under 95%. Letter 3's 15 holes: one word the decipherer may have written "Herrn", the person
  behind code 15, and 13 words where the key does not give the word and the decipherment's word was read only by readers
  who had seen the decode (four blind readings of the German read otherwise or could not read it;
  `reading/letter3_words_judged.tsv`, status gloss_probable). A fourth blind reading, of 18 Dec 2026, with lines of the
  same hand from letters 1-2 as a comparison alphabet, settled five of the fifteen of 10 Dec (in, ins, es, disen,
  künftigen); the round-18 review (20 Dec 2026) counts only disen and künftigen, and keeps in, ins and es as holes. If the
  thirteen are taken as the post-decode reading gives them, letter 3 is 102 of 104.
  **By the key alone** (the table frozen on letter 1, with every doubtful sign, correction and later code counted as a
  hole): letter 1 72/102 (0.706, training), letter 2 118/154 (0.766), letter 3 66/104 (0.635). `scripts/words.py`,
  `reading/letterN_words.tsv`.
- **Key tests.** The table built from letter 1 alone was frozen on 28 Nov 2026 (FreeTSA RFC 3161 stamp 17:42:55 UTC)
  and scored once on letters 2-3 against a German word list: **0.527 against a mark of 0.55, a miss** (best of 1,000
  shuffled tables 0.065). A second test, written and stamped (DigiCert RFC 3161, 10 Dec 2026 04:28:18 UTC) before it
  was run, scored the same frozen table against the decipherments of the time: share of decoded words found in the
  letter's decipherment **0.565 against a mark of 0.50, a pass** (letter 2 against Hurter's print 0.524, letter 3
  0.622; best of 1,000 shuffled tables 0.028; letters swapped 0.280). The decipherments existed and had been read before
  the second test was written, and letter 3's reference was read after the decode: against two blind readings of
  letter 3's German made before any decode was seen, the same measure gives **0.400** (shuffled tables at most 0.033;
  letter 2's decode against that reference 0.290), and letters 2 and 3 together 0.472, under the plan's mark. See
  "Tests".

## The texts in brief
1. **Letter 1:** the Bohemians mean everything for the ruin of the Catholics, not for King Matthias; the Catholics
   hope in the Archduke; some wanted the diet to exclude Archduke Leopold and his line from the succession; the Emperor
   is ill treated; neither Emperor nor King is master in Prague; a general war may follow.
2. **Letter 2:** the Emperor is to leave Prague for an imperial city; if he leaves offended he may carry the Roman
   crown out of the House of Austria; the cause is that he was refused residence in Prague; the danger can be
   forestalled if the King or the House treats him gently.
3. **Letter 3.** The Emperor receives little advice on what may be reconciliation with the King.
   The writer fears intrigues. The proposed phrase *will have no end* depends on a doubtful negative.
   A person identified by code 15, possibly Ernst von Mollart, has obtained a fief in Savoy worth 70,000
   gold scudi. Leuchtenberg is to lay claim to the marquisate of Finale. He reportedly conducts affairs
   alone, often without the Emperor's knowledge. The writer describes the difficulty of serving at court
   and mentions the next diet. The proposed postponement of the union depends on a doubtful verb.
Readings: `reading/letter1_de.md`, `letter2_de.md`, `letter3_de.md`; English: `reading/letters_en.md`.

## Code 15 and Finale in print (11 Dec 2026)
Anton Chroust, *Briefe und Akten zur Geschichte des Dreißigjährigen Krieges*, vol. 9, *Vom Einfall des Passauer
Kriegsvolks bis zum Nürnberger Kurfürstentag* (Munich: Rieger, 1903), prints two reports from Prague that carry the
same two pieces of news as letter 3's middle sentences ("[Malart?] hott [ein] feudum [in?] [Savoia] 70^m Δ d'oro werdt
erlangt. {Landgraf von Leuchtenberg} sol final pretendirn."):
- no. 251, Peter de Vischere to Archduke Albert, Prague, 25 June 1611 (pp. 587-588; Chroust's source: Brussels,
  Secrétairerie d'État allemande, no. 96, f. 87, autograph): Chroust's summary on p. 588 reads "Der Kaiser hat Mollart
  ein Lehensgut in Savoyen geschenkt, das über 100 000 Gulden wert sein soll"; the same report quotes "Ernst von
  Molart" among the privy councillors, and the rumour that Leuchtenberg is to be dismissed.
- no. 268, Reichard Brömser to the Elector of Mainz, 7 July 1611 (p. 619): he had been told in Prague "dass sowol der
  Braunschweiger als Mollart wegen der Markgrafschaft Finale für Leuchtenberg sollizitierten, wogegen dieser dem Herzog
  die Acht, Mollart aber ein Lehen in Italien im Wert von 100 000 Kronen erlangen half".

Checked on the image: both passages, on the Internet Archive scan of vol. 9 (`briefeundactenz00mayrgoog`, printed
pp. 588 and 619). Inferred: (1) code 15 is **probably Ernst von Mollart** (Molart), the imperial privy councillor and
Hofmarschall: a fief in Savoy given to Mollart is in both reports, and the decipherer's name word, read Malart, Malort
or Malors, fits "Molart"; the sums differ (70,000 gold scudi in letter 3, 100,000 Gulden or crowns in the reports).
(2) "final" in "sol final pretendirn" is **Finale**, the imperial marquisate on the Ligurian coast that Leuchtenberg
sought, not the adverb "finally": the English of letter 3 is corrected; Chroust's no. 284 (Vischere, 16 July 1611, p. 657) also writes the
"markgrafschaft Final". (3) Letter 3 was probably written in May or June 1611: Brömser, writing on 7 July after leaving
Prague, says he had already been told the news there, and Vischere reports it from Prague on 25 June. None of this is a new reading of
the cipher: code 15's word stays a hole in the count (an identification from print is probable, and the decipherer's
word is still read three ways), and the count stayed 87 of 104 (92 since the blind reading of 18 Dec 2026). Letter 3 itself was not found in vol. 9 or in vol. 10
(Chroust, *Der Ausgang der Regierung Rudolfs II. und die Anfänge des Kaisers Matthias*, 1906, 10 Oct 1611 to Dec 1612;
`briefeundactenz00altmgoog`), searched again on 11 Dec 2026 in the Internet Archive text for Mollart/Molart, Finale,
Savoy with Lehen, and Leuchtenberg with "allein".

## Where letter 3 stops (18 Dec 2026)
**Five more words, from a blind reading.** One AI reader (Claude Opus 5.5) was given letter 3's 17 holes as enlarged
crops under neutral labels, with the 33 lines of the same decipherer's hand in letters 1-2 and their secure text as a
comparison alphabet, and no key, decode or expected word. What counted as agreement was written and hashed before the
reading (`verification/blind_2026-12-18/PREREG.md`, SHA-256 `d75a56a7...bd615d`; the order rests on local file times
only, with no outside timestamp: rules 18:14:51, hash 18:14:55, the reader's brief 18:15:15, its report 18:23:28, all
18 Dec 2026 EST; folded spelling, exact for words of up
to three letters, one edit for four to six letters, two for longer; confidence medium or high; not chosen from context
alone). Five places agreed: **in, ins ("in dz"), es, disen, künftigen**, three from the letter forms alone and two (ins,
künftigen) from the letter forms helped by context, which the rules allowed (they excluded context alone); they are
now counted with support from the clerk's text. For *in* (word 34), the key already gives *in* but
a cipher sign is doubtful. The word table keeps `probable` for the cipher reading. The other four
are `corrected` where the decipherment supplies a different spelling. Letter 3 went from 87 to **92 of 104 (0.885)**
and the target from 343 to **348 of 360 (0.967)** (`scripts/words.py`). At the round-18 review of PR #2905 (20 Dec 2026)
the maintainers counted conservatively: *in*, *ins* and *es* (two two-letter words and one read with context, from one AI
reader whose class scored 0.577 on short words in the exam below) are put back to gloss_probable, holes; *disen* and
*künftigen* stand. Letter 3 is **89 of 104 (0.856)** and the target **345 of 360 (0.958)**. The same reader's blind transcription of the
17 cipher words, put through the frozen table, closed none. `verification/blind_2026-12-18/score_prereg.py` rebuilds
`SCORE.tsv` from `transcriptions/raw/blind_2026-12-18_L3.tsv`. Caveat: the exam below puts readers of this kind (an
AI reader shown the same hand with its text) at about 0.58 on short words of this hand. The five words rest on such a
reader. A blind match on the specific word expected is still unlikely by chance (the reader was not told the word,
and at each place it could have read any word of the language; less so for the short, common in and es), and the
reader gave each with medium or high confidence from the letter forms.

**The reader exam.** Before any further machine reading of letter 3, readers were examined on 41 lines of the same
clerk's German in letters 1 and 2 (286 scored words, 213 of them of 2-6 letters), whose text is known from the cipher
above each line and from Hurter's print of 1853, in four folds so that no line was read by a reader that had seen its
text. Plan, ground truth and the line-cutting, model-loading and scoring-measure scripts were hashed before any
reader ran (`EXAM_PLAN.sha256`; the order rests on local file times only, with no outside timestamp: plan 19:06:55,
hash 19:07:14, first reader output 19:07:46, 18 Dec 2026 EST; `score_exam.py`, which applies the hashed measures, was
not in the hashed set); the pass mark was set then: words right
0.90, short words 0.90, character error 0.08 or less. Readers and results (`verification/kurrent_exam_2026-12-18/`;
`python3 summarise.py` there reproduces every figure):
- (a) the open handwriting model `dh-unibe/trocr-kurrent-XVI-XVII` (a TrOCR model for German Kurrent of the 16th-17th
  centuries, MIT licence, revision c599751f) as downloaded: character error 0.214, words 0.524, short words 0.615;
- (b) the same model fine-tuned per fold on the other folds' lines: 0.189, 0.566, 0.648;
- (c) blind AI readers (Claude Opus 5.5, a fresh one per fold) given the other folds' lines and text: 0.208, 0.545,
  0.577.

**All three fail**, far from the mark, so no reader read letter 3 and its count stays 92 of 104 (89 of 104 after the round-18 review's conservative count). What the exam shows:
- Accuracy shows no clear dependence on letter size or ink strength (the largest split, 0.48 against 0.56, is about
  1.4 standard errors at these counts): words right on lines below and above the median letter
  height are 0.56 and 0.50 (a), 0.56 and 0.57 (b), 0.54 and 0.55 (c); below and above the median ink contrast 0.48 and
  0.56, 0.57 and 0.56, 0.52 and 0.56. The readers fail on the large dark lines of letters 1-2 about as often as anywhere,
  so a better scan of fol. 5r is unlikely to change the reading (the archive serves 3723 x 4965 pixels at most).
- About 300 words of this hand are too few to tune on: fine-tuning on 29-31 lines brought the training loss from about
  3.4-4.2 to 0.08-0.14 while the held-out character error stayed between 0.17 and 0.39; the gain over (a) is small.
- The readers fail on short words (2-3 letters 0.67-0.75 right, 4-6 letters 0.49-0.55), and on the same confusions as
  at letter 3's open places: e, n, u and r, and this clerk's ver-/be- loops (ein/in, ewig/wenig, vill/will,
  behandelt/verhandelt).
- So a blind reader that disagrees with our word at the ten places is weak evidence against it: the same readers miss
  about 45% of words whose answer is known. The ten stay holes all the same, because the count needs a positive blind
  reading of each.
- The exam also checked our own text of letters 1-2 line by line on the image: three words of the decipherment
  transcription were corrected (letter 1: "zu" and "et" struck on the page; "genelar", not "general"), and two places
  stay doubtful ("Es" in letter 1 line 5; the decipherer's word for code 6 in letter 2's margin), listed under
  Transcription doubts. 72 of the 286 words are missed by all three readers; at 39 of them two or three readers give
  the same word (all three at 9; at 25 only the model's two runs, which are not independent of each other), so a few
  more may be slips in our reference text; crediting all 39 would lift the best reader only to 0.70.

**What the open places are.** Of letter 3's fifteen holes (twelve before the round-18 review put back in, ins and es; for
*in*, word 34, the key already gives the word and its first sign is doubtful), two more turn on one cipher sign whose reading is doubtful (kein,
whose second sign the settled transcription reads l, doubtful, where the word needs k; darbey, where the key already
gives the word and the last sign is g or q); a sign-by-sign check of those three could bring letter 3 to 92 of 104 at most
(`scripts/open_places.py`, 20 Dec 2026; 94 of 104 counting ins and es as read). At the other eight words the signs as transcribed spell another word, and the differing signs are not marked
doubtful, except one of the three at versöhnung (ron for Von,
salcher for solcher, dilferirt for differirt, letters dropped or added): these are the encipherer's own slips, which
the decipherer of 1611 corrected in his German, so only a reading of his German can settle them. The word after
"etliche" and code 15 are open for other reasons (Remaining gaps).

**What would move it forward.**
1. A person who reads German Kurrent of about 1610, reading the thirteen places blind from the image (fol. 5r, lines
   G01-G16; the places are listed under Open avenues): minutes of work for a specialist. Seven more words read would
   put letter 3 at the bar (99 of 104, 0.952).
2. Several hundred transcribed lines in this clerk's hand (other decipherments or papers he wrote, if they survive,
   most likely in the Haus-, Hof- und Staatsarchiv), to train a reader that then passes the same exam, unchanged,
   before it reads letter 3. A stronger general Kurrent model would also have to pass the exam first. One place to
   look, not checked: the neighbouring file Familienakten 2-2 in the same box (Ferdinand at Regensburg, 1608), which
   has not been opened and may hold more of this clerk's hand.

**Who read these letters before us.** The decipherer of 1611, a clerk of the recipient's side (not identified), wrote
the German under all three cipher blocks. Friedrich von Hurter printed the decipherments of letters 1 and 2 in 1853
(*Geschichte Kaiser Ferdinands II.*, vol. 6, nos. CCLII-CCLIII). Letter 3's decipherment was not found in print; its
transcription here is the first.

## Files
- `transcriptions/cipher_settled.txt`: the cipher of the three letters (two blind AI transcriptions of 28 Nov,
  settled by an AI arbiter on the images; three changes in letter 3 on 9 Dec, listed in its header). Raw:
  `transcriptions/raw/` (blind T1 and T2 of 28 Nov, settlement decisions, a third blind transcription of 9 Dec of
  letter 3 whole and ten lines each of letters 1-2).
- `transcriptions/decipherment_letter1.txt` ... `letter3.txt`: the decipherments of the time, read on the images.
- `key/key.tsv`; `decryption/letterN_decode.tsv` (the unedited key output); `reading/` (readings, word tables, English).
- `verification/test1_frozen/` (the 28 Nov freeze, manifest, FreeTSA query and reply, the run) and
  `verification/test2_frozen/` (the 9 Dec plan, references, manifest, DigiCert query and reply, the run).
- `scripts/words.py` (word tables and counts), `scripts/letter3_judgement.py`, `scripts/make_validation.py`;
  `validation.tsv`; `scripts/open_places.py` (letter 3's holes, sign by sign).
- `verification/blind_2026-12-18/` (the 18 Dec blind reading: the agreement rules hashed before it, the reader's brief
  and notes, the score and its script; the reading itself is `transcriptions/raw/blind_2026-12-18_L3.tsv`).
- `verification/kurrent_exam_2026-12-18/` (the reader exam: plan and hashes, ground truth and its notes, scripts,
  every reader's output and score, `summarise.py`, and a README on fetching the images and the model to rerun it).

## Tests
1. **28 Nov 2026 (registered miss).** Protocol, table, codes, word list, scripts and the agreed transcription hashed in
   `verification/test1_frozen/freeze/MANIFEST.txt` (SHA-256 `2625377b...4c79`); the file `MANIFEST.sha256` holding
   that hash was stamped by FreeTSA (serial 0x0AC56702, 28 Nov 2026 17:42:55 UTC; `openssl ts -verify -data
   freeze/MANIFEST.sha256 -in freeze/MANIFEST.tsr -CAfile freeze/cacert.pem -untrusted freeze/tsa.crt`: OK). Score:
   share of decoded letters in words of a German list built from another Hurter volume. Letters 2 and 3 together 0.527
   (letter 2 0.576, letter 3 0.455); shuffled tables: highest 0.065, 99th percentile 0.047. The rule was "above every
   shuffle and at least 0.55": **missed**. Rerun twice on 9 Dec: identical output. Before the freeze the agent had read
   Hurter's print of letter 1 and the opening of letter 2 (declared in the protocol). The order of freeze and run rests
   on the stamp and on local file times (run files 28 Nov 12:43:06 EST).
2. **9 Dec 2026 (registered pass).** `verification/test2_frozen/PLAN.md`, hashed with its script and references in
   `MANIFEST.txt` (SHA-256 `ada5785d...6461`) and stamped by DigiCert (serial 0x27CE4BF2DD4EF404D821D5F3735E3D72,
   10 Dec 2026 04:28:18 UTC; verified against the DigiCert Trusted Root G4 certificate) before the single run (04:28:33
   UTC). Measure: share of decoded cipher words of three letters or more whose spelling-folded form is a word of the
   letter's decipherment (letter 2: Hurter's print as OCR; letter 3: our image reading). Combined 0.565 against a mark
   of 0.50; shuffled tables at most 0.028; each letter's decode against the other letter's decipherment 0.280.
   **Pass.** Limits: the decipherments had been read, and the 28 Nov readings seen, before the plan was written; the
   letter 3 reference was made by the agent that wrote the plan, after it had seen the key's decode, so the letter 3
   figure is not independent (against a blind helper's weaker reading of the same German it is 0.333). The letter 2
   figure rests on Hurter's 1853 print and is independent of our readings. A pass shows that the table built from
   letter 1 carries over to the other two letters far beyond chance; it does not check every value.
3. **10 Dec 2026, cold check (not a registered test).** Both tests rerun twice from the files in this folder: identical
   output. Letter 3's frozen decode scored with test 2's measure, unchanged, against two blind readings of letter 3's
   German made before any decode was seen (`transcriptions/raw/coldcheck_2026-12-10_L3_blind_a.txt` and `_b.txt`):
   0.400 (36 of 90 words) against each; shuffled tables (seed 1210) at most 0.033; letter 2's decode against the same
   reference 0.290; the 9 Dec blind reading gives 0.333. These are the independent letter 3 figures; they show the
   table carries over to letter 3, but only modestly above the wrong-letter control, because short common words match
   any German text. What a score against the decipherment of the time can show: that letters 2 and 3 are in letter 1's
   cipher and that the table and the transcription reproduce the decipherer's reading; not a new reading, since the
   decipherment is on the page. The plan and script of test 2 refer to our working folder of 28 Nov, which is not in the
   repository; its files are those in `verification/test1_frozen` (same hashes). The plan and script are frozen and were
   left as they are. The order of plan, stamp and run rests on the stamp times and local file times.

## How the reading was made
The key output of each letter was compared word by word with the decipherment under it (`reading/letterN_words.tsv`).
Where the key gives the word, the reading keeps the key's spelling; where a sign is doubtful the word is marked
`{?word}`; where the key gives another letter or word (the encipherer's slips: dropped letters, r/l and s/z confusions,
a sign too many) the decipherment's word is used and marked `[word]`. Code values come from the decipherments.
`docs/_validate.py` runs on the words the key gives (`validation.tsv`). Key replay (`docs/_replay.py prague1611`, adapter `replay.py`, added 18 Dec 2026): of 366
cipher words in the three letters (the 360 counted, plus four clear words and the two second pieces of
words the encipherer split, which the replay also counts), 294 are the key's output exactly and 72 differ with a mark; none differs without a
mark (`replay.tsv`, `replay.json`).

## Who did what
- **The decipherer of 1611** (a second hand, not identified) wrote the German under each cipher block: the source of
  every value here.
- **Friedrich von Hurter** printed the decipherments of letters 1 and 2 in 1853 and named the seal and the date.
- **28 Nov 2026**, AI agents of ours (Claude Opus 5.5): two blind transcriptions of the cipher and a settlement; the
  table from letter 1; the frozen test (miss); readings of letters 2-3. Two independent AI reviews the same day read
  letter 3's decipherment and corrected "in caeteris" to "in causa est", "stets?" to "final", and proposed "Herrn".
- **9 Dec 2026**, a checking agent of ours (Claude Opus 5.5), which did none of the 28 Nov work, with one blind helper
  (Claude Opus 5.5): a third blind transcription (letter 3 whole, ten lines each of letters 1 and 2), its own reading
  of the three decipherments on the images, the three changes to letter 3's cipher transcription, the second test, the
  word tables and counts, the print search beyond Hurter vol. 6, and this folder.
- **10 Dec 2026**, a cold-check agent of ours (Claude Opus 5.5), which did none of the earlier work, with one blind
  helper (Claude Opus 5.5): two blind readings of letter 3 (its German, and the helper's cipher block as well) and
  samples of letters 1 and 2, made before any reading or decode was opened; it confirmed on the image "wie man sagt" in
  clear Kurrent in the cipher block, code 15 and "d'oro" over the triangle; reran both tests; scored letter 3 against
  the blind readings; recounted letter 3 (15 words to holes); searched five more volumes of *Briefe und Acten* and
  Stieve's *Ursprung des dreißigjährigen Krieges* for letter 3 (not found).
- **11 Dec 2026**, an AI agent of ours (Claude Opus 5.5): found in Chroust's *Briefe und Akten* vol. 9 (1903) the two
  reports of June-July 1611 that make code 15 probably Ernst von Mollart and "final" the marquisate of Finale, checked
  both passages on the scan, and corrected the English of letter 3; searched vols. 9 and 10 again for letter 3 (not
  found). **Anton Chroust** edited the reports; **Peter de Vischere** and **Reichard Brömser** wrote them.
- **18 Dec 2026**, an AI agent of ours (Claude Opus 5.5) with one blind reader (Claude Opus 5.5): checked that the
  archive serves no larger image than 3723 x 4965 pixels; gave the blind reader the 17 holes of letter 3 under neutral
  labels, with the same hand's lines from letters 1-2 as a comparison alphabet and agreement rules written and hashed
  before the reading (order on local file times only); five words settled (in, ins, es, disen, künftigen), letter 3 now 92 of 104; rechecked the Chroust
  passages in the Internet Archive text.
- **18 Dec 2026**, an AI agent of ours (Claude Opus 5.5) with four blind helpers (Claude Opus 5.5, one per fold, one at
  a time): the reader exam on letters 1-2 (plan hashed before any reader ran; order on local file times only); downloaded the open handwriting model
  `dh-unibe/trocr-kurrent-XVI-XVII` (weights from its safetensors file only), ran it as downloaded and fine-tuned per
  fold; checked the 41 exam lines on the image against Hurter's print and the key. No reader passed.
- **18 Dec 2026**, an AI agent of ours (Claude Opus 5.5): this follow-up; the sign-by-sign check of letter 3's holes
  (`scripts/open_places.py`); the three corrections to letter 1's decipherment transcription, seen again on the image.

- **20 Dec 2026**, editorial check for Andrew Beling (GPT-6). Aligned the English translation of
  letter 3 with the twelve open places in the German and added the word numbers for comparison.
  The earlier English note still described the fifteen doubts of 10 December. A separate AI reader checked the match against the German and the word table. The cipher,
  decipherment, German text, scores and review history are unchanged.

## Transcription doubts

**How to check word 20 of letter 3 (f. 5r).** The enciphered line and the contemporary clerk's
German are two separate pieces of evidence. On cipher line 03 find `bklpkm el?(s)fm k?(#)mps`.
Taking the first choice at each doubtful sign gives `bklpkm elfm kmps`. The table derived from
letter 1 gives `werden krin endt`. The middle token is the mechanical output, not a proposed
German word.

| Cipher sign | e | l | f | m |
|---|---|---|---|---|
| Value in [the key](key/key.tsv) | k | r | i | n |

The second sign is a lowercase L in the working transcription. The recorded alternative
`s` would yield `ktin`. A further blind reader saw `c`, yielding `kxin`. It would take `k`
at this position (`ekfm`) to obtain *kein*, giving “I fear the intrigues will have [no?] end.”
That is a prediction from the proposed sense, not a decision about the sign. The earlier
readers who knew the decode proposed *kein* at the start of line 04 of the clerk's German.
Four independent readings without the decode instead gave *bey*. A further look by Andrew
Beling at the handwriting sample did not resolve it. Keep word 20 open.
- word after the struck "der" (letter 3, decipherment line 4; cipher line 4 "txl") - read: Herrn?, left open; checked: image, decode, transcription; a Kurrent H-like capital and "rn", read Herrn by the checking agent and both 28 Nov reviewers, not by the 9 Dec blind helper ("Grün?") nor the 18 Dec blind reader ("zum?", low, a Z-like capital); the key gives "scr", no German word. The 18 Dec blind reader read the cipher signs t-k-l (high), against t-x-l in the three earlier transcriptions; t-k-l gives "ser" (sehr), which fits "etliche ser wol darbey befinden"; one reading against three, so not counted.
- name for code 15 (letter 3, decipherment line 5; cipher line 4 "15") - read: Malart?, left open; checked: image, decode, transcription; read Malart (checking agent), Malort (28 Nov review), Malors (9 Dec blind helper); the cipher has the number 15, which the 28 Nov transcription took as "1?(r)s?(5)"; two printed reports of June-July 1611 (Chroust vol. 9, nos. 251 and 268) make Ernst von Mollart (Molart) the probable person, which fits Malart/Malort; the image was not re-read for this.
- verb after code 15 (letter 3, decipherment line 5; cipher "zass") - read: hott (the key), decipherer hatt or soll; checked: image, decode, transcription; the long first stroke fits long s or h; the key gives "hott", a dialect form of "hat", which the reading keeps.
- "ins" or "in das" (letter 3, decipherment line 10; cipher "fnct") - read: ins; checked: image, decode, transcription; the key gives "imxs" with two doubtful signs; the 28 Nov review read "ins".
- "an" or "bey" (letter 3, decipherment line 11; cipher "om") - read: an (the key); checked: image, decode, transcription; the 28 Nov review read "bey" in the decipherment.
- "wie man sagt" (letter 3, cipher line 6) - read: clear German, wie man sagt; checked: image, decode, transcription; current-hand letters unlike the cipher's italic signs, in the cipher's ink; the decipherer copies the phrase; the key output of the three words (zkft mkmm ialys) is meaningless; the 28 Nov transcribers and the 9 Dec blind helper wrote them as letter shapes.
- superscript over the triangle (letter 3, cipher line 5) - read: d'oro; checked: image, decode, transcription; 28 Nov "g?(9)oro", 9 Dec blind helper "9'ore".
- "hatt ein böss ansehen" (letter 1, decipherment line 1) - read: hat dass ansehen (the key); checked: image, decode, transcription; the decipherer's "ein böss" is legible; Hurter prints "hat ein Peß Anſehen" (OCR); the reading follows the cipher.
- "kein" (letter 3, decipherment line 4, first word; cipher "elfm") - read: kein?, doubtful (a hole); checked: image, decode, transcription; the key gives "krin"; the 28 Nov review and the 9 Dec reading, both after or alongside the decode, read "kein"; three blind readings read "bey", and the cold checker sees a dotted y with a descender ("beÿ"); the faint word after it ends "-ndt".
- 9 further words of letter 3's decipherment (Von, gemütlicher, versöhnung, darbey, gern, solcher, zu dienen, einer, differirt) - read: as the post-decode reading has them, doubtful (holes); checked: image, decode, transcription; four blind readings read otherwise or could not read them (listed per word in `reading/letter3_words_judged.tsv`; the fourth, 18 Dec: Dan, zugleich, [x]säumen, unread, er + unread, allhier, Zeitung, sein, dissonieren). The four blind readers are AI models of one family and share its weakness with Kurrent (e read as n, final n read as y, "es" read as "ob"), so their agreement is not four independent witnesses.
- 18 Dec 2026 blind reading (letter 3, 17 places: `transcriptions/raw/blind_2026-12-18_L3.tsv`) - read: in (G06), ins (G10 "in dz"), es (G12), disen (G15), künftigen (G16) now read; checked: image, decode, transcription; one AI reader (Claude Opus 5.5) given enlarged crops under neutral labels, the 33 lines of the same hand in letters 1-2 with their secure text, and no decode, key or expected word. Agreement was defined and hashed before the reading (the order rests on local file times only) (folded spelling; exact for words of up to three letters, one edit for four to six, two for longer; confidence medium or high; not chosen from context alone). The same reader transcribed the cipher signs of the 17 words blind; through the frozen table none of them spells the post-decode word with every sign secure ("darbey" again, with its last sign g/y doubtful), so no place closed by the key alone. The exam of 18 Dec puts readers of this kind at about 0.58 on short words of this hand (`verification/kurrent_exam_2026-12-18/`), so these five rest on a weak reader; a blind match on the expected word is still unlikely by chance.
- "zu" before "excludieren" and "et" before "causa" (letter 1, decipherment line 8) - read: struck, left out of the transcription (corrected 18 Dec 2026; the 9 Dec blind reading had seen "et" struck); checked: image, decode, transcription; both have a stroke through them; the cipher has "zu" (hq) and no "et"; the reading follows the cipher and keeps "zu".
- "genelar" (letter 1, decipherment line 15) - read: genelar (corrected 18 Dec 2026 from "general"); checked: image, decode, transcription; the decipherer's slip, printed so by Hurter; the cipher gives "general" and the reading keeps it.
- "Es" (letter 1, decipherment line 5) - read: Es, kept; checked: image, decode, transcription; one heavy stroke runs through "seyen" and may reach "Es"; the cipher and Hurter have "Es"; the exam left both words out of its ground truth rather than decide.
- the decipherer's word for code 6 (letter 2, left margin, "durch den ... v. Vngarn") - read: König, kept; checked: image, decode (code 6 is the King in letter 1's decipherment), transcription; the exam's checker saw "Kaiser" (one i-dot, no descender), Hurter and the earlier transcription give "König"; code 6 is the King (letter 1); left unscored in the exam.
- 64 signs marked `?(x)` in the 28 Nov settled transcription (all letters) - read: the first reading, as `{?word}` in the readings; checked: image, decode, transcription; each was settled by the 28 Nov arbiter between two blind transcriptions (`transcriptions/raw/settlement_2026-11-28.tsv`), and the words that hold them are given by the decipherments.

## Remaining gaps
- Letter 3, 13 words of the decipherment (Von, gemütlicher, versöhnung, kein, darbey, in, gern, ins, solcher, zu dienen, es, einer, differirt; in, ins and es held as holes at the round-18 review, 20 Dec 2026) - blocker: workable, by a person only; the key gives a near spelling and readers who had seen the decode read these words in the German, but four blind AI readings read otherwise or could not read them (for "kein" all four read "bey"), and no machine or AI reader passed the exam on this hand (best 0.57 of words, 0.65 of short words, against 0.90). Eight of the ten are the encipherer's slips that only the decipherer's German settles; two (kein, darbey) turn on one doubtful cipher sign (`scripts/open_places.py`). What it would take: a person who reads German Kurrent of about 1610 reading the ten places blind from the image (minutes for a specialist); or several hundred transcribed lines of this clerk's hand to train a reader that then passes the same exam (one place to look, not checked: Familienakten 2-2 in the same box, not yet opened).
- Letter 3, the word after "etliche" (cipher "txl") - blocker: illegible; the decipherer's word is doubtful (Herrn?, or a word beginning with Z) and the cipher as transcribed gives no German word; one blind reading of the signs gives t-k-l, "ser" (sehr), against three earlier readings of t-x-l. What it would take: the original (Haus-, Hof- und Staatsarchiv, Wien) or a larger scan of cipher line 4 than the 3723 x 4965 pixels the archive serves, to settle the middle sign (k gives "ser"), and a Kurrent reader for the decipherer's word under it.
- Letter 3, code 15 - blocker: open-codes; the decipherer gives a name read Malart, Malort, Malors or (18 Dec, blind) Malers; probably Ernst von Mollart (Molart), from two printed reports of 25 June and 7 July 1611 (Chroust, *Briefe und Akten* vol. 9, nos. 251 and 268, rechecked in the Internet Archive text on 18 Dec 2026) that tell of a fief in Savoy, or in Italy, given to him; no source ties code 15 to a name and the sums differ (70,000 gold scudi against 100,000 Gulden or crowns), so the identification is probable, not shown, and the word stays a hole. What it would take: a source that ties code 15 to a name (another letter of this writer with code 15 written out or deciphered, or a list of the code numbers), or at least the decipherer's name word read blind by a person as "Molart".

## Escalation
- [x] siblings: the three letters of the file are all here. Untried: the neighbouring file Familienakten 2-2 in the
  same box (Ferdinand at Regensburg, letters to the diet, credentials, letters to Archduchess Maria, 1608), not opened.
- [x] clear-pages: the decipherments of the time under each letter.
- [x] known-keys: the table is rebuilt from the decipherments; no key sheet is known.
- [x] print: Hurter vol. 6 prints letters 1-2; letter 3 not found (`sources.md`, searches of 28 Nov, 9, 10 and 11 Dec
  2026); Chroust's vol. 9 prints two reports that identify code 15 (probably Mollart) and Finale (11 Dec 2026).
- [n/a] key-rebuild: done from letter 1 and tested on letters 2-3.
- [x] retry: the open words are doubtful readings of the decipherment, not unread cipher; the key gives a near spelling at each. Four blind AI readings of the German (28 Nov to 18 Dec), and on 18 Dec an exam of readers (an open Kurrent handwriting model as downloaded and fine-tuned, and blind AI readers) on the same hand with known text: none qualifies (`verification/kurrent_exam_2026-12-18/`). A larger image does not exist at the archive.

## Open avenues
- Have a reader of German Kurrent of about 1610, not shown the decode, read letter 3's decipherment (image 11 of the
  archive record, fol. 5r, lines G01-G16) and settle the 10 doubtful words (G01 first word; G02 first two words; G04
  first word; G05 second word; G09 "er sähe gern"; G11 third word; G12 second and fifth words; G16 last word); each
  settled word is then read. Seven more put letter 3 at the bar (99 of 104).
- A reader trained on several hundred transcribed lines of this clerk's hand, put through the same frozen exam
  (`verification/kurrent_exam_2026-12-18/`) before it reads letter 3.
- The middle sign of cipher "txl" (letter 3, cipher line 4): k would give "ser" (sehr).
- Code 15: a blind reading of the decipherer's name word (image 11, fol. 5r) for "Molart" would firm up the
  identification from print (Chroust vol. 9, nos. 251 and 268).
- Look for letter 3 in the archival calendars (`sources.md`); Chroust's vols. 9 and 10 do not print it.

## Review (maintainer, round 33, 10 Dec 2026)
- Integrated from PR #1686 (Andrew Beling, with AI agents). `scripts/words.py` reproduces the counts (102/102, 154/154,
  87/104 by the key or the decipherment beside it; 72, 118 and 66 by the key alone). The three readings were read as
  German sentences and graded A, A and B (`reading_review` in the profile); letter 3's 17 holes are as listed above.
  The images were not re-checked: the archive information system host is not reachable from the review session.
- Outcome method kept: read from existing decipherment. Class read in part, written up under the open-avenues tier
  (343 of 360, 95.3%; letter 3 83.7%; key evidence: the frozen table against Hurter's print of letter 2).
- Lead 884 is closed as read (decipherments of the time under all three letters), with its date corrected to 1611; it
  does not go into the catalogue, since a lead is promoted only with verdict open. Not on DECODE: nothing queued.
