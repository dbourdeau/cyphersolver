# orleans1706: Philippe d'Orléans, Grenoble, 30 October 1706 (Archives départementales de l'Isère, 1 J 1300): numbers transcribed, period clear text transcribed, alignment test, partial key (not validated)

Status: read from existing decipherment (the clear text of the time written between the lines); key partial, not validated. The numbers (two blind model readers, consensus) and the clear text written between the lines by the period hand are transcribed. One alignment test was run on four held-out lines. Its initial criterion was not reached; a corrected criterion, declared before the run, was reached (see "The criterion was corrected" below). A hand alignment across the line breaks was made afterwards (post hoc, not validated). No decipherment by this project is claimed: the letter carries its own clear text and is read from it (117 of the 119 words of the clear text of the time (L1-L16) are made out without doubt, 98.3%; about 111 before the new look of 30 Dec 2026). The two numbers of L17 have no clear text.

30 December 2026: the text set to read: 117 of the 119 words of the clear text of the time are made out (98.3%). The class stays already solved, and the key stays partial.

## Source and credit

Archives départementales de l'Isère (AD Isère), shelfmark **1 J 1300**: one sheet, recto written, verso blank (the ink of the recto shows through). French. Dated at the head "a Grenoble le 30e Octobre 1706", signed "Philippe d'Orleans"; no addressee named. Two later pencil notes by other hands ("475 / Tulh?" top left, "le Regent" bottom right) and a pencil note on the verso.

