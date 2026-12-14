# cotta1453b: four cipher letters of Pietro Cotta in ASMi cart. 1597 (catalogue 2403, sign family E1; DECODE R5437, R5443, R5444, R5467), decoded with his key of 8 March 1453 in Cremona, ms. Albertoni 97 f. 48r

Status: in progress. **Decoded, not read** (method: read after matching with key from external sources; the letters were paired to Cotta's key by signature; the key is the one transcribed, settled and frozen-tested on R5495 in `cotta1453`, PR 2285, applied unchanged: this is not a fresh test). The year 1453 in the folder name is inferred from the key; the letters carry no date.

**Result first.**
- **Check against a second copy.** R5443 is a copy of R5499 (cart. 1598, catalogue 2631). Decoded with the same key from two independent blind transcriptions (reader I for R5443, reader D for R5499), the two agree on 601 of R5443's 817 decoded letters (73.6%), with 23 common runs of 8 letters or more; `verification/check/parallel.py` (`verification/check/PARALLEL_R5443_R5499.txt`).
- **Post-hoc controls (run after decoding, not frozen).** Mean character-trigram score of each decode against 1,000 keys permuting the values: reader H's first transcription z 0.8 to 1.8 (too weak; not packaged); reader I's settled transcription before the lambda choice z 1.6 to 2.6 (R5437 7, R5443 31, R5444 5, R5467 52 of 1,000 shuffled keys at or above); after the lambda choice z 2.1 to 3.4, which the choice itself inflates (it uses the same kind of model). The before-the-choice figures are kept as recorded output (`verification/check/POSTHOC_CONTROL_before_lambda_choice.txt`); the intermediate transcription they were scored on is not in this folder, so `control.py` reruns only the reader H and settled figures.
- **Reading.** Passages only. Strict per-document share (words read without change, unread stretches counted as words of about 5 letters, an estimate): R5437 0.379, R5443 0.588, R5444 0.370, R5467 0.538; all four under 60%, so each is *decoded, not read*. `docs/_replay.py`: reproduces (every difference marked).
- **Content (passages).** Cotta reports from Genoa (inferred) on the Doge, the recovery of money, the Doge's request that Cotta write that the fleet is not slow to sail "contra rex aragonum", a letter shown to him written by a Genoese, Doria and Spinetta [Fregoso], and, in R5437, "meglio se lia tarde che non mai, la Signoria Vostra ...".

## The documents
- **Letters:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 nos. 137, 143, 144, 167 (DECODE R5437, R5443, R5444, R5467). Each is signed in clear "Idem [fidelissimus] servitor + Petrus Cotta manu propria" and closes "data ut in litteris" (dated as in a covering letter not with them); R5467 is a postscript, R5444 has long clear passages. In the repository they are catalogue 2403 (sign family E1 of `targets/sforza1597`). Their sibling slips in cart. 1598 (catalogue 2631) are `cotta1453` (R5495) and five more records held for a follow-up.
- **Key:** Biblioteca Statale di Cremona, ms. Albertoni 97 (the Milanese chancery's key register, 1444-1466) f. 48r, "1453 die 8 ... marcii / Zifra cum spect.li petro cotta ducali consiliario" (DECODE R2853 p. 61, R9784). `key_albertoni97_f48r.tsv` is the key as settled in `cotta1453` (position, reader B's token, value, shape, note).
- **Who read them before.** Nobody found: DECODE gives no names or decipherment; a ciphertext-only attempt on family E1 (PR 494) found no key; Prabal Gupta's decode of R5445, listed in the same family, used another key. The letters were first joined to Cotta's key on 14 Dec 2026 from their signatures.

## How it was done, in order (14 Dec 2026, UTC)
1. **Pairing** by signature: four letters signed by Pietro Cotta in a sweep of 89 unread Milan cipher records (DECODE images through Andrew Beling's reader session).
2. **Blind reader H** (`verification/reader_H/`; an AI agent, Claude Opus 5.5) transcribed them with the cotta1453 sign catalogue (key crops, no values). It merged signs the key keeps apart. The post-hoc control on its decode was weak (z 0.8 to 1.8), so nothing was packaged from it.
3. **Blind reader I** (`verification/reader_I/`; a separate AI agent, Claude Opus 5.5) transcribed them again with a catalogue and exemplar crops (taken from R5495) that show the lambda with a foot, the plain lambda, the lambda with a ring, the che sign (an X ending in a ring), the crossed 2 (b) and the 2 with a mark (c) as separate shapes. Reader I's transcription is the base of `transcription_r54*.txt`. Settlement rules, applied by script: alternatives take the first choice; `rcH` is read `rcH.` (es) as in cotta1453; each plain lambda is assigned g or a by whichever gives the higher trigram score over its neighbourhood (`verification/check/lam_choose.py`; R5443 20 a, 9 g; all four letters 47 a, 20 g; `verification/check/settle.py` rebuilds the transcriptions). Tokens outside the catalogue are holes. Signatures were re-read on the images.
4. **Checks:** the parallel with R5499 (`verification/check/PARALLEL_R5443_R5499.txt`, reader D's R5499 transcription and decode alongside), and the post-hoc controls (`verification/check/control.py`, `POSTHOC_CONTROL_*.txt`; rebuild the word list with `make_lexicon.py`).
5. **Reading** (`reading_r54*.md`, built from `verification/reading/spec.txt` by `build_readings.py`; shares by `share.py`, `SHARES.txt`): one reader, the building agent (Claude Opus 5.5). Unread letters are `#`, one per decoded letter; three emendations are marked. English summary of the passages in `translation_en.md`.

## Transcription doubts
- The two blind transcriptions were not settled sign by sign on the images: reader I is the base, reader H is kept for comparison. About half of each letter decodes to letter strings that are not words, which points to reading errors at the DECODE resolution or to key cells misread in cotta1453.
- The g/a value of each plain lambda is a model choice, not an image reading.
- Clear passages are as reader I read them (doubt marks kept); only the signatures were re-read here.

## Remaining gaps
- about half of each letter unread (sign misreadings at the DECODE resolution) - blocker: workable (a third reader settled on the images)
- plain lambdas assigned g or a by a language-model choice, not by the image - blocker: workable
- dates and recipient not on the letters; year inferred from the key - blocker: workable
- the cart. 1598 letters of the same correspondence (R5496 = R5497, R5499, R5507, the R5498 top slip) are held for a follow-up to cotta1453 (PR 2285) - blocker: workable

## Escalation
[x] known-keys: Cotta's key from Albertoni 97 applied. [x] siblings: the copy R5499 used as a check. [ ] a third reader settled on the images. [ ] printed Sforza correspondence of 1453-58 not checked.
