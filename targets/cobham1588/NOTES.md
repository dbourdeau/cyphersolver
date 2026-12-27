# Lord Cobham to Walsingham, May–June 1588 (BL Harley MS 287, DECODE R8490/R8492/R8495/R8496): key partly rebuilt, not read

Catalogue item: "Cobham (Belgia) to Walsingham, 4 ciphertexts" (DECODE R8490, R8492, R8495, R8496; rule-scored).
**22 Oct 2026, reading audit** (George Lasry's test: can a reader build coherent sentences and translate them?):
all four letters (R8490, R8492, R8495, R8496) are **decoded, not read**. READING.md gives isolated cipher words with
grades between ellipses; the clear English around them reads, the cipher passages do not, and no sentence of cipher
text can be built. Class read in part -> not read, method -> not solved; the 'about a third of the cipher words'
figure (0.35, never measured) is withdrawn as a reading figure. The partial key (signs.tsv) stands.

**22 Oct 2026, re-read** (REREAD_BRIEF, batch b13; `texts/R8490-R8496_reread_log.md`): the clear of ff. 80r-80v, 92r
and 96v transcribed as running text and every run re-checked on the 7,200 px images; partial readings with modern English
in `texts/<doc>_reading.md`, `_en.md`. f. 80r's "armada(s)" is **"treaties" / "treaty of [?Breda]"** (the third sign is
the 7-form e, not ∽ m; `texts/R8490_corrections.tsv`), so the hostages passage reads (*Touching hostages, yt ys honorable
for [7] to […] their surety to these termes, as usuall yn all treaties …*), as does the f. 80v run (*22 hath a desire to
retourne from theym*). The rest of the cipher still gives scattered words; the 21 Sept I-grade guesses are withdrawn. All
four letters stay **decoded, not read**. f. 97r is blank (no runs there).

Outcome: **read in part** (see READING.md; was "attempted, open" until the solver loops of 21 Sept). The cipher system has been identified and most of its alphabet has been rebuilt from
the decrypted sibling letters in the same volume. Only fragments of the four letters read with confidence.

## The documents

William Brooke, 10th Lord Cobham, was one of Elizabeth's commissioners at the Bourbourg peace talks with Parma's
deputies (spring–summer 1588). His letters to Walsingham are in clear English. Short passages and single words are
in cipher, set into the running text.

| DECODE | Harley 287 | date, place | pages with cipher | notes |
|---|---|---|---|---|
| R8490 | ff. 80–81 | Ostend, 5 May 1588 | f. 80r (about 12 cipher groups), f. 81 (2 lines) | "Julio Romeo, Cristophero Mondragon" and "Doctor Dale" in clear |
| R8492 | f. 88 | undated, 1588 | f. 88r: the densest cipher (about 14 lines) | "captain Montgomery ... of late gone into Scotland ... with 40 men of ..." |
| R8495 | ff. 92–93 | 27 May 1588 ("Belgia") | f. 92r, about 8 lines | news: the Armada still at Lisbon, Gonzaga, 200 mariners at Sluys |
| R8496 | ff. 96–97 | Bourbourg ("Binborow"), 9 June 1588 | ff. 96r–97r, scattered | |

Images: DECODE, fetched with the session cookie (see memory decode-access). They are BL images, not in the public
domain: kept in `tmp/cobham/` (git-ignored). Nothing from them is committed except derived text.

DECODE R8497 (Harley 287 f. 187, "The Cowler Cipher for Mr Bodley ... in the Low Countries", December 1590) is the
key record the catalogue pointed at. It is **Bodley's** cipher of 1590, a different alphabet, and does not
apply to these letters.

## Prior art

- CSP Foreign vol. 21 pt 4 (Jan–June 1588) calendars the Cobham letters in SP 77 (Flanders), for example 1 May,
  3 June, 6 June and 10 June. It does not calendar these Harley 287 letters. No printed decipherment was found.
- DECODE marks the sibling Cobham letters in the same volume as **Decrypted**: R8481 (f. 63, Mar 1587/8),
  R8488 (ff. 75–76, Ostend 9 Apr 1588), R8489 (ff. 78–79, Apr 1588), R8493 (f. 89). Their cipher passages carry
  a contemporary **interlinear decipherment**. They are the source of the key below.
- A second session (cypher-7e, folder `harley287`) is working the same system on R8477–R8487 (Ostend, March
  1587/8). Key notes were exchanged on 21 Sept 2026.

## The system

