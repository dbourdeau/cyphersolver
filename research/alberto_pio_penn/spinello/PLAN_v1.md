# Spinello cipher, Penn Ms. Coll. 637 pp. 365 and 367: test plan (written 5 Dec 2026 before any key is built)

Main AI agent (Claude Opus 5.5). No person has checked it. Only the SHA-256 of the freeze manifest goes to FreeTSA.

## Material
- Key source: p. 367, Spinello to Alberto Pio, Verona, 26 Jan "1515" (1516 new style): four lines with cipher words,
  each with an interlinear plaintext of the time above it (the "gloss").
- Held-out target: p. 365, Spinello to Alberto Pio, undated in the survey: about 13 lines of cipher mixed with clear,
  no gloss.
- Same cipher alphabet by eye (epsilon sign, ff, colon inside words, barred d, word spaces kept).

## Earlier key
The spinelli1512 key (Spinelli to Urrea, Venice 1512, DB repo target spinelli1512) is a different alphabet (no word
spaces, + 7 5 3 signs, its 'a' = e, 'n' = i, 'q' = o). A by-eye look at three p. 367 gloss pairs already contradicts
it ('a' stands for d, 'q' for p or l, 'd' for n). It will be measured anyway on the p. 367 gloss letters
(share of gloss letters the 1512 key gives in place, for signs whose names the two transcriptions share); pass mark
for "reads unchanged": at least 0.50 of the letters. Expected: fail.

## Key (built from p. 367 only)
- Transcription of p. 367: settled from two blind transcriptions (helper 1 and helper 2), differences ruled on the
  image by the main agent.
- Gloss read by the main agent from the image.
- Each cipher word aligned to its gloss word by hand (letter for letter, with a note where the gloss departs);
  a sign gets the letter it stands for in the majority of its aligned places; a sign seen with two letters keeps the
  majority one (ties: both listed, first used). Code-like words (a whole word for a name) are listed as codes.
- Frozen as freeze/KEY_FROZEN.tsv with the transcription and scripts; the SHA-256 of MANIFEST.sha256 is stamped by
  FreeTSA before p. 365 is decoded.

## Test (run once, on p. 365)
- p. 365 transcription: settled from the two blind transcriptions before the key is frozen (rulings on shapes only).
- Score: share of decoded letters (unkeyed signs give '?', never counted as covered) covered when each decoded cipher
  word is cut into words of the fixed list freeze/lex_italian.txt (7,207 words, built 28 Nov 2026 for the Carpi test,
  3+ letters) plus the short-word list in the script; the cut covering most letters is used.
- Control: the same score for 1,000 tables made by shuffling the key's values among its signs (seed 20261205).
- **Pass: real score above the 99th percentile of the 1,000 shuffled scores AND at least 0.40.**
- Reported without a pass role: strict word count (decoded words with no '?' that are listed words), share of signs
  keyed.
If it fails, that is the result; any reading of p. 365 is then marked as resting on a failed test.

## What the main agent saw before this plan (disclosure)
- p. 367: the glosses, and by-eye values for about 15 signs (that is the key source; allowed).
- p. 365: lines 1-2 viewed at reduced size while starting an own transcription (abandoned in favour of a second blind
  helper); no decoding was attempted. The agent noticed that a p. 365 line-1 group resembles the p. 367 word for
  "aperto".
