# lotti1485: Luigi Lotti, Rome, to Lorenzo de' Medici, 31 July 1485 (catalogue 2558)

Status: read in part; confirmed by the writer's clear repeat (no. 12). Letter (MAP LII no. 11, 12 lines) and the slip filed with it ("12 bis", 4 lines). Key replay: 142 words of the reading in the cipher passages, 126 as the key gives them (88.7 %), 10 with marked letters, 6 unread; 7 open code signs not counted. (Until 28 Dec 2026: 127 of 143; *facciate* was then counted as two words around an open sign.)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## What it is

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza LII, no. 11: a letter from Rome dated "Die ultimo Julii 1485", signed "Loisius", with clear phrases between runs of sign cipher, and a small slip filed after it (numbered 12 bis) that begins "obsignatis litteris" (written after the letter was sealed). The sender is Luigi di Andrea Lotti, once Lorenzo's private secretary, then his informant at the Medici bank in Rome (Morandini, Inventario III p. 11; PR #1576 by Andrew Beling; research/sweep_2026-11-13_b169_backfill/LOTTI_1485.md).

What it says: "the usual friend" in Rome warns Lorenzo to guard the passes of Romagna; someone must pass "not with [X] and [Y]"; the exiles have been told that they will be let in before "their feast", peaceably; a fleet attack is feared around Livorno, Elba and Porto Ercole; through the friend one can learn from "that greater one" who knows everything, who says he was "cheated by us" ("et a dir vero lui ha ragione"). The slip adds that news has come, that it must be provided for very quickly, and to take the best care of Pisa as well.

Context: July 1485 is the Barons' War (Innocent VIII against Ferrante of Naples, with Florence and Milan on Naples' side). Lotti's clear repeat of this letter (no. 12, below) shows that the exiles are those of Siena and that "their feast" is the August feast of Siena. Who the duke and "quello magiore" are is not settled here.

## The system and the key

A sign substitution of invented signs, with two or three signs for some letters (a: ⊥ ÷ =; e: % T and q with a plain tail; i: n-shape, ·|·, dots over a bar; o: 3 and q with a crossed tail), double-letter signs (∞ ss, φ ll, ∃ bb), a sign for et, and single signs for persons (code). No word division; the writer leaves gaps between runs of cipher and clear text.

The key comes from the sister letter no. 13 (22 August 1485), which carries a contemporary decipherment written under its cipher lines. The Gemini agent built the table from those glosses; Claude checked it against no. 11 and the slip and added four signs found here: ∃ = bb (debbe, gabbato; the no. 13 gloss gives "debbe" over the same sign), □ = rr (celerrime, torre; r until 28 Dec 2026), a line with two dots below = v (trovato, nuove), and the difference between the plain-tail q (e) and the crossed-tail q (o).

At 1272 px the signs r (ξ) and q (5) look alike. Where the image shows 5 and the word needs r (passare l.3, Hercole l.9), the transcription keeps Q and the reading marks [r].

control.py: with the key, 501 of 625 cipher letters fall in Italian or Latin words of 4+ letters (repository lexicons); 2000 keys with the same values shuffled among the signs: mean 145, maximum 307, none as high.

## The writer's clear repeat (no. 12)

The next letter in the filza, no. 12 (Rome, 3 August 1485), is Lotti's own clear repeat of this cipher letter: "... scripsi ad V. M.tia per la via delle poste, in cifra; voglo replicare ...". It was found after this folder was first submitted; the cipher had been read without it. Its passages agree with the reading in nine places (parallel_no12.md): the Romagna passes, the leader of the passage whose name is not known, "a quo omnia intelligit", the little tumult, Livorno and Porto Ercole, the guard at Pisa, and the poor man who would have come. It adds Siena and "la festa d'agosto", the Meloria, and probably that the fleet is the Genoese. It gives no values for the code signs, so the holes stay. Only the passages read with confidence are used. A full transcription of no. 12 is not made: it is further work on a clear letter, not a gap in the cipher reading, so it is not listed under Remaining gaps (where a `workable` blocker would claim the open-avenues tier; review round 18, PR #2738).

## The same key in five letters to Niccolò Michelozzi (issue #4782, 28 Dec 2026)

Tarruck Wheeler, with Claude, found that this key opens five letters of 1484 and 1485 from Rome to Niccolò Michelozzi (Florence, BNCF, Ginori Conti 29.83, cc. 22r, 23r, 24r, 26r, 29r; catalogue 11371), and that their writer is Luigi Lotti. Cc. 23r and 24r are signed "Tuus Loisius Andree Lott..", seen in the review. The review ran the key over the first cipher line of c. 29r and got *l'amico dice che per buono respecto*, as the note of the time above it says. These notes give two values used here: R with a tail = cc (*uccella*, c. 24r) and the square = rr (*torre*, c. 29r). The letter of 10 November 1486 (c. 33r) has another key and its own folder, `targets/lotti1486`.