A **monoalphabetic substitution with homophones** in Greek-like letters, arbitrary signs and a few Latin letter
shapes. Nulls are dots, dashes and ".." marks, though ".." also stands for u/v. A few signs are **code signs**; a
square (◻) is one. Word division is mostly kept. It is the same system as the glossed March–April letters.

Key rebuilt from the glosses of f. 75 (R8488: "upon our arrival", "willing to harken", "by the clergy they made
means", "discours", "sent from", "their great desir of", "cardinal is coming", "the pope's legate", "the Duke of
Parma his bastard son") and f. 89 (R8493: "what may be", "further hoped for at their hands", "our abode in this
towne is so advantagious"). The sign names are descriptive:

| plain | signs |
|---|---|
| a | U / ∪ |
| b | + |
| c | 8 |
| d | ∞ |
| e | 7 |
| f | H |
| g | crossed X (Ж) |
| h | ϸ (loop on a long stem) |
| i | ⊥, X (undotted) |
| k | ω |
| l | ϕ (small loop), L, and ".." after a letter (cypher-7e) |
| m | ∝ (loop with tail) |
| n | ǂǂ (double-barred cross) |
| o | Z (z-shape), c, d |
| p | ϑ |
| r | V, γ |
| s, t | Λ (two near-identical forms; not separated) |
| u / v | "..", ":" |
| w | ẋ (dotted x) |
| y | γ |

Doubtful or missing: j, q, x, z. There are unidentified signs on f. 88 (K, υ, ρ, W) and unnamed code signs. Because
the s/t and r/y signs are shared, a letter-by-letter reading needs a clean sign-level transcription. This session
did not make one.

## What reads

Fragments only, grade M (probable) unless marked:

- f. 80r: "hoping them in the ◻ [code] …ances for what chaunces so ever" (the cipher word ends -ances); "it will
  not be … the ho-v-en [haven?] is …" (uncertain); "in all ΛVZΛTΛ in numbers, that at the ΛVZΛT …, which was
  the 20" — the word could not be resolved: ARMADA does not fit the key (V = r, Z = o).
- f. 92r: "imprisoned in …", "it is reported that they have … of letters" (ϕ7ΛΛ..⊥VΛ, l-e-t-t-[e]-r-s, H).
- f. 88r: the clear frame reads "There is captain Montgomery of late gone into Scotland" [cipher] "with 40 men of"
  [cipher] "which have promised the" [cipher] "15 of late there is" …. The cipher words contain signs not in the
  table.

## What would finish it

1. A sign-level transcription of the cipher passages on ff. 80r, 81, 88r, 92r and 96r–97r, from full-resolution
   crops (the images are 7200×10200 px, so each passage can be cut at about 4× reading size). Done: R8490 on 9 Nov 2026,
   R8492, R8495, R8496 on 13 Nov 2026 (Brice Dudout, `dudout/frozen/R849*_chiffre.tsv`).
2. Separate the two Λ forms (s/t) and the r/y signs from the glossed siblings, if they differ at all.
3. Merge with cypher-7e's `harley287` key for R8477–R8487.
4. Read the passages. The letters are in plain English and the context is known (Bourbourg talks, Armada news).

Status (21 Sept; superseded 22 Oct 2026, now decoded, not read): read in part.
- Cross-link: cypher-7e read R8482-R8487 (docs/harley287.html, targets/harley287/key.tsv); its key has narrow ∧ = s, wide ∧ = t.

## Second pass, 21 Sept 2026 (with the harley287 key)

Close crops (about 1.2× the full-resolution scan) of ff. 80r, 88r and 92r. Sign copies below are as seen; "?" is an
unidentified sign. The narrow and wide ∧ forms and the ϕ-family (l / p / h) cannot be told apart reliably at this
resolution, so the readings are from context and graded M or I.

f. 80r
- "and to our drag our forces ffrō c VIII8 f hoping them X ǂǂ ∧ϸ7 ◻ ϸ∪ǂǂ87∧ for what chaunces so ever you bestow
  (and that must be great) it will ǂǂc∧ -7 WLϕ∧· ∧ϸ7 ϸo··7ǂǂ ⊥∧ Xd+o:·87 ) and me[mo] c: other wind hath blown …"
  - "them in the ◻-pances": probably "expences" with ◻ standing for ex- (M). "it will not be … the haven(?) is …" (I).
