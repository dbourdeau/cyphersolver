# wessel1771: Teodor Wessel, cipher letter of 24 March 1771 (six articles), AP Łódź 39/592/0/1.4/142, catalogue 4981

Status: read in part, open avenues

30 December 2026: the Dresden letter of 13 May 1771 set from "decoded, not read" to read in part: the review read it as sentences (grade B), 176 of 201 words (87.6%).

Three letters and two short ones in one key. 1011 of 1139 words are read (88.8%): 997 by the signs alone, 14 by the clear text of the same two short letters. The lowest letter is at 79.0%. With the Dresden letter of 13 May 1771, in another key (176 of 201), it is 1187 of 1340 (88.6%). The key comes from the clear Polish beside the reply of 10 April 1771; two signs (bare r = p, D** = f) were added from the letter of 24 March itself, and x from unit 157.

| Letter | Words exact | Share | State |
|---|---|---|---|
| Wessel to Gomoliński, probably 1 March 1771 (unit 157) | 260 of 317 | 82.0% | read in part |
| Gomoliński to Wessel, 16 March 1771 (unit 157) | 467 of 485 | 96.3% | read |
| Wessel to Gomoliński, 24 March 1771 (unit 142, catalogue 4981) | 199 of 252 | 79.0% | read in part |
| Wessel to Gomoliński, headed 16 March 1771, article 1 (unit 157, scan 47 left) | 56 of 69 by the signs; 69 with the clear text | 81.2%; 100% | read |
| Gomoliński to Wessel, headed 27 March 1771 (unit 157, scan 47 right) | 15 of 16 by the signs; 16 with the clear copy | 93.8%; 100% | read |