Found by Brice Dudout (L'Europe chiffrée) on 24 November 2026 in the archive's inventory of series 1 J, which describes the letter as in cipher; the archive made the images at the contributor's request (received 21 December 2026). No lead row was filed before this folder.

**No image is in this repository, and none may be added.** The images were obtained privately for study; publication has not been requested from the archive. The shelfmark is given instead. Credit for the images: Archives départementales de l'Isère. The conditions attached to the reproductions are not recorded in these files.

## What the document is

The whole letter is in cipher: 17 lines of numbers (1 to 3 digits, 5 to 492, written with colons), and a line of clear text written above each line of numbers by the same hand and at the same size (16 lines of clear text; the 17th line, two numbers before the signature, has none). The clear text is therefore a decipherment of the time, line by line, not a clear passage of the letter. Nothing links words to numbers: no stroke, dot or brace. Whether the clear text is a third party's decipherment or the writer's own draft cannot be told from the sheet.

The clear text, in the period spelling (`epoch_clear.txt`; a spelling-normalised French copy and an English translation are in `clear_modernized_fr.txt` and `translation_en.txt`, both prepared by model agents and not reviewed by a historian): the king has resolved not to bring the army back into Italy until next spring and writes that he has informed the addressee of his intentions; the writer hopes the addressee will choose the course best suited to keeping some important places until the next campaign; he is in the deepest distress at being unable to act now, since even with the formidable army the king promises for May he cannot hope then to do what was done now; he pities the addressee, who deserves pity; nothing could be added to his zeal for the service of the two crowns and for the addressee in particular. The addressee is not identified here.

## The system (what the transcription shows)

Numbers only, no letters, no signs over the numbers, no clear words mixed in. 118 distinct numbers in 230 positions. Numbers repeat heavily (417 nine times, 222 six times, 418, 29 and 263 five times each). About one number per syllable of the clear text (the first line, "le roy a prit la resolution de ne", has 14 numbers). The alignment test below and the partial key suggest a repertoire of short segments (letters, syllables, short words) with several numbers for the same segment. That is an inference from the alignment, not a validated description of the cipher; `system.types` is therefore "undetermined" in `profile.json`.

## Transcription

Two model readers each transcribed the numbers from the images without seeing the other's work (`readers/`). The consensus (`transcription.txt`, identical to `alignment/frozen/consensus-strict.txt`) keeps every number on which the two agree (212 numbers) and marks every disagreement or shared doubt in brackets (14 disagreements, 3 shared doubts). The doubtful numbers have had one reading by the contributor (next section but one); no person has checked the others against the images, apart from the seven control items of that reading. The clear text was transcribed separately by another model reader, working independently of the two number readers.

## Transcription doubts

Each entry: line and position in the consensus, what the two readers wrote (A / B). All stay unresolved: read by the two model readers and once by the contributor (see below). In the alignment they count as jokers (a joker takes one to four letters, teaches nothing, and is not predicted).

- L2 #10 - A {403|409}, B 409; unresolved.
- L2 #13 - A 269, B 260; unresolved.
- L3 #5 - A {123|128}, B 123; unresolved.
- L6 #6 - A {365|366}, B {365|305}; unresolved.
- L8 #6 - A 168, B {108|168}; unresolved.
- L8 #11-12 - A "475 269", B "175 263"; two numbers, both readers disagree on both; counted as two jokers.
- L9 #8 - A {297|287}, B 2{3|9}7; unresolved.
- L10 #3 - A {289|283}, B {283|289}; unresolved.
- L10 #11 - both {314|914}; 914 is out of the range of the other numbers (a 3 with an open top can look like a 9 in this hand).
- L11 #2 - A {423|428}, B 423; unresolved.
- L11 #4 - both {283|289}; unresolved.
- L11 #5 - A 461, B {401|461}; unresolved.
- L13 #3 - A {223|228}, B 228; unresolved.
- L14 #11 - A {137|187}, B 187; unresolved.
- L15 #1 - A 165, B 155; unresolved.
- L15 #13 - A 38, B 5?8; unresolved.
- L15 #14 - both {336|936}; same open-3 confusion as L10 #11.
- Clear text: three doubtful letters, in L3 (initial letter of "prochain", overwritten), L4 (end of line, torn edge) and L10 ("l?ve", overwritten); in the alignment each is a wildcard letter that any predicted letter matches and that is never learned.
- Not marked in the consensus but noted by the readers: the open "3" of this hand versus 8 and 9; 5/3 in L4; 8 in "187" (L3, L7, L13); "269" versus "260" at the end of L2, L8 and L10 (read 269 by A); "26" underlined at the start of L5 (and above it, in the clear text), read as a repeated number, not as text.

## New look at the doubtful words of the clear text (30 Dec 2026)

A model agent (Claude Opus 5.6) looked again at the doubtful words on the image, enlarged, with the earlier transcription, the hand alignment and the sense in view, so this is not a blind reading. No person has checked it. The review of PR #2996 put the doubtful words at about 8 and named the end of the torn line, *ne promes* and *lavoit fait presentement*; it gave no word-by-word list.

| Place | Before | Now | What the image shows | Counted |
|---|---|---|---|---|
| L3 | *?rochaén* | *prochaén* | only the first letter is overwritten; the rest is clear | read |
| L4, end | *d?u?* | *du* | a looped d and a u at the torn edge; L5 goes on with the underlined 26, so "sa lettre du 26" | read |
| L10 | *ne* | *me* | *me promes*; the number below is 48, which is also under *me* in L3 | read |
| L10 | *promes* | *promes* | clear | read |
| L10 | *l?ve* | *[u?ne?]* | written over another word; probably *une* | hole |
| L12, end | *lavoit* | *[?]aurois* | the first letter can be j or l; the sense asks for *jaurois* | hole |
| L13 | *fait presentement* | the same | both words are clear | read |

**117 of 119 (0.983), 2 holes.** The 119 are the words as written line by line, with the date 26 and the two halves of *camp- | ag-ne* each as one. This measures how well the decipherment of the time is made out. By the key alone there is no count: the key is not validated. If *me*, *du* and *prochaén* were also held doubtful, it would be 114 of 119 (0.958).

Lines 3, 4, 10 and 12 of `epoch_clear.txt` and the French and English versions are corrected. The frozen clear text, the alignment test and its result, and both keys are unchanged; the test used the old readings.

## One reading by the contributor (doubtful numbers)

On 22 December 2026 the contributor read 24 framed numbers on a sheet of image strips: the 17 doubtful places above (18 numbers) and 7 control items, numbers on which both model readers agree. The contributor answered "no" to having seen the expected reading. The 7 control items were all read as expected. This is one reading by the contributor and an indication only: `transcription.txt`, the frozen inputs and the measurement are unchanged. Answers and comparison: `readers/contributor_reading.tsv`.

L2 #10 403; L2 #13 263 (neither model reader's number); L3 #5 123; L6 #6 365; L8 #6 168; L8 #11-12 175 263; L9 #8 237; L10 #3 283; L10 #11 314; L11 #2 423; L11 #4 283; L11 #5 461; L13 #3 228; L14 #11 137; L15 #1 155; L15 #13 58; L15 #14 336.

Set against the hand alignment below: at eight places the number read has the value it has elsewhere at undoubted places (L2 #10, L2 #13, L3 #5, L8 #6, the 263 of L8 #12, L10 #11, L15 #1, L15 #13). At one it does not: L14 #11, read 137, stands where "in" is needed, which is 187 in L3, L7 and L13. The two 283 (L10 #3, L11 #4) agree only with each other, and the other six have nothing to be compared with. The alignment was made with this reading in view, so the two do not confirm each other blindly.

## The alignment test (one run, four held-out lines)

Method: each number is given one segment of 1 to 4 letters of the line's clear text, the same number always the same segment; the segments are found by an iterative dynamic-programming alignment, learned on L1-L12 and tested on the held-out L13-L16 (59 numbers, 5 of them jokers). M is the share of correct letters among the letters predicted by the learned lexicon; C the share of the 59 numbers that the lexicon covers. The score is optimistic by design (a wrongly sized prediction does not shift the others). Controls: 200 lexicons with the same segments shuffled among the same numbers, and 50 full re-learnings on clear text shifted by one line.

Results (`alignment/RESULT.md`, `alignment/sortie/mesure.json`): C = 33/59 = 0.56; M = 28/64 = 0.44. Shuffled lexicons: max 0.197, mean 0.087. Shifted-line relearnings: max 0.183, mean 0.101. None of the 250 controls reaches 0.44.

### The criterion was corrected and declared

This is what happened, in order, and the order matters:

1. The project owner set the initial criterion before the work: M >= 0.85, M at least 0.30 above the best control, C >= 0.40 ("level 0").
2. A sub-test was run on L1-L12 only (4-fold cross-validation, grid over two smoothing parameters, 100 shuffled controls per fold). Best setting: pooled M 0.36 (74 of 156 numbers covered), best shuffled control 0.145. No setting came near 0.85, because more than half of the numbers occur only once or twice. The initial criterion was judged unreachable with these data.
3. A corrected criterion ("level 1": M >= 0.35, M at least 0.15 above the best of the 250 controls, C >= 0.40) was written into the protocol (`alignment/PREREG.md`) and hashed, then the measurement was run once. The initial criterion is kept in the protocol as "level 0", reported, expected not to be reached.
4. Run: 2026-12-21, start 11:46:03 UTC, end 11:47:15 UTC, exit code 0.

Consequences to keep in mind: level 0 was **not reached** (M 0.44 against 0.85; margin +0.24 against +0.30). Level 1 was reached (0.44 >= 0.35; 0.44 >= 0.197 + 0.15 = 0.347; C 0.56 >= 0.40). The corrected thresholds were set just under the values the sub-test had produced on the training lines, so reaching level 1 on unseen lines means the sub-test performance held; it was not an ambitious preset goal. The corrected thresholds were chosen after seeing the sub-test numbers, though before any look at L13-L16. The held-out lines were counted (numbers, jokers, letters per line) before the run and loaded by no tuning script. **No freeze was posted to the registry (issue #1023) before the run**: the order of events rests on the local log and on file times, which cannot be verified from outside; the pull request is the only public timestamp.

### What the test does and does not say

The method ties each line of numbers to the clear text written above that line and does not let a word run over the line break. The clear text does run over: "afflic | tion" (L8-L9), "formi | dable" (L10-L11) and "pouvoi | t" (L14-L15) are split between two lines of numbers. The initial criterion that was not reached, and the many ambiguous values of `key.tsv`, therefore speak about the method, not about whether the key can be recovered. The measurement stays as recorded.

## Hand alignment across the line breaks (`hand_alignment/`, `key_hand.tsv`): post hoc, not validated

Made on 22 December 2026 by a model agent (Claude Opus 5.6), at the maintainers' suggestion, from the consensus numbers and the period clear text, with the line breaks ignored. `hand_alignment/ALIGNMENT.txt` gives a segment to each number in order; `hand_alignment/check.py` checks that the numbers are those of `transcription.txt`, in the same order, prints the text they spell and writes `key_hand.tsv`.

- 215 of the 230 places get a segment. The 18 doubtful numbers are left out of the table.
- 44 numbers occur twice or more among the undoubted places; 36 keep one segment at every place: 417 = a (9 places), 222 = ne (6), 418 = s, 29 = la and 263 = e, 62 = r (4), 394 = nt (4), 5 = par, 58 = le, 48 = me. The other 8 (80, 168, 177, 190, 211, 255, 376, 452) have one segment where they are placed and one place left open; none has two competing segments.
- Not placed: 376 in L1 (elsewhere "Mr"), 255 and 469 in L5, 190, 81 and 244 in L8 ("places importantes"), 41, 225 (L12), 378, 452, 228 (L13), 168 and 80 in L14, and the two numbers of L17, which have no clear text. In L12-L14 the numbers may not follow the clear text word for word ("que lavoit | fait", "et vous merite").
- Words split by the line end come out whole: 177.350.389 = li.c.tion, 185.269.481.423 = for.mi.da.ble (423 read as in one of the two readings).
- 26 at the start of L5 is written as "26" in the clear text too; after "sa lettre du" (L4) it is probably the date of the king's letter, in plain figures.

Limits: the segments were chosen to fit a known text, so a number seen once proves nothing, and the cut between neighbouring segments is sometimes free. These are counts of a table, not a score: no threshold, no control and no held-out line. Nothing here changes the recorded result.

## The partial key of the automatic test (`key.tsv`): partial key, not validated

Post hoc, not measured: the same method on L1-L16, segments deduced from the alignment of each line, no pairs number-by-number. 117 numbers get a segment; 43 of them occur at least twice; **13 are stable** (aligned to one segment at every one of at least two occurrences, no competing segment): 5 = par (3 occurrences), 20 = de (2), 29 = la (5), 58 = le (3), 64 = et (4), 74 = pr (2), 211 = er (3), 233 = fair (2), 292 = en (2), 296 = quel (2), 375 = nt (2), 416 = es (2), 429 = uous (3). 74 numbers are fragile (one occurrence) and 30 are ambiguous (two competing segments). The key was inferred from the same lines it describes, so nothing in it was tested on held-out text. Segments are in normalised spelling (v for u, i for j, no accents). A segment is a hypothesis about the alignment, not a reading.

## What this folder does not claim

- No decipherment or solution by this project, and no reading with the key. The sense of the letter is the period decipherer's.
- No validation of the key: no pair is given by number, and the clear text is of the same hand as the numbers, so it is unknown whether it follows the cipher's own table.
- M is not an accuracy of reading; it is an optimistic alignment score on 64 letters (per line 0.26 to 0.67).
- Apart from the contributor's one reading of 24 places, the numbers are not checked by a person against the images.

## Remaining gaps

- 14 disagreements and 3 shared doubts in the numbers (one reading by the contributor, an indication only), and two doubtful words in the clear text, L10 and L12 (blocker: workable: a person with the images, or a published edition).
- The 15 places without a value in the hand alignment (blocker: workable) and the values seen once (blocker: too-short).
- Other letters in the same cipher, to confirm the key (blocker: no-key-material).
- The addressee and any copy or decipherment kept elsewhere (the war-ministry correspondence of October-December 1706 at the Service historique de la Défense was not opened) (blocker: not-attempted).

## Prior work

Searched on 21 Dec 2026 in `catalogue.json`, `research/leads.json`, `unsolved.htm`, `targets/`, `docs/` and the open pull requests (main at 3c1f9e85387; 50 open pull requests): no entry for 1 J 1300, no entry for a letter of Philippe d'Orléans from Grenoble or Italy in 1706, no French key of 1706 for this cipher. **DECODE** (public record list, de-crypt.org, quick search, 22 Dec 2026): no record for "1J1300", "Isère", "Isere", "Grenoble" or "Chamillart"; "Orléans" returns Gaston d'Orléans (1644, R2775), one letter of 1668-69 and New Orleans items; "Turin" returns 19 records, none of 1706 from this writer; "1706" returns 140 records, read in the list only: Italian, Hungarian, Polish, English and Dutch collections, none from Philippe d'Orléans or from a French general in Italy. The search was checked with a nonsense word (no record).

**Cryptiana** (S. Tomokiyo, 22 Dec 2026): the blog search has no post for "Orleans 1706"; the text of the articles on Louis XIV's ciphers (`louisxiv0`, `louisxiv`, `louisxiv2`, `louisxiv_villars`, `louisxiv_chaulnes`, `bazeries3`, `catinat1691`, `frenchnumerical`), of `gualterio`, `puisieulx`, `savoy`, `savoy2` and `unsolved` was searched for Philippe d'Orléans, Duke of Orleans, Regent, Chamillart, La Feuillade, Grenoble and 1706. The Duke of Orleans found there is Gaston (1644) or, in `gualterio`, the Regent in passing; this letter and its cipher are not mentioned. Text search only: the key tables shown there were not compared with the values proposed here.

Web searches found no study of this cipher and no key. Not checked: the Service historique de la Défense volume of October-December 1706.

## Files

`transcription.txt` (consensus of the two readers), `epoch_clear.txt` (period clear text, line by line), `clear_modernized_fr.txt`, `translation_en.txt`, `key.tsv` (partial key of the automatic test, not validated), `key_hand.tsv` and `hand_alignment/` (hand alignment, post hoc, not validated), `readers/` (each reader's numbers, disagreements, the contributor's one reading, notes), `alignment/` (protocol, hashes, frozen inputs, scripts, raw outputs, replay, results, log, provenance of every file), `scripts/consensus_nombres.py` (consensus of the two readers).

## Tools

Model agents (Claude, Anthropic) for the transcriptions, the alignment and the write-up; a person obtained the images and chose the target. No model API calls from the scripts: they are Python standard library only.

## Maintainer's note, 22 Dec 2026: who the letter may be addressed to

Added while the page was written; for Brice Dudout to check. Vault and Pelet, *Mémoires militaires relatifs à la succession d'Espagne sous Louis XIV*, vol. VI (1845; archive.org bub_gb_aUPpJrix4s8C, read in the machine-made text only), pp. 341-343, prints Louis XIV's letter to the prince de Vaudémont of 26 October 1706. On pp. 340-341 the King sends the Duke of Orléans a copy, and p. 343 says the Duke had the King's letter on the 30th, the date of this one. The same pages say that Vaudémont was still holding out in Lombardy, that he was to expect no help for now, that an army would return to Piedmont later ("au mois de mai", p. 340), and that the Duke keenly regretted giving up the march (pp. 336-344 read). That fits "il vous a informé ... par sa lettre" and the "26" that opens the next line. So Vaudémont is the likely addressee; this is an inference (the comte de Médavy also commanded in Lombardy). This letter itself was not found in the volume. The French and English versions in this folder were made by AI models and have not been reviewed by a person.

HCPortal AI Decipherment Register, local copy searched on 22 Dec 2026 while the page was written: no record of this material.