- "yf honorable for 7/∧c∂ oo7ϸ… ∪ǂǂ∧ϕ… (a long run, unread)", "as usuall in all ∧VZ∧T∧ in numbers, that at the
  ∧VZ∧T c ǂǂ-V7oo which was the 20 and the ∧··- ⊥Ӿ8∧" (unread; ARMADA does not fit).

f. 88r
- "There is captain Montgomery of late gone into Scotland. 8⊥ϸ? ω c ǂǂ K ∪ ϕϕ ∧ ρ c V X ϸ with 40 men of ⊃8cǂǂ∪ have
  promised ∧ϸ7 [the] ϸo··Lǂǂ of V∪+ǂǂ ∩ϕd∧ yn X c·⊥V∪ ∧ϸ7V to 15: of late there is …" (unread beyond "the").
- next line: "… ∧7HLV∤∧ which have ⊃ẋV∧ ϕ7ǂǂ∧∤cǂǂ ϕcǂǂ∧ϸϕT …" (unread).

f. 92r (27 May), after "200 mariners of Hambourgh that were at Sluys are returned to Dunkerk"
- "⊥7ẋ⊥∧ ϕ⊥ẋϸϕ7ǂǂ and 8-ϕ⊥∪V ⊥cǂǂ ∩cǂǂ sent by …", "imprisoned in -V+o∓7∧. It is reported that they have 8ϸcVX
  …", "of ϕ7∧∧··⊥V∧ which …" = "of letters" (M).

Verdict of the second pass: not readable from the scans at sign level by this method. What would move it is a
human transcription at the BL (or the DECODE images at full zoom, glyph by glyph, with a sign inventory drawn
from the glossed ff. 75 and 89 first).

## Third pass, 21 Sept 2026: sign inventory by eye from the glossed leaves

At full scan resolution (7200 px wide) the signs are clear. About 60 glossed words on f. 75 (R8488), f. 79 (R8489,
16 April 1588, the richest) and f. 89 (R8493) were aligned sign by sign; the result is `signs.tsv`. What it settles:

- The families that looked alike separate cleanly: **p** = loop with its tail swept down-left (upon, popes, perswade,
  prelates, persons); **l** = circle crossed by a straight stem (arrival, legat, holding, stil); **h** = stem with a
  bowl to the right (the, harken, thought, hands); **m** = horizontal S with a loop (made, means, perform, coming,
  commission, him); **w** = dot and stroke (willing, newe, sworne, warres, wel).
- The system is **more homophonic, and more polyphonic, than any key so far allowed**: ∧ is s *and* t (and, on
  f. 80, probably a); γ is r *and* y; c is o and once a; ϕ is l and once t. That, not the image, is why the four
  May–June letters do not fall to substitution.
- **Code numbers** are glossed: 7 = her Majesty, 10 = the Lord Admiral, 15 = the Duke of Parma, 16 = the King of
  Spain.

New readings in the target letters (grade M unless stated):

- f. 80r: "as usuall in all **armadas** in numbers, that at the **armada** …, which was the 20" — ∧V∽∧ŧ∧ with
  ∽ = m (glossed) forces ARMADA if the wide ∧ is a and ŧ is d. "hoping them in the ◻**pances**" (ϑ = p, glossed):
  "expences" with ◻ an unglossed sign (M). A run with vertical word-dividers ends "… **to these termes**"
  (∧z | ∧ϸ7∧ | ∧cV∽7∧, with c = e) (M). Last lines: "… **22** is … in the **action** … that he promised
  **Q[ueen]**: … 27 to begin …" (codes 22, 27 unglossed).
- f. 88r: "15:" is **the Duke of Parma**. The opening cipher probably begins "**captain** …" (8⊥ϑ∧…ǂǂ) before a
  name, then "with 40 men of …, [who] have promised the …". The rest turns on signs no gloss shows (L, K).
- f. 92r: "**4** sent by ϑoc··Ӿϕc∧" — perhaps "Portugals" (I); "of **letters**" (M).

Verdict: the sign inventory is now fixed and published; the letters remain unread because several signs are
polyphonic and a few are unglossed. The next step is not more image work but a solver: treat each sign as a set of
possible letters (from `signs.tsv`), enumerate the readings of each cipher word against an English 1580s word list,
and let the clear context choose. That is mechanical and can be scripted from a sign-level transcription of the
runs, which the crops in this pass make possible.

## Fourth pass, 21 Sept 2026: candidate-set solver