On 29 December 2026 the contributor posted a copy of the signs. It is in `michelozzi/`: transcription.txt (558 signs, with the notes of the time), key_added.tsv (12 signs that no. 11 does not have), decode.py, decryption.txt, words.tsv, reading.md and translation.md. The notes between the lines are a decipherment of the time, so these five letters were read then; the new part is the writer, the match with this key and the copy.

| Leaf | Date as written | Words | As the key gives them | Completed by the note above | Open |
|---|---|---:|---:|---:|---:|
| c. 22r, postscript | February 1484 | 7 | 4 | 2 | 1 |
| c. 23r | 5 March 1484 | 14 | 9 | 4 | 1 |
| c. 24r | 5 March 1484 | 32 | 28 | 1 | 3 |
| c. 26r | 28 April 1485 | 22 | 21 | 1 | 0 |
| c. 29r | 23 August 1485 | 37 | 33 | 3 | 1 |
| all | | 112 | 95 | 11 | 6 |

So 106 of 112 cipher words are read (94.6%). "Completed" means that a short form, a slip or an unsure sign is settled by the note of the time over the word (*semer* for semper, *nris* for nostris, theta for cardinale). The count of 126 of 142 at the head of these notes is for the letter to Lorenzo and its slip only.

Test (`python targets/lotti1485/michelozzi/decode.py --test`): with key.tsv unchanged, the output matches the notes at 0.902; the best of 1,000 keys with shuffled values has 0.298. The review compared two lines of c. 26r (lines 18 and 22, 27 signs) with the library's image and found no difference. The other lines were not compared sign by sign.

The contributor thinks that the letters dated February and March 1484 are of 1485, because the Florentine year began on 25 March, and gives reasons from the letters. The dates here are as written.

## Human image check

William L. L. Williams V answered 34 questions on enlarged crops in four rounds on 18 Dec 2026 (sign counts, shapes, plain or crossed tails, joined or separate strokes). He had seen the draft readings, so this is an image check, not an independent transcription. One question (doc. 13, "Card"/"Ascanio") named the words looked for and counts as confirmation only. His answers changed the reading in eight places: v sign (trovato), decto (l.5 end), Elba (l.9), the l.3 sign SA (not f), the l.4 sign OO (one sign), nuove (slip), essere (slip), and the withdrawal of a supposed link between C1 and a sign on no. 13.

## Transcription doubts

