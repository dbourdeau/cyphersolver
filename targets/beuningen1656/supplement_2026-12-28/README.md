# Supplement of 28 December 2026 to `targets/beuningen1656`: the letter of 10/20 February 1656 (`3.01.17 inv. 1532`)

This supplement adds one letter of Coenraad van Beuningen written at Copenhagen, dated "Coppenhagen 10/20 feb. 1656" (views 11 right to 12 left of `inv. 1532`), signed by him alone and opening "Mijn Heer"; the addressee is not named on these pages (Johan de Witt is likely, from the archive it sits in). The 13th view of the same volume carries the next letter of the same date, which is cosigned and not part of this supplement. No existing file of the folder is changed except `NOTES.md` (a section) and `profile.json` (a document, a text and credits); the key `key.tsv` by Craig Vander Galien is untouched.

## What this letter is

It was already read in its own time: every cipher passage has a clear gloss above the figures, in paler ink and another hand than the body of the letter, so probably added on receipt. We claim no new decipherment and no first reading. The letter serves as an independent check of the existing key, which was built from other volumes (`inv. 1536–1537`).

145 cipher groups: 129 letter figures (36 different) and 16 code groups (7 different codes) in 38 cipher words. 22 words in letters and 16 codes are read, all 38 (the second *renuntieren* has a blotted figure, 22 or 23, and the reading `r` is probable).

## Same key, one code added

- All 36 letter figures found here are in `key.tsv` with the same values. The single difference, found twice, is `57`: the table gives `g` and the gloss writes *oorloch* with `c`; it is a spelling, and `g` is kept.
- Codes `144`, `172`, `173`, `185`, `186` and `261` agree with the table (`key_comparison.tsv`).
- New: `180 = (de) Sondt` (the Sound), glossed twice (*de Sondt*, then *Sont* after a clear *de*); it is not in `key.tsv`. It is added in `key_additions.tsv` and `key.tsv` is not edited.

## The test (`hashed_test/`)

The rule was written and hashed before the single run (`CRITERION.md`, `SHA256SUMS`: criterion, frozen transcription, the published key, script and result). It is in French and kept byte for byte so that the hashes hold; `SHA256SUMS` is the former `SHA256.txt`, with its date line. `lu-depot/beuningen1656_key.tsv` is a copy of `../../key.tsv` as read before the test (same hash). Run `python3 measure.py` in that folder to reproduce `results.txt`.

- Main measure: key learned from a random half of the glossed figures (64 occurrences, seed 1656), tested on the other half (65): 49 of 49 covered figures agree (1.000); the best of 200 shuffled tables scores 0.347 (margin 0.653); 16 test figures are not covered by the learned half. Rule: at least 0.85 and at least 0.30 above the best shuffled table. Passed.
- Secondary measure: the published `key.tsv` applied to all 129 letter figures: 127 of 129 (0.984); best of 200 shuffled tables 0.209. The two differences are the `57`/`c` spelling above.

## Limits

- The transcription is not blind: the glosses and the published table were seen before transcribing.
- Words that occur twice can fall on both sides of the random split, which makes the main test easier.
- One AI reading, checked in detail; no person has checked the manuscript. The clear text around the cipher was read quickly and is to be checked.
- Dating: the letter gives "10/20 February"; the document id uses the new-style date, 20 February 1656.
- The state of the letter, the count of the folder and any grade or review are left to the maintainers.

## Files

- `transcription.txt`, `decryption.txt`: figures per cipher word and mechanical key output.
- `reading.md`, `translation.md`: Dutch reading (`⟦...⟧`) and English translation.
- `key_additions.tsv`, `key_comparison.tsv`: the added code and the figure-by-figure comparison with `key.tsv`.
- `hashed_test/`: criterion, frozen transcription, script, result and hashes of the single measure.
- `PRIOR_ART.md`: prior-art check.