`runs.txt` holds a sign-level transcription of 22 cipher runs (ff. 80, 88, 92) in an ASCII sign code. `solve.py` gives
each sign its set of letters from `signs.tsv`, enumerates each cipher word's readings, and scores them against
`wordfreq.tsv` (25,488 words from CSP Foreign vol. 21 pt 4, Jan–June 1588, 266,800 words, plus Gutenberg English
and the glossed plaintext). Elizabethan spelling is normalised (u/v, i/j/y, doubled letters, final e). A fuzzy pass
allows one wrong, extra or missing sign (two for words of 7+ signs). Output: `solve_out.txt`.

Words the solver confirms in context (exact match unless marked "near"):
- f. 80: "in **the** [◻] …", "it will **not be** … **the** …", "to **these** **terms**" (near), "all **armada(s)**",
  "at the **armada** (near: arms) **on** …", "in the **action** (near) that he promised Q[ueen]".
- f. 88: "**captain** (near, 2) …", "have promised **the** …", "in **years**(?) **there** to 15".
- f. 92: "of **letters** (near, 2)", "they have **charge** …", "**clear**" (near), "**legat**" (near).

The long runs (f. 80g, f. 88a second word, f. 88b–d, f. 92a–b, d) find no sensible word, even with two edits. That
points at the transcription of those runs, not the key: the next step is to re-read just those runs at full
resolution with the solver's near-candidates in view, correct `runs.txt`, and rerun. The solver makes that loop
quick.

## Solver loop 1 (f. 88 first), 21 Sept 2026

Re-read at 2x full resolution with the solver's candidates in view; corrections put into `runs.txt`, solver rerun.

- **haven** (H): f. 88 "have promised the ϸc··Lǂǂ" and f. 80 "the ϸc··7ǂǂ is" are the same word, h-a-u-e-n. It
  fixes two things: c stands for a here, and the L-shape (unglossed) is e.
- **forwarde** (H): f. 80, "Dunkergh: 22 is so **forwarde** in the **action** that he promised Q[ueen] to …". The
  first sign is the barred H (f), not n, and ·\ is w: H c V ·\ ∪ V d 7.
- f. 88 now reads: "There is captain Montgomery of late gone into Scotland. [captain(?) + name] with 40 men of …,
  [who] have promised **the haven** of V∪⊥ǂǂ (Rain/Rayne?) … yn … there to **15** [Parma]." CSP Foreign 1588 has
  the King of Spain sending **Semple** (the betrayer of Lier) to Scotland in May 1588; the cipher name after "captain"
  does not spell Semple, so it stays open.
- "an app(e)ring" (∪ǂǂ ∪ϑ7V⊥ǂǂӾ, 1 edit) on the next f. 88 line.
- `solve.py`: added the L sign (e), widened d to {o, d}, and a gazetteer of 1588 places and people.

Open after loop 1: the name after "captain", the word after "haven of", f. 88 lines 3–6, f. 92a–d.

## Clear-duplicate check, 21 Sept 2026
CSP Foreign vol. 21 pt 4 calendars Cobham letters of 1, 4, 9, 13, 24, 29 May and 3, 6, 10 June 1588 (SP 77), none dated 5 May, 27 May or 9 June: no clear duplicate of these Harley letters exists in print. 3 June: "Sent the cipher by Spritwold." Lead closed.

## Remaining gaps