- d11 l.1, sign in "tro?ato" - read: V (line with two dots below); checked: image, decode, transcription; W. Williams: two dots below a straight line, not above.
- d11 l.3, "passa?e" - read: Q (5-shape), reading [r]; checked: image, decode, transcription; 5 and ξ alike at this size; kept as seen, marked.
- d11 l.3, sign after "debbe p" - read: SA, no value; checked: image, decode, transcription; W. Williams: two crossbars, no hook, clearly different from the f of festum (l.6).
- d11 l.4, first group - read: SS A2 A3 OO; checked: image, decode, transcription; W. Williams: the circle with a dash each side is one sign; he counted 5 signs before the slash where this transcription has 4.
- d11 l.5, "?xulibus" - read: O2 X U L DOT B V S L; checked: image, decode, transcription; the first q's tail and the dotted sign before s not checked by a second reader; reading [e]xulibus marked, final L unread.
- d11 l.5 end - read: S A3 R A2 L O1 R O2 D E3 C T O2 (sara loro decto); checked: image, decode, transcription; W. Williams copied signs 7-11 (dash-right circle, plain q, 4, circle with a cross, crossed q).
- d11 l.6 "qun" - read: Q U N; checked: image, decode, transcription; reading "qu[i] [no]n" supplies letters (marked).
- d11 l.7 "intromi?entur" - read: F; checked: image, decode, transcription; reading [tt] marked; not compared with the f of festum by a second reader.
- d11 l.7, sign after "poco d" - read: OD (3 with dots), no value; checked: image, decode, transcription.
- d11 l.8, sign after "li" - read: QD, no value; checked: image, decode, transcription; W. Williams: plain q with a dash joined on the right, not a crossed q.
- d11 l.8 "fierot" - read: R O2; checked: image, decode, transcription; reading fier[e]t marked.
- d11 l.9, after "Livorno" - read: L E3 L B A1 (l'Elba); checked: image, decode, transcription; W. Williams: dashes joined to the circles, plus sign separate, first q crossed and second plain.
- d11 l.12, first sign - read: Q; checked: image, decode, transcription; 5 or ξ undecided at this size (W. Williams could not tell); unread in the reading.
- slip l.1, "essere venute nuove" - read: E3 ... E3 ... O2 V E1; checked: image, decode, transcription; W. Williams: both q-shapes in essere/venute plain, the q in nuove crossed, then the line with dots below.
- slip l.1, after "nuove" - read: SS M I1 R L E1 C1 C2 I2 R A1 N E3 M A2 R A1; checked: image, decode, transcription; W. Williams: the group is cipher signs, not the clear word "come"; unread.
- slip l.2, sign in "fa?iate" - read: RX (R with a tail) = cc, facciate; checked: image, decode, transcription; W. Williams: one sign; the value comes from *uccella* on Ginori Conti 29.83 c. 24r (below).
- slip l.2, plain and crossed q in "ideo", "celerrime", "providendum" - read: O2, E3, E3; checked: image, decode, transcription; tails not checked one by one by a second reader.
- slip l.3 clear words after "non vi scordi" - read: not transcribed; checked: image, decode, transcription; clear text, so the decode does not apply; W. Williams confirms "non vi scordi"; the next words are not legible at this size.

## Second reading, and a proposal for lines 4-5 (issue #3958, 25 Dec 2026)

Jeff Grimes, with Perplexity (GPT-6.3 Astra), read the letter and the slip a second time. By the contributor's account the first key came from the signs of the letter alone and was finished before PR #2738. The review compared the two texts line by line: they agree in all the main passages. This text reads *exulibus* in line 5 and *fieret* in line 8 without a mark.

For lines 4-5 the proposal is *nomen ducis transit[u]ri ignorat*, "he does not know the name of the leader who is to cross". It supposes a faint *u* at the end of line 4. The grammar is right, and Lotti's clear repeat says the same: *chi sia dux in questo passare non lo ho potuto intendere*. The archive's site did not answer on 26 Dec 2026, so the review has not seen the *u*. The reading and the counts are unchanged.

## Remaining gaps

- C1 and C2 (two code signs, letter l.3 and slip l.1) - blocker: no-key-material; single signs for persons; no gloss on no. 13 covers them; the Medici key lists for 1485 were not found.
- Signs SA, OO, OD, QD (one occurrence each) - blocker: too-short; one occurrence each and no gloss.
- d11 l.11 end and l.12 first sign; slip l.1 after "nuove"; slip l.2 "te" and "bere" - blocker: illegible; not resolved at 1272 px, the largest image served; a sharper image of the leaves would settle them.
- The sense of l.4-5 ("nomen ducis transit-ri ignorat") - blocker: open-codes; the letters are read but the sentence depends on the unread signs around it.
- The clear words on slip l.3 - blocker: illegible; small hand at 1272 px.

- Michelozzi letters: two signs before *del* on c. 22r (N1, N2) - blocker: too-short; one occurrence each, and the note over them is hard to read (andegauense?).
- Michelozzi letters: the cardinal on c. 23r l.7 (theta, no note), *premio* with the o after it, and *ci* on c. 24r, *foce* on c. 29r - blocker: illegible; the signs give premo, o, co and fobe, and the notes do not settle them.

## Escalation

- [x] siblings: no. 13 (22 Aug 1485) gives the key through its contemporary gloss; no. 12 (3 Aug 1485) is the writer's clear repeat of this letter (parallel_no12.md).
- [x] clear-pages: the clear phrases of no. 11 frame every cipher run and agree with the reading.
- [x] known-keys: the no. 13 gloss table; the Siena no. 11 family (targets/siena11, mediceo1483) has different signs.
- [x] print: Morandini III p. 11 (sender); Arrighi, DBI (cited, not opened); no edition of the letter found (PRIOR_ART.md).
- [x] key-rebuild: four signs added from no. 11 and the slip (bb, r, v, plain/crossed q).
- [x] retry: four rounds of image checks on the doubtful signs; the rest needs a sharper image.

## Checks

- `python3 targets/lotti1485/decode.py` (writes decryption.txt); `python3 docs/_replay.py lotti1485 --check`
- `python3 targets/lotti1485/control.py` (about 2 s)
- `python targets/lotti1485/michelozzi/decode.py --test`

## Who

William L. L. Williams V (williamsv) directed the work and checked the images. The Gemini agent (Google) built the key from the no. 13 gloss and made a first decryption. Anthropic Claude Opus 5.5 transcribed no. 11 and the slip by shape, added four signs, read and translated, ran the control and wrote this folder. Sender: Andrew Beling (PR #1576). Tarruck Wheeler, with Claude (Anthropic), found the key in the letters to Michelozzi and copied and read them (issue #4782, CC BY 4.0); no person has checked those signs.
