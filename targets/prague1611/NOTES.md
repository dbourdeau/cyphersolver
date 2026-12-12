# prague1611: three ciphered letters from Prague to Archduke Ferdinand, 1611 (lead 884)

Status: read in part, open avenues (letters 1 and 2 read from the decipherment of the time, which is also in print;
letter 3 read in part: 15 words of its unprinted decipherment are doubtful).

Haus-, Hof- und Staatsarchiv, Wien, Hausarchiv, Familienakten 2-3 (archive information system ID 3483953), fol. 1r,
3r, 5r; the archive dates the file "1608 (ca.)". Lead 884 (Austria sweep, vetting of 29 Oct 2026: letter 1 seen,
"partly_read"). Work of 28 Nov and 9 Dec 2026 by AI agents of ours (Claude Opus 5.5); details under "Who did what".
No person has checked it. Cold-checked on 10 Dec 2026 by an AI agent of ours that did none of that work.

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
  cipher words, letter 2 154 of 154, **letter 3 87 of 104 (0.837)**: overall 343 of 360 (0.953), read in part
  because letter 3 is under 95%. Letter 3's 17 holes: one word the decipherer may have written "Herrn", the person
  behind code 15, and 15 words where the key gives another word and the decipherment's word was read only by readers
  who had seen the decode (three blind readings of the German read otherwise; `reading/letter3_words_judged.tsv`,
  status gloss_probable). If those 15 are taken as the post-decode reading gives them, letter 3 is 102 of 104.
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
3. **Letter 3:** the Emperor's ministers do not advise reconciliation with the King, "malitia vel imprudentia in causa
   est"; the intrigues will not end because some do well out of them; a person (code 15, probably Ernst von Mollart)
   has obtained a fief in Savoy worth 70,000 gold scudi; the Landgrave of Leuchtenberg is to lay claim to Finale (the
   marquisate; earlier rendered "is finally to lay claim"); Leuchtenberg conducts everything
   alone, "wie man sagt", much without the Emperor's knowledge, and wants the Emperor to go into the Empire; the
   writer can hardly go on serving at court without falling into disgrace with the Emperor or with the whole House;
   the union of the other lands has been put off to the next diet.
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
word is still read three ways), and the count stays 87 of 104. Letter 3 itself was not found in vol. 9 or in vol. 10
(Chroust, *Der Ausgang der Regierung Rudolfs II. und die Anfänge des Kaisers Matthias*, 1906, 10 Oct 1611 to Dec 1612;
`briefeundactenz00altmgoog`), searched again on 11 Dec 2026 in the Internet Archive text for Mollart/Molart, Finale,
Savoy with Lehen, and Leuchtenberg with "allein".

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
  `validation.tsv`.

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
`docs/_validate.py` runs on the words the key gives (`validation.tsv`).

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