- R8490 (ff. 80r-80v), decoded, not read: runs c∪ǂǂ8ϕ, WLϕΛ, Xd+c:·87, ∞7γǂǂcL and the 22/27 passage of ll. 31-34; codes 22, 27 and the square - blocker: no-key-material; W, the square, 22 and 27 are glossed in no sibling (R8481, R8488, R8489, R8493); the hostages passage and the f. 80v run now read (b13)
- R8492 (f. 88r), decoded, not read: 48 of 55 cipher words not sure after the 13 Nov 2026 pass (13 probable, 3 restored, 32 unresolved), among them the name after 'captain' and the words after 'haven of' - blocker: no-key-material; signs K, ɔ/Q, upsilon, rho glossed nowhere; polyphonic signs leave several readings with nothing to choose between them
- R8495 (f. 92r), decoded, not read: 31 of 38 cipher words not sure after the 13 Nov 2026 pass (5 probable, 5 restored, 21 unresolved) - blocker: no-key-material; same signs; solver finds no word with two edits
- R8496 (f. 96v), decoded, not read: 22 of 32 cipher words not sure after the 3 Dec 2026 recount (16 probable, 1 restored, 5 unresolved; 23 of 30 after the 13 Nov pass) - blocker: no-key-material; same signs; f. 97r is blank
- Sign labels and doubtful places left open by the addendum (PR #1140, 5 Dec 2026) - blocker: needs-physical-access; the closed rho (m by sense only, grade B) and the Gamma (e glossed on f. 89r, a in "France") each need one label across the four letters, and R8492 E14, E18a pos. 2, E24b, R8495 R07 and R14 stay undecidable by shape on the DECODE images
- R8492 clear text at ll. 3, 7, 8, 21: the 22 Oct and 13 Nov passes differ (texts/R8492_reading.md, last section) - blocker: needs-physical-access (DECODE full images need a login, refused on 14 Nov 2026)
- Clear text of f. 96r (R8496) and the bracketed secretary-hand words of ff. 80, 88, 92, 96v - blocker: not-attempted; outside the cipher, not transcribed on 22 Oct 2026

## Escalation

- [x] siblings: glossed R8481, R8488, R8489, R8493 aligned sign by sign (signs.tsv); cypher-7e's harley287 key for R8477-R8487 merged; R8497 checked (Bodley 1590, different alphabet)
- [x] clear-pages: CSP Foreign 21 pt 4 searched for clear duplicates of the 5 May, 27 May and 9 June letters: none (commit 95d37d2f)
- [x] known-keys: harley287 key and Bodley's R8497 key tried
- [x] print: CSP Foreign vol. 21 pt 4 (Jan-June 1588): Harley 287 letters not calendared, no printed decipherment
- [x] key-rebuild: candidate-set solver (solve.py, CSP 1588 word list) with solver loop 1: L = e, c = a, phi = p added
- [x] retry (13 Nov 2026, PR #550): every cipher word of R8492, R8495, R8496 transcribed sign by sign in two passes, hashed, decoded with the frozen f. 78r key (Brice Dudout)
- [x] retry (22 Oct 2026, b13): every run of ff. 80, 88, 92, 96v re-read on the 7,200 px images at 0.5-1.0x with the clear text transcribed round it; f. 80 relabelled (treaties, hostages, surety); f. 97r is blank, so nothing to add to runs.txt; partial readings in texts/

## Contribution, 9 Nov 2026 (Brice Dudout, with Claude): held-out test of the key, codes 22, 26, 27 and the square

See `dudout/README.md` (text only, no image). An alphabet learnt only on the glossed cipher words of f. 78r (DECODE
R8489) was tested once on every glossed cipher word of f. 78v (349 letters): character agreement 0.917 against at best
0.284 for 200 shuffled keys (criterion fixed in advance: 0.85 and best + 0.30), with the errors all on the shared signs
(caret s/t, gamma r/y) and d = o. Declared deviation: the f. 78v crops showed the glosses while the held-out cipher was
transcribed (key already frozen). The f. 78r gloss names three codes: **22 = Sir James Croft** ("Sr J: Croftes"),
**27 = Dr Valentine Dale** and **26 = Dr John Rogers** ("D: Dale and D: Rogers revoked"), and the square = "ye States".
In R8490: "[22: Sir James Croft] is so forwarde yn the action that he promised Q[ueen] to send to [...] [27: Dr Dale] to
begyn the openning of the [...]" (f. 80r) and "[22: Sir James Croft] hath a desire to retourne from theym" (f. 80v). The
class is unchanged: R8490 is still decoded, not read.

Second pass, 9 Nov 2026 (Brice Dudout, with Claude): every cipher word of R8490 ff. 80r-80v transcribed and hashed before decoding, then decoded with the frozen f. 78r key and a declared derived key: 35/43 cipher words read by sense (81%; 21 sure, 14 probable, 8 unresolved), 41/49 with the codes, below the 95% rule. New: Croft promised the Queen "to send to Bruges [27: Dr Dale]"; "yt will not be kept"; "treat of Breda"; "subiect". See `dudout/reading_R8490.md`.

Third pass, 13 Nov 2026 (Brice Dudout, with Claude): the three remaining letters, every cipher word re-read on the DECODE images. Each passage of ff. 88r (R8492), 92r (R8495) and 96v (R8496) was transcribed sign by sign in two blind passes, arbitrated on the image and hashed before decoding (protocol frozen beforehand, `dudout/frozen/PREREG-B-R8492-R8495-R8496.md`), then decoded with the frozen f. 78r key plus declared derived values. Cipher words read by sense: R8492 20/55 (36%), R8495 12/38 (32%), R8496 18/30 (60%), all far below the 95% rule; the class is unchanged (decoded, not read). New words: R8492 "account", "a great [pension]", "the town … to 15 by means of our abode", "soldiers", "intelligence", "in France", "Winter would send money to their wives"; R8495 "inprisoned at Bridges (Bruges)" twice, "Ionson", "[leftenant]", "[preist]", agreeing on "ancient of Newport"; R8496 "treater", "written into England", "captan", and a weak "the Earle of [Westmorland]". Codes: no code in R8495 or R8496; in R8492 only 15 (Parma, glossed) and a dotted .V. (f. 88r l. 6) seen once, so no value could be proposed and measured on a second occurrence. Four clear-text points differ from texts/R8492_reading.md (ll. 3, 7, 8, 21) and are listed in the worksheets. See `dudout/reading_R8492.md`, `reading_R8495.md`, `reading_R8496.md`.

**14 Nov 2026, verification and integration of PR #550.** All SHA-256 sums in `dudout/frozen/` match their files
(the order of events rests on the contributor's record: no outside timestamp). `decode_cle_gelee.py` re-run on the three
transcriptions and an own decoder written from `cle_R8489_f78r.tsv` + `cle_R8490_derivee.tsv` give the same raw decode
on every passage (they differ only in how an isolated dot is shown). Counted strictly (sure words only; probable,
restored and unresolved words are holes): R8492 7/55 = 13%, R8495 7/38 = 18%, R8496 7/30 = 23%; with R8490's 21/43 the
four letters stand at 42/166 = 25%. The contributor's figures count the probable words too: 36%, 32%, 60% (85/166 =
51% with R8490). The class is unchanged: decoded, not read. The DECODE full images were refused without a login (the
file server returns an "insufficient permissions" placeholder; the thumbnail is 200 px), so the transcriptions and the
four clear-text differences of R8492 (ll. 3, 7, 8, 21) were not checked on the image; they are listed with a decision
each in `texts/R8492_reading.md` (l. 3 no change; ll. 7, 8, 21 open). The new readings that agree with ours (the
haven, Italians, Antonio, divers, number of; R8495 Bruges, ancient of Newport; R8496 France, servant, priest) are not
fully independent: the PREREG declares that NOTES.md and runs.txt were seen before transcription.

## Addendum, 24 Nov 2026 (Prabal Gupta, issue #921): glossed witnesses, transcription diff table, mechanical decode, strict sure-word counts and statistical checks

See `prabal_addendum/README.md` (text and scripts only; no image; all files in `dudout/frozen/` remain unchanged and all prior credits to Brice Dudout and Daniel Bourdeau stay intact). The five sign-label questions of issue #921 were answered by Brice Dudout on 2 Dec 2026 (see the section of 3 Dec 2026 below); the figures of this section are the author's as of 24 Nov 2026 and are superseded where the section "Review of PR #1140, 5 Dec 2026" says so:

- **Glossed witnesses (`prabal_addendum/glossed_witnesses.tsv`)**: word-by-word alignments verified directly on the 7,200 px scans of `DECODE R8488` (`f. 75r`) and `DECODE R8493` (`f. 89r`). On `f. 89r`, right-angled `Gamma` (`T`) stands directly under `e` five times (`entend`, `proceed`, `Pretend`, `be`, `heer`), extending Brice Dudout's grade B/C `T/Gamma = e` values in `R8492`/`R8495`/`R8496` to `R8490` `C06`/`C07` (`tretes`, `trete`). Both `f. 75r` and `f. 89r` confirm `Y (gamma) = r,y` (35/35 on `f. 78r-v`) alongside `M (propto / upright hooked-stem rho) = m` (co-occurring in `from`, `performe`, `may`, `my`, and adjacent `them`/`they`), and `L (phi) = {l,p}` (`play`, `place`, `hoped`, `upon`, `proceed`, `Pretend`, `hope`; `L = p` already in `dudout/frozen/cle_R8490_derivee.tsv`, `R8495_cle_derivee.tsv`, and `targets/harley287/key.tsv`). At the foot of `R8496` `f. 96v` (lower-left postscript under Cobham's signature, line 4), the clear secretary hand reads `"w^t hym comyth one roper"`, corroborating `C03` `V c L 7 V = Roper`.
- **Key and explicit diff table (`prabal_addendum/key.tsv`, `transcription_diffs.tsv`, `rows_R849*.tsv`)**: `Y (gamma) = r,y` is kept, `M` keeps its own label for `m`, and `K` and `.V.` stay open. All 36 differences from `dudout/frozen/R849*_chiffre.tsv` are tabulated and mechanically verified (`scripts/decode.py`), explicitly explaining why Brice Dudout's untouched rows gave `promisismebd` (`R8492 E18c` genuinely shows `M 7 + O` = `mebd` on the scan, not `made`, kept as a hole) and `acbward` (`R8495 R02a` `v 8 B W v V O` vs 3-sign scan re-reading `7 D W v V O`, kept as a hole). Earlier scan-unsupported readings (`R8492 E09a` "be two", `R8496 C05` "treason") are withdrawn.
- **Mechanical decodes and strict sure-word counts (`decode_dudout_frozen.txt`, `decode_scan_checked.txt`, `word_audit.tsv`, `reading.md`, `scripts/count_sure_words.py`)**: unedited key output is kept separate from the strict reading, where every departure, polyphonic `L` (`[l]`/`[p]`) choice, hesitation, query, or dual reading is marked as a hole. Mechanically verified sure cipher words across Brice Dudout's exact 166 slots (`43 + 55 + 38 + 30`, replacing the earlier non-strict 142/166 figure):
  - Untouched `dudout/frozen/` rows + `prabal_addendum/key.tsv` (`Y = r/y` kept): **57/166 (34.3%)** without `L` polyphony (`R8490` 26/43, `R8492` 12/55, `R8495` 11/38, `R8496` 8/30); **64/166 (38.6%)** with `L = l/p` firm (`27/43`, `12/55`, `13/38`, `12/30`), up from 42/166 (25.3%).
  - Scan-checked rows (`rows_R849*.tsv`): **69/166 (41.6%)** ultra-strict (`L = [l]/[p]` counted as hole: `26/43`, `16/55`, `16/38`, `11/30`); **88/166 (53.0%)** with `L = l/p` firm (`27/43`, `20/55`, `23/38`, `18/30`).
- **Reproducible statistical validation (`prabal_addendum/check.md`, `scripts/test_a_dudout_frozen.py`, `scripts/test_b_scan_checked.py`)**: using committed `lang/lexicons/en.json.gz` and `lang/lm.py` (unspaced early-modern English order-5 LM; original frozen `branicki-1757` key commit `b647718bcd3a8b373ccdddecad6a2e6afee02811`, `2026-11-23T22:19:06-05:00`, SHA-256 `01de18106b3c8b1e1897bbebd0f54b3c68b65637c29f68c87f15d57cf0c75d6a`), Test A on untouched `dudout/frozen/` rows scores `-3.2109` (`+0.2564` gain over baseline `-3.4673`, `Z = +5.53` vs 1,000 alphabet permutations, `Z = +19.32` vs 200 ciphertext shuffles); Test B on scan-checked rows scores `-2.9025` (`Z = +6.46` vs 1,000 alphabet permutations, `Z = +20.92` vs 200 shuffles).
- **Class unchanged**: all four letters stay **decoded, not read**.

## 3 Dec 2026: Brice Dudout's follow-up to PR #1140 (PR #1210)

Prabal Gupta's PR #1140 (an addendum beside `dudout/frozen/`, not merged) lists 36 places where his scan-checked rows
differ from Brice Dudout's frozen transcriptions. Brice checked each on the images (`dudout/adjudication_PR1140_en.md`;
French reference hashed, `dudout/frozen/ADDENDUM-ARBITRAGE-PR1140.md`): 6 for his rows, 12 for Prabal's, 18 undecided.
A blind shape plate he answered on 2 Dec (3/3 controls; `dudout/plate_0212_en.md`) keeps his `{7|I}` at R8492 E18a pos. 2,
leaves E14, E24b, R07 and R14 undecidable by shape, and makes *Ihon* and *Ladi* in R8496 sure. A second plate passed 1 of
2 controls and was not applied. The frozen files of 9 and 13 Nov are unchanged.