The two letters of unit 157, scans 55 to 61, were added on 29 December 2026 and the two short letters of scan 47 on 30 December 2026 (issue #4992); see the last two sections. The next paragraphs are the notes of the letter of 24 March.

Contributor's summary: **read in part.** 199 of 252 words are certain (79.0 %; 195 before 29 Dec 2026, 173 before 23 Dec 2026); 47 are probable (a sign has to be corrected), 6 restored. The 95 % bar is not met. The key was learned from clear text written next to the cipher (key recovered based on adjacent plaintext).

**The transcriptions, the key, the decoding and the reading were made by AI agents (Claude Opus 5.5, Sonnet 5.5 and, on 23 Dec 2026, Opus 5.6) run by Brice Dudout. No person has checked them.** Contributed by Brice Dudout (L'Europe chiffrée), 9 Dec 2026.

## Source
Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, Teki Wessla, 39/592/0/1.4/142, scans 26-29, left column (catalogue 4981, described as "six geometric cipher articles of 24 March 1771"). The right column of the same scans is the reply of 10 April 1771, in which every cipher line has its clear Polish written next to it. No image is in this PR.

## System
Pigpen (Freemason-type) substitution: 13 shapes (box, four open boxes, four corners, four X shapes) with 0, 1 or 2 dots, one sign per letter, word division kept, no diacritics, no nulls seen. See `SPEC-GLYPHES.md` (transcription notation). Dots are the delicate part: the first transcription round counted at most one dot and mapped a and i to the same sign; it was redone with 0/1/2.

## Method
1. Key from the glossed right column (`crib-pairs/`, `scripts/build_key.py`): word pairs with as many signs as letters, majority vote. 24 signs (`prereg/key-frozen.tsv`).
2. Two independent transcription passes of the left column (24 March), per half; a third targeted pass on the 84 diverging places and on the signs r, D**, U**; arbitration by majority (`scripts/arbitre.py`, `transcriptions/`).
3. Reading by a model reader on the arbitrated decoding, strict rule: certain = the raw decoding gives the word (z/ż, s/ś, c/ć, o/ó, n/ń and nasals taken as equivalent); any sign correction makes it probable.
4. After the first reading three signs were added: bare r = p (25+ occurrences), D** = f, U** = h (removed on 29 Dec 2026, see the end). `key.tsv` is the key as used; `prereg/key-frozen.tsv` is the frozen one.

## Pre-registration and candour
`prereg/` holds PREREG.md, the frozen key and the first-round transcriptions, with DigiCert RFC 3161 tokens (`.tsr`), made before the reading. **Twenty lines of the first decoding were seen before the freeze** (the Polish was plain at once); the key was not changed after that. **No formal measure S was run**: there is no Polish lexicon offline and no 200 permuted-key controls were computed. The evidence is the reading itself: a key learned on the 10 April column gives Polish on the 24 March column.

## Result
`reading.md` (Polish, certain / {probable} / [restored] / ‹unresolved›), `translation.md` (English), `decryption.txt` (unedited decoding). The reply of 10 April confirms articles 1, 4, 5 and 6. The sense: insist at the Senate against the old opinion; console Dzierżanowski and have him write to Pułaski and Walewski; gather well-meaning people at Preszów with the Ordynat and the voivode's wife of Bełz; keep out of projects and decoys.

## Remaining gaps
- 47 probable words - blocker: workable; on most of them the two transcriptions agree and the sign itself is not the one the word needs (z for w or d, b for s): probably slips of the cipher clerk. A person's look at the scans (public, szukajwarchiwach.gov.pl) would tell a slip from a misread sign.
- 6 restored words (trzeba, trudnościami, powiedzieć, kłaniam, Proszę, pewny), each with a sign left undecided - blocker: workable; same check.
- The reply of 10 April (right column, with its own clear text) - blocker: workable; same key, not done here. (Corrected 30 Dec 2026: this line also named "the French letter on scans 35-37" and gave "same key" for it. That was wrong: the letter on scans 35-37 is the Dresden letter of 13 May 1771 and has another key; see "30 Dec 2026" below.)
- Letter of 1 March: 57 words where the signs give another letter, or with supplied or doubtful letters - blocker: workable; the contributor looked at 64 of these places again on 29 December 2026 and corrected four signs in the two letters; a second reader should look too (list in `reading_1771-03-01.md`).
- Letter of 16 March: 14 such words and 4 with supplied letters - blocker: workable; same check (list in `reading_1771-03-16.md`).
- The clear French postscript of the letter of 16 March (scans 61-62) - blocker: workable; not transcribed.
- Scan 47 (letters headed 16 and 27 March 1771): 14 words are given by the clear text and not by the signs - blocker: workable; a second reader should look at the signs of these words on the scan. The clear copy on scan 36 goes on with article 2, which is not transcribed.

## Escalation
- [x] siblings: the reply of 10 April on the same scans gave the key; the Piasecki letters of the file are another system.
- [x] clear-pages: the reply's clear Polish is a different letter's text, not a decipherment of 24 March. The clear draft of the letter itself (23 March 1771) is in unit 157, scans 44-46 (issue #4820).
- [n/a] known-keys: lasocki1771 (same archive series) uses numerical systems; no other pigpen key known.
- [x] print: Pułaski, *Teki Teodora Wessla* (1909), searched by the contributor of #4992 by keyword in its text layer, no reading found; Konopczyński not consulted.
- [x] key-rebuild: blind transcription of the whole column and a look at the scan at every disagreement, 23 Dec 2026 (model, not a person). A second AI transcription of the left column exists since 16 Dec 2026 (see "16 Dec 2026" below); it is not a check on the scan.
- [x] retry: blind fourth pass and recount on 23 Dec 2026, clear draft on 29 Dec 2026.

## Transcription doubts
- the signs of the words in braces in `reading_1771-03-01.md` and `reading_1771-03-16.md` - read: as the sense requires, counted as holes; checked: image (scan 55, left column, only), decode, transcription. On scan 55 an AI agent looked at eight of them (waadomosc, gnilosc, dli, rizy, ztamtąz, radziwi, cieszynozi, sprozidzili): the signs stand as transcribed, so these are slips of the writer. The others were not looked at.
- signs of the 47 probable words (listed in reading.md, raw decoding -> expected) - read: as the sense requires, counted as holes; checked: image, decode, transcription (blind fourth pass from the image, look at the scan at the disagreements, 23 Dec 2026); not checked
  on the image by a person.
- signs read "?" in the consensus transcription (10 before 29 Dec 2026, 6 now) - read: restored from the sense, counted as holes; checked: image (AI, 23 Dec 2026), decode,
  transcription; not checked on the image by a person.
- three signs outside the frozen key (bare r = p, D** = f, U** = h; the last one removed on 29 Dec 2026) were valued after the first reading - read: p, f, h; checked: image, decode (bare r: 42 occurrences in the column, 25+ of them read as p), transcription (all 42 bare in the blind pass too).

Key licence CC BY 4.0.

## 16 Dec 2026: a second transcription by Vincent Johansson (OrjanLax345), AI-made, not blind (issue #2536)

An independent submission of the same six articles reached the project as issue #2536 ("Solution: catalogue 4981 ... all 6 Pigpen articles, 1,356/1,356"), with the same system (3x3 pigpen with 0, 1 or 2 dots) and the key learned from the glossed 10 April column. It says "Published before: none found" and does not mention this folder, so it is **not a first solution**. Class and shares of this folder are **unchanged**; the submission is **not called read**. Made with an AI coding assistant (Antigravity / Gemini) under his direction; his scripts and token arrays are in his repository (OrjanLax345/computational-philology-cryptanalysis, `solve_wessel_4981_final.py`), not copied here (no licence file seen). He did not say whether he saw this folder's transcriptions.

What the PR review of #2536 found by mapping his token arrays into the notation of `SPEC-GLYPHES.md` and aligning them with `transcriptions/consensus_decrypt.txt` (a review's alignment, 17 Dec 2026, not stored in this folder and not re-run for this note):
- **Key.** His table equals `key.tsv` on 22 of 24 signs. Two differ: we value bare r (TL0) as p (added after the first reading, a hypothesis, 25+ occurrences) while he values TL1, r with one dot, as p; and we value U** as h (in "ch") where he values U2 as r (an inverted N2).
- **Transcription.** 1,354 of our glyphs against 1,327 of his; 1,049 align in sequence (77 %), in 208 blocks of difference. The largest single difference is **23 places where we have a bare r and he has r with one dot**. That bears directly on our open question (does bare r = p, or is it a dotted r that was missed?): a second reader sees a dot at those places. The other differences are small groups (6 L against L*, 6 O* against O**, 4 D against C, and so on).
- **His own measures.** "1,356 of 1,356, 100.0 % exact forward re-encryption" shows that his table was applied consistently to his own transcription, nothing more; "z = +34.05" for a 4-gram language model on a partly garbled decode is not a reading. His text still contains many non-words (e.g. in article 2 "zecm be się bormnz", "ziecynp"; "dozdizencye" where we have "diffidencye"), at about the level of our raw decode. By this project's bar it is *decoded*, with about the same share as ours; his claim of a complete reading of the six articles is not accepted. His English summaries of articles 1 to 6 match ours.
- **Credit.** A second transcription pass (independent in method, AI-made, not blind), credited as a verification; no change to `key.tsv`.

### Remaining gaps (second transcription)
- the 23 places (bare r or r with one dot) and the U** or U2 disagreement (h in "ch" or r) are not settled on the scan - blocker: workable; the scans are public on szukajwarchiwach.gov.pl (a blind human check at the 23 places and at the words with U**)
- his token arrays are not in this folder - blocker: workable (he was asked to send one line per line as a file)

## 23 Dec 2026: blind fourth transcription, 173 -> 195 of 252 words certain

Protocol written and hashed before the work (`prereg/PROTOCOL-2026-12-23.md`, SHA-256 bc99bff4...c217; local hash only, no time stamp token).

- **Blind pass.** A Claude Opus 5.6 agent transcribed the left column (75 lines, 1,354 signs) from enlargements, without the key, the reading or the earlier passes (`transcriptions/T3_blind.txt`, hashed before comparison). It equals the published consensus on 1,296 of 1,354 signs (95.7 %).
- **Disagreements.** The 56 places were looked at on the scan by a second Opus 5.6 reader, who knew the reading; a sign is kept when two of three voices agree, otherwise it becomes "?" (`transcriptions/arbitration-2026-12-23.tsv`). Two causes explain most of them: the writer often joins the two dots into a short dash (n** = r, O** = i, 7** = l, C** = ę read with one dot before), and the "4"-shaped sign is L and J written joined, with a stroke between them (hence `ktoremu`, `honorem`).
- **Count.** Same key (`key.tsv`), same rule, same 252 words: 25 words up, 3 down (trzeba, kłaniam, naród: one or two dots, undecided). 195/252 = 77.4 %.
- **Bare r or r with one dot** (open since #2536): the blind reader saw 42 bare r and no r with one dot in this column. In the right column the writer does dot the p. The two columns differ in this habit; no missed dot was found.
- **Key relearned from the right column alone** (`scripts/build_key_right_column.py`, 347 word pairs): it gives the same letter as `key.tsv` on 23 signs (l for ł counted as the same). It gives no value to bare r (one occurrence) or D** (none), no majority to J** (h 9 of 19, against u), and s, not h, to U** (4 of 4). So p, f and h in this column rest on the letter itself, not on the glossed column. The protocol said that a sign without a value there stays a hole: under that stricter rule the count is 154/252 (61.1 %; 139/252 = 55.2 % for the reading of 9 Dec). The headline count keeps the published key so that before and after compare.
- **U\*\*** (h or r, #2536): not settled by the right column, where it is s four times.
- **korczyńskiemi** (article 6): proposed by Jakub Frąckiewicz (issue #2693, 18 Dec 2026), from the two dots of the third sign, and checked on the scan by the maintainer. The blind pass agrees on that sign (it was made without knowledge of the issue). The credit for the word is theirs.

## 29 Dec 2026: the clear draft of the letter, 195 -> 199 of 252 words certain (issue #4820)

Krzysztof Atlasiewicz, with Claude (Opus 5.6), compared the letter with its clear draft: the same archive, 39/592/0/1.4/157, scans 44-46, headed "D. 23 Martii 1771.
Do JP. Gomolińskiego". Our sweep of 7 Dec 2026 had listed the unit; nobody had compared the text. The full draft, in the author's transcription (CC BY 4.0, licence given on 29 Dec 2026), is in `draft-1771-03-23.md`.
So a clear text of this letter exists in the archive. It was not used for the key or the first reading.

- **Addressee:** Gomoliński, from the heading of the draft. The signature "T. W. P. W. K." fits Teodor Wessel, Podskarbi Wielki Koronny.
- **By the author's count** the draft confirms 51 of the 57 words that were probable or restored. It is not a letter-for-letter text: it has other word forms in places (naydokładniey, powiedz, zgromadził), one article
  that was struck out (on Prince Radziwiłł), and draft articles 5 to 8 are articles 3 to 6 of the cipher.
- **Checked by the review on the public scans 26 to 29 (an AI agent that knew the reading):** in s26-g12 the signs c, i, e are struck through, so "w Senatu interesie"; "mu" (s27-g11), "naród" (s29-g02),
  m in "korczyńskiemi" (s29-g12) and i in "miał" (s29-g17) are as the author says. These four words now count as certain. The fourth sign of "ręce" (s27-g17) has no dot, so it is a c without its dot.
  "trzeba" (s26-g09) and "kłaniam" (s28-g14) stay open: the mark in the box can be one dot or two that touch.
- **Rule of the count:** a word that only the draft confirms stays a hole when a sign has to be corrected. The draft confirms the sense, not the signs.
- **U\*\* = h removed from the key.** The sign occurs once in this column (s29-g11), in "proiektami", where r is needed. This settles the U** question of issue #2536.
- **A missing verb:** "w których mocno [...] się będzie trzeba" (s28-g19 / s29-g01); the draft has "opierać" (to resist).
- **Scan 44 of unit 157** (the first of the three pages of the draft) was compared on 29 Dec 2026 by an AI agent that knew the text: heading, addressee, articles 1 and 2 and the start of the struck article 3 agree with the transcription.
- **trzeba, kłaniam:** the author now also leaves "trzeba" open; still reads one dot in "kłaniam". Both stay holes.
- **Not checked here:** scans 45 and 46 of unit 157, Konopczyński 1928 pp. 106-109 (the Korczyn act), and the author's corrections to four glosses of the reply (`crib-pairs/`).

## 30 Dec 2026: the letter from Dresden (scans 35-37) has another key

Letter of 13 May 1771, "w Dreznie", to "Monseigneur"; signature not read. Polish with French passages, not a French letter. Cipher on 15 lines of scan 35 and 9 of scan 36; scan 37 is all in clear. Files in `dresden-1771-05-13/`.

**The text was already readable:** every cipher line has its clear text, of the time, written under it. What is added is the key, the transcription of the signs (984: 615 on scan 35, 369 on scan 36) and a copy of the clear line. It is not a new reading. The counts of the letter of 24 March do not change.

- **Another key.** Same family of dotted pigpen signs, other values. Of the 24 signs that stand in both keys, only L = e and V = y have the same letter. (L** = x, added to the other key on 29 Dec 2026, is counted; here L** is b, and x is a sign of its own shape.) The key of 24 March (frozen file) gives 252 of 1,088 aligned places (0.232) over the whole passage.
- **Key** (`dresden-1771-05-13/key.tsv`): 25 values, learned on scan 35 by majority vote (101 word pairs). One more sign, A*, gives z, always where modern Polish has ż, so probably ż. One X-shaped sign is the letter x. J* = f and L* = q rest on few examples.
- **Test on scan 36, not used for the key:** 353 of 372 aligned places equal the clear line (0.949); the best of 200 keys with the same values shuffled gives 0.278. The bar, set before, was 0.85 and 0.30 above the best control. It was run once.
- **Two copies of the signs** by two agents agree on 979 of 984 places; the five others are `?` in the consensus.

### Word counts (201 cipher words, `words.tsv`)

| Count | Words | Share |
|---|---:|---:|
| Signs and clear line agree | 176 | 0.876 |
| Signs alone, consensus of the two copies, nothing corrected | 185 | 0.920 |
| Signs alone, with four signs settled on the image after the key was known | 189 | 0.940 |
| Signs and clear line agree, or the clear line gives a word the signs do not (#4889) | 188 | 0.935 |
| Given by the signs or by the clear line | 201 | 1.000 |

Under the answer in #4889 a word written over the cipher counts as read; here the clear text is under it. The 12 words that the signs do not give (three spoilt or unclassed signs, three undecided dot counts, six words where a clear sign gives another letter or a sign is missing) are all in the clear line, and both copies of that line agree on them. The last row also counts 13 words where signs and clear line write something different. We put the lowest count in `profile.json` and propose "decoded, not read" for this letter.

### Where the signs and the clear line differ

- The signs give the better word: `upewniaiąc` (clear line: upewnienie) and `obydway` (dbydway).
- Probably also `maią` (maias; one of our two copies of the clear line has maią), `instruit` (the clear line is blotted there) and `mieux` (mieu), whose last sign is a small X that only one of the two copies could name.
- Spelling only: onegdaiszym, byc, tesz, woisku. Abbreviation or ending: Wilensk:, ichm:. `iusz` depends on a doubtful last sign. `ons` (clear line: ont) is a slip in either form.

### Limits

- **Not blind.** The whole pages, clear line of scan 36 included, had been seen before the criterion was written, and also a strip on which the key of 24 March did not fit.
- The two copies were made by the same model on the same strips, so they can share errors. Remains of the clear line's ink were visible on the strips.
- The hashes (`*.hash.txt`) are local, with no outside time stamp, and were not published before the measurement. This is not a held-out test in the sense of the README rule of 27 Nov 2026.
- The two copies of the clear line differed at five places; these were settled on the image, with the signs in view, before the key was built.
- Read by AI agents (Claude Opus). No person has checked the signs, the clear line or the translation.
- The printed editions (Konopczyński, Pułaski) were not consulted. We cannot say that the letter was never published.
- Names are left as written (S., X. Jabło:, Castell:, Sarnack:, Belosielski, Dumurier).

### Earlier work

The project's sweep of 7 Dec 2026 (`research/sweep_2026-12-07_500_wessel/README.md`) had already listed this letter, with its date, place and scans, and noted that the clear text stands between the lines; the next sweep (8 Dec) warned against assuming that it has the alphabet of the other letters.

The letter of 24 March and the glossed reply of 10 April (this folder), its clear draft in unit 157 (Krzysztof Atlasiewicz, #4820) and his two further letters from unit 157 (#4992, in this folder since 29 Dec 2026), which use the key of 24 March and not this one.

### Remaining gaps (letter of 13 May)

- 25 words on which signs and clear line do not agree, or that need the clear line - blocker: workable; a person's look at the signs on scans 35 and 36.
- The clear passages (start of scan 35, scan 37) and the signature - blocker: not-attempted.

### Transcription doubts (letter of 13 May)

- J* or U* (s35_L12, first sign) - read: f (fortement); checked: image, decode, transcription; J* on the image.
- C** or C* (s36_L09, last sign) - read: ę (donoszę); checked: image, decode, transcription; C* on the image.
- X (s36_L08, sign 34) - read: x (mieux), marked in the reading; checked: image, decode, transcription; `?` kept in the consensus.
- D* or D** (s35_L05, sign 43) and C or C* (s35_L08, sign 41) - read: zadney, supçon, from the clear line; checked: image, decode, transcription; not settled, `?` kept.
- U* (s36_L02, last sign, doubted in both copies) - read: z (iusz), marked in the reading; checked: image, decode, transcription; not settled.
- two signs under a stain (s35_L04) - read: oz (supozycyą), from the clear line; checked: image, decode; not settled.

## 29 Dec 2026: two more letters in this key, unit 157, scans 55-62 (issue #4992)

Krzysztof Atlasiewicz, with an AI model, found and read two letters that stand side by side in 39/592/0/1.4/157. Files: `transcriptions/1771-03-01.txt`, `transcriptions/1771-03-16.txt`, `decryption_*.txt`, `reading_*.md`, `translation_*.md` with the same dates. Licence CC BY 4.0. `replay.py` applies the key to all three letters.

- **Key.** `key.tsv` as it was, plus one sign: L** = x, in *Xię*, *Xcia* and *explikacyą*.
- **Dates.** The left letter is headed 1 April 1771. Its author's reply on the right is dated 16 March and answers it point by point, so 1 March is meant. This is an inference.
- **Persons.** Wessel asks for assurance to *JP. Dzierżanowski*; Gomoliński answers that he has assured *JP. Gostyński*. So "Gostyński" is a cover name for Dzierżanowski. The same name stands in the reply of 10 April.
- **Count.** Made by the review with a script: a word counts only if the signs give it letter by letter. The contributor had corrected such words without a mark; they are now in braces. In six places the review follows the signs where the contributor's text had another form: *lubo* and *tym* (for "o czym"), *akcesa*, *czyniono*, *szczegulnie*, and *proiektu* (for "proiektu tu"). *Generalność* is written gnilosc, gnalnosc, gnalnoc or genosc, partly under a stroke; where the reading writes it out it counts as a hole.
- **Old clear letters.** An old hand wrote clear letters over about 60 lines of the right column and a few of the left. They are noted line by line in the transcription files. They come from the archive, not from the key.
- **Not blind.** The contributor had the old letters in view and knew the reading when transcribing. The only blind part is four lines of scan 47, right column (d02 to d05, 13 words), by the contributor's word: read with the published key before the clear copy on scan 36 was opened, and all 13 agree apart from spelling. The rest of scan 47 has old letters above the lines. The signs were written down later.
- **Checked by the review on the image:** the old letters on scan 57, right column, lines d01 to d18, stand there as noted, and they agree with the key. The other scans were not compared sign by sign. No person has checked the readings.
- **Outside support, by the contributor:** K. Pułaski, *Teki Teodora Wessla* (1909), pp. 300-301. The print was not opened here.
- **Second look at the signs (contributor, 29 Dec 2026):** four signs corrected in s58L-g03, s59L-g12, s59L-g13 and s55R-d14; in the other places the sign on the paper really is another one. In s59L-g09 the signs give *wszytko iey to*; the first text had left out *iey*. Still doubtful: the second n sign of *cartonyask* (s58L-g05), the blotted sign in s56L-g06 and the second sign of *te* (s59R-d01). The review did not compare these with the scans.

## 30 Dec 2026: the two short letters of scan 47 (issue #4992)

Reading and translation by Krzysztof Atlasiewicz, with an AI model (CC BY 4.0). Files: `reading_1771-03-16-wessel.md`, `reading_1771-03-27.md`, `translation_*.md` with the same dates; the signs and the key output are in `transcriptions/scan47.txt` and `decryption_scan47.txt`.

- **Clear text beside the cipher.** Old pencil letters stand over all 18 lines of the left column and over the first line of the right one. A clear copy of both letters is on scan 36 of the same unit. The copy is not word for word: it has *wmawiać* where the cipher has *wzmacniać*.
- **Count.** By the signs alone 56 of 69 words (left) and 15 of 16 (right). The other 14 words are given by the clear text of the same letter, and by the README rule on such text they count as read. The table in each reading says which text gives the word.
- **Evidence for the key.** Only lines d02 to d05 of the right column (13 words) were read before the clear copy was opened, by the contributor's word. The rest is not independent evidence.
- **Doubt.** *Zadufanym* (signs and clear copy) against *za ufanym* (pencil); its sense here is a guess.
- **Not checked by the review:** scans 36 and 47. No person has checked the reading.
