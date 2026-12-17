# wessel1771: Teodor Wessel, cipher letter of 24 March 1771 (six articles), AP Łódź 39/592/0/1.4/142, catalogue 4981

Status: in progress (read in part, under the write-up bar: 68.7 % of words certain, below the 80 % of the "open avenues" tier; maintainer review round 32, 9 Dec 2026).

Contributor's summary: **read in part.** 173 of 252 words are certain (68.7 %); 68 are probable (one lost or extra dot, or a mirrored sign), 10 restored, 1 unresolved. The 95 % bar is not met. The key was learned from clear text written next to the cipher (key recovered based on adjacent plaintext).

**The transcriptions, the key, the decoding and the reading were made by AI agents (Claude Opus 5.5 and Sonnet 5.5) run by Brice Dudout. No person has checked them.** Contributed by Brice Dudout (L'Europe chiffrée), 9 Dec 2026.

## Source
Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, Teki Wessla, 39/592/0/1.4/142, scans 26-29, left column (catalogue 4981, described as "six geometric cipher articles of 24 March 1771"). The right column of the same scans is the reply of 10 April 1771, in which every cipher line has its clear Polish written next to it. No image is in this PR.

## System
Pigpen (Freemason-type) substitution: 13 shapes (box, four open boxes, four corners, four X shapes) with 0, 1 or 2 dots, one sign per letter, word division kept, no diacritics, no nulls seen. See `SPEC-GLYPHES.md` (transcription notation). Dots are the delicate part: the first transcription round counted at most one dot and mapped a and i to the same sign; it was redone with 0/1/2.

## Method
1. Key from the glossed right column (`crib-pairs/`, `scripts/build_key.py`): word pairs with as many signs as letters, majority vote. 24 signs (`prereg/key-frozen.tsv`).
2. Two independent transcription passes of the left column (24 March), per half; a third targeted pass on the 84 diverging places and on the signs r, D**, U**; arbitration by majority (`scripts/arbitre.py`, `transcriptions/`).
3. Reading by a model reader on the arbitrated decoding, strict rule: certain = the raw decoding gives the word (z/ż, s/ś, c/ć, o/ó, n/ń and nasals taken as equivalent); any sign correction makes it probable.
4. After the first reading three signs were added: bare r = p (25+ occurrences), D** = f, U** = h (in "ch"). `key.tsv` is the key as used; `prereg/key-frozen.tsv` is the frozen one.

## Pre-registration and candour
`prereg/` holds PREREG.md, the frozen key and the first-round transcriptions, with DigiCert RFC 3161 tokens (`.tsr`), made before the reading. **Twenty lines of the first decoding were seen before the freeze** (the Polish was plain at once); the key was not changed after that. **No formal measure S was run**: there is no Polish lexicon offline and no 200 permuted-key controls were computed. The evidence is the reading itself: a key learned on the 10 April column gives Polish on the 24 March column.

## Result
`reading.md` (Polish, certain / {probable} / [restored] / ‹unresolved›), `translation.md` (English), `decryption.txt` (unedited decoding). The reply of 10 April confirms articles 1, 4, 5 and 6. The sense: insist at the Senate against the old opinion; console Dzierżanowski and have him write to Pułaski and Walewski; gather well-meaning people at Preszów with the Ordynat and the voivode's wife of Bełz; keep out of projects and decoys.

## Remaining gaps
- 68 probable words (a lost or extra dot, or a mirrored C/D sign) - blocker: not-attempted; the scans are public on szukajwarchiwach.gov.pl, so a blind human check of the dot counts on the doubtful signs can be made from here.
- 10 restored words (one illegible sign each) and 1 unresolved word ("kończyńskiemi", article 6) - blocker: not-attempted; look at the signs on the full-resolution scans; the referent of the unresolved word is not identified.
- The reply of 10 April (right column, with its own clear text) and the French letter on scans 35-37 - blocker: not-attempted; same key, not read here.
- Catalogue 4937-4939 and 4980 (Piasecki, same file) - blocker: not-attempted; not pigpen (syllables of a word dispersed along the line, probable transposition), another system with its own catalogue entries, outside this target.

## Escalation
- [x] siblings: the reply of 10 April on the same scans gave the key; the Piasecki letters of the file are another system.
- [x] clear-pages: the reply's clear Polish is a different letter's text, not a decipherment of 24 March.
- [n/a] known-keys: lasocki1771 (same archive series) uses numerical systems; no other pigpen key known.
- [ ] print: Konopczyński and Pułaski (Teki Teodora Wessla) not consulted.
- [ ] key-rebuild: dot-count check on the 68 probable words not made. A second AI transcription of the left column exists since 16 Dec 2026 (see "16 Dec 2026" below); it is not a check on the scan.
- [ ] retry: after the sign check.

## Transcription doubts
- dot counts (0/1/2) on the signs of the 68 probable words (listed in reading.md, raw decoding -> expected) - read: as the
  sense requires, counted as holes; checked: decode, transcription (two AI passes and a targeted third pass); not checked on
  the image by a person.
- 10 signs read "?" (illegible) in the consensus transcription - read: restored from the sense, counted as holes; checked:
  decode, transcription; not checked on the image by a person.
- three signs outside the frozen key (bare r = p, D** = f, U** = h) were valued after the first reading - read: p, f, h;
  checked: decode (25+ occurrences of bare r), transcription.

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