R8496 recount (`dudout/reading_R8496.md`): with Γ = e the run C06 divides as *for / the / Ladi / ‹…›* (30 to 32 words, no
sign changed); the clear postscript "w^t hym comyth one roper" makes *Roper* sure. Sure words: **10 of 32 = 31%** (before:
7 of 30 = 23% on 13 Nov; 8 of 32 before the plate); 26 of 32 = 81% by sense (10 sure, 16 probable, 1 restored, 5
unresolved). The document stays decoded, not read. An independent reading by Fable (Anthropic API) gives R8495 R07 as
{letters} (probable; R8495 13/38 by sense, sure unchanged at 7/38). The unedited decode of R8496 was re-made in maintainer
review (`dudout/R8496_decodage_cle_gelee.txt`).

## Review of PR #1140, 5 Dec 2026 (maintainer review, round 12)

Prabal Gupta's addendum (`prabal_addendum/`, 24 Nov 2026) is integrated as his own contribution beside `dudout/frozen/`
(unchanged). It reached us before Brice Dudout's adjudication of its 36 differences (PR #1210, `dudout/adjudication_PR1140_en.md`),
and the comments of 2 and 3 Dec 2026 on the PR asked for five changes that the author has not made. What we did ourselves:
- `prabal_addendum/REVIEW-2026-12-05.md` lists what the adjudication changes in the addendum. The files of 24 Nov stay as
  the author wrote them, with that file as the reader's guide.
