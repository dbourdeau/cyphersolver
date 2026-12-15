# Held-out test protocol, rudolf1608 (HHStA Wien, Hausarchiv, Familienakten 2-3), written 28 Nov 2026 12:42 EST

Written by the agent (Claude Opus 5.5) before any decode of letters 2 and 3. Nothing of letters 2 and 3 has been decoded.

## What is frozen
- table_v1.json: the substitution table, built by scripts/build_table.py only from letter 1 (img03): the agreed cipher transcription
  (arbiter/agreed.txt, letter 1) aligned word by word with the agent's reading of the period decipherment under it
  (letter1_decipherment_reading.txt; alignment in letter1_alignment.tsv, 68 pairs of equal length; majority vote per sign).
  Declared rule: the table is reciprocal (letter 1 shows 12 swapped pairs, e.g. a/o, d/p, e/k, s/t); an unseen sign Y whose partner
  X is seen as X -> y gets Y -> x. This fills d, g, u and ö. No other value was added.
- codes_letter1.tsv: code numbers 3, 6, 7, 8, 9 as read in letter 1. Other numbers stay unread.
- lexicon.txt: German word list (9,953 forms) built by score.py from the OCR text of Hurter, Geschichte Kaiser Ferdinands II.,
  the 1851 volume (archive.org 10010000bsb; not the 1853 vol. 6 that prints letter 1 and letter 2), words seen at least twice,
  plus the words of the letter-1 decipherment. Normalisation: lower case, long s -> s, sz -> ss, umlauts and other marks dropped,
  v -> u, j -> i, y -> i.
- scripts/score.py and arbiter/agreed.txt (the transcription of letters 2 and 3, settled blind, not changed after this point).

## The test (run once)
- Decode letters 2 and 3 (agreed transcription; for a doubtful sign the first reading; deleted words, clear Latin, superscripts
  and numbers left out of the letter count).
- Score S = share of decoded letters that lie in decoded words (two letters or more) found in the lexicon, letters 2 and 3 together.
- Control: 1,000 tables made by shuffling the values of table_v1 over its signs (random seed 1608), same score.
- Pass rule: S above the highest of the 1,000 shuffled scores AND S at least 0.55. Otherwise the test is a miss, reported as a miss.
- Strict word count (reported, no mark): a word with any supplied letter (a doubtful or illegible sign, a sign without a table value,
  or a superscript) is a hole; count the clean words and the clean words found in the lexicon, per letter.
- For reference only (training, not a test): letter 1 scores 0.736 with this table and lexicon; shuffled maximum 0.059.

## After the run (descriptive, not part of the pass rule)
- Transcribe the German texts under the cipher blocks of letters 2 and 3 (likely period decipherments) and the print in Hurter
  1853 vol. 6 (nos. CCLII-CCLIII and any further number), and compare them with the decode word by word.
- Read letters 2 and 3 with the frozen table, marking every departure from the key.

## What the agent had seen before freezing (declared)
- Hurter 1853 vol. 6 pp. 694-695 (nos. CCLII and the opening of CCLIII) while checking for a printed edition: CCLII is the
  decipherment of letter 1; CCLIII opens with a text that matches the first two lines of the German under letter 2, which the agent
  also glimpsed at low resolution while finding the end of the letter-2 cipher block. Nothing of letter 3's German or print was read.
  Because the score is mechanical from a table fixed on letter 1, this knowledge cannot change the result.
