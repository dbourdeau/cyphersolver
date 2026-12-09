# wessel1771: Teodor Wessel, cipher letter of 24 March 1771 (six articles), AP Łódź 39/592/0/1.4/142, catalogue 4981

Status: **read in part.** 173 of 252 words are certain (68.7 %); 68 are probable (one lost or extra dot, or a mirrored sign), 10 restored, 1 unresolved. The 95 % bar is not met. The key was learned from clear text written next to the cipher (key recovered based on adjacent plaintext).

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
- 68 probable words: dot counts need a blind human sign check.
- "kończyńskiemi" (article 6): letters read, referent not identified.
- The reply of 10 April and the French letter on scans 35-37 (also interlinear) are not read here.
- Catalogue 4937-4939 and 4980 (Piasecki) are in the same file but are not pigpen: the syllables of a word are dispersed along the line (probable transposition); not treated.

Key licence CC BY 4.0.