- Counts re-made without the author: `prabal_addendum/scripts/count_after_review.py` and `review_overlay.tsv` take 19 words out of
  the sure class (3 on both tracks, 16 on the scan-checked track). Sure cipher words over the 166 slots: untouched frozen rows
  **54** without L (author 57), **61** with L = l/p (64); scan-checked rows **58** ultra-strict (69), **69** with L = l/p (88).
  Class unchanged: decoded, not read. The slots are Brice's of 13 Nov (R8496 30 words, 32 since the recount of 3 Dec).
- Test B rerun on the rows with Brice's frozen reading restored at the six "ours" places and E18a pos. 2 back to {7|I}
  (`prabal_addendum/adjudicated/`, `scripts/test_b2_adjudicated.py`): -3.0175 per character against -2.9025, Z = +6.26 against
  1,000 alphabet permutations (was +6.46). Test A is unchanged (-3.2109, Z = +5.53).
- Not accepted: "tretes"/"trete" (R8490 C06/C07) as sure on the glossed Gamma (the sign there is a centred T, Dudout grade B);
  "ther" (C05d) as sure on the closed rho read r.
Left to the author, as asked on the PR: regenerate `rows_R849*.tsv`, `decode_scan_checked.txt`, `word_audit.tsv`, `reading.md`
and `key.tsv` with the closed rho under its own label (m, grade B), one label for Gamma (value e/a), Brice's reading restored
at the six places and the 18 undecided places marked doubtful.