## Transcription doubts
- word after the struck "der" (letter 3, decipherment line 4; cipher line 4 "txl") - read: Herrn?, left open; checked: image, decode, transcription; a Kurrent H-like capital and "rn", read Herrn by the checking agent and both 28 Nov reviewers, not by the 9 Dec blind helper ("Grün?"); the key gives "scr", no German word.
- name for code 15 (letter 3, decipherment line 5; cipher line 4 "15") - read: Malart?, left open; checked: image, decode, transcription; read Malart (checking agent), Malort (28 Nov review), Malors (9 Dec blind helper); the cipher has the number 15, which the 28 Nov transcription took as "1?(r)s?(5)"; two printed reports of June-July 1611 (Chroust vol. 9, nos. 251 and 268) make Ernst von Mollart (Molart) the probable person, which fits Malart/Malort; the image was not re-read for this.
- verb after code 15 (letter 3, decipherment line 5; cipher "zass") - read: hott (the key), decipherer hatt or soll; checked: image, decode, transcription; the long first stroke fits long s or h; the key gives "hott", a dialect form of "hat", which the reading keeps.
- "ins" or "in das" (letter 3, decipherment line 10; cipher "fnct") - read: ins; checked: image, decode, transcription; the key gives "imxs" with two doubtful signs; the 28 Nov review read "ins".
- "an" or "bey" (letter 3, decipherment line 11; cipher "om") - read: an (the key); checked: image, decode, transcription; the 28 Nov review read "bey" in the decipherment.
- "wie man sagt" (letter 3, cipher line 6) - read: clear German, wie man sagt; checked: image, decode, transcription; current-hand letters unlike the cipher's italic signs, in the cipher's ink; the decipherer copies the phrase; the key output of the three words (zkft mkmm ialys) is meaningless; the 28 Nov transcribers and the 9 Dec blind helper wrote them as letter shapes.
- superscript over the triangle (letter 3, cipher line 5) - read: d'oro; checked: image, decode, transcription; 28 Nov "g?(9)oro", 9 Dec blind helper "9'ore".
- "hatt ein böss ansehen" (letter 1, decipherment line 1) - read: hat dass ansehen (the key); checked: image, decode, transcription; the decipherer's "ein böss" is legible; Hurter prints "hat ein Peß Anſehen" (OCR); the reading follows the cipher.
- "kein" (letter 3, decipherment line 4, first word; cipher "elfm") - read: kein?, doubtful (a hole); checked: image, decode, transcription; the key gives "krin"; the 28 Nov review and the 9 Dec reading, both after or alongside the decode, read "kein"; three blind readings read "bey", and the cold checker sees a dotted y with a descender ("beÿ"); the faint word after it ends "-ndt".
- 14 further words of letter 3's decipherment (Von, gemütlicher, versöhnung, darbey, in, gern, ins, solcher, zu dienen, es, einer, diesen, künftigen, differirt) - read: as the post-decode reading has them, doubtful (holes); checked: image, decode, transcription; three blind readings read otherwise at each (listed per word in `reading/letter3_words_judged.tsv`).
- 64 signs marked `?(x)` in the 28 Nov settled transcription (all letters) - read: the first reading, as `{?word}` in the readings; checked: image, decode, transcription; each was settled by the 28 Nov arbiter between two blind transcriptions (`transcriptions/raw/settlement_2026-11-28.tsv`), and the words that hold them are given by the decipherments.

## Remaining gaps
- Letter 3, 15 words of the decipherment (Von, gemütlicher, versöhnung, kein, darbey, in, gern, ins, solcher, zu dienen, es, einer, diesen, künftigen, differirt) - blocker: workable; the key gives a near spelling and readers who had seen the decode read these words in the German, but three blind readings read otherwise (for "kein" all three read "bey"); a reader of Kurrent working from the image alone could settle them.
- Letter 3, the word after "etliche" (cipher "txl") - blocker: illegible; the decipherer's word is doubtful (Herrn?) and the cipher gives no German word.
- Letter 3, code 15 - blocker: open-codes; the decipherer gives a name read Malart, Malort or Malors; probably Ernst von Mollart (Molart), from two printed reports of 25 June and 7 July 1611 (Chroust, *Briefe und Akten* vol. 9, nos. 251 and 268) that tell of a fief in Savoy given to him; an identification from print, so the word stays a hole.

## Escalation
- [x] siblings: the three letters of the file are all here. Untried: the neighbouring file Familienakten 2-2 in the
  same box (Ferdinand at Regensburg, letters to the diet, credentials, letters to Archduchess Maria, 1608), not opened.
- [x] clear-pages: the decipherments of the time under each letter.
- [x] known-keys: the table is rebuilt from the decipherments; no key sheet is known.
- [x] print: Hurter vol. 6 prints letters 1-2; letter 3 not found (`sources.md`, searches of 28 Nov, 9, 10 and 11 Dec
  2026); Chroust's vol. 9 prints two reports that identify code 15 (probably Mollart) and Finale (11 Dec 2026).
- [n/a] key-rebuild: done from letter 1 and tested on letters 2-3.
- [n/a] retry: the open words are doubtful readings of the decipherment, not unread cipher; the key gives a near spelling at each.

## Open avenues
- Have a reader of German Kurrent of about 1610, not shown the decode, read letter 3's decipherment (image 11 of the
  archive record, fol. 5r, lines G01-G16) and settle the 15 doubtful words; each settled word is then read.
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