## Agreement of Andrew Sabo's whole reading with the key (issue #4201, 27 Dec 2026)

The contributor's script (standard-library Python, in the issue; code MIT, tables CC BY 4.0) was run here and gives the figures of the post. The signs come from the transcribed rows, not from the scan.

- Letters of the contributor's reading that have a value of the table: R8492 187 of 189, R8495 196 of 205, R8490 (four words) 23 of 24.
- R8495 with only the values known from the other letters: 184 of 205 (0.898); the best of 2,000 shuffled tables 0.346. For the words not in Dudout's reading: 130 of 149 (0.872) against 0.336.
- The table allows two or more letters for twelve signs, and the words were chosen with the table in view. So the figures show that the key carries over from the other letters. They do not show that each word is right.

## Proposals of 26 Dec 2026 (Andrew Sabo, with Claude, issue #4201), not counted

From the transcribed rows only; nobody opened the images for this. We checked each against the rows and `prabal_addendum/key.tsv`.
The values allow all of them, and no count or class changes until someone compares the signs on the scan (DECODE login).

| place | signs | proposed | for and against |
|---|---|---|---|
| R8495 R09a, after "on Monday last" | `7 A h R A` | *shot* | A h R A = s-h-o-t. The 7 (= e) before it stays unexplained: "to be" would need more signs |
| R8495 R11, last word | `L V 7 + n T` or `L V 7 I n T` | *preise* (praise) | uses the last sign as Γ = e, where *preist* needs a t. Against it: "to thee preise" has no "of" after it; *preist* is spelled `L V 7 X A A` in R8496 (C04c) |
| R8492 E19b, after "entised" | `c A 8 R A` | *a Scot* | c = a is firm but rare (usually o). The clear goes on "whoo have", a plural |
| R8492 E09b-c | `I A Q L I U N A` / `A Q V u I N G` | *Italians sarving* (serving) | with the word break one sign later, every sign is used; *starving* takes both A |
| R8492 E18, last word | `M 7 + O` | *meid* (made) | needs + read as I; as written the row gives *mebd* |

