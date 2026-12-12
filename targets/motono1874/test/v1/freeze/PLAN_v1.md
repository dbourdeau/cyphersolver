# Frozen plan v1: second-layer tests on two Okuma-papers ciphers (written 11 Dec 2026, before any decoding below)

Written by an AI agent (Claude Opus 5.5) for Andrew Beling's Historical Ciphers project. No person has checked it.

## What is already known before this plan (not a test)
- i14_a4582 (Motono, London 6 Nov 1874, Telegram No. 170): 83 figure groups, settled by two readers (83/83 agree).
  The red kana written over each group by a clerk of 1874 are the values of the 1874 grid (電信秘號九九格,
  i14_a0133), column digit first, with 5500 = ジ (rule sheet: a voiced sign missing from the grid takes 00).
  This was found by Daniel Bourdeau's sessions (16 Nov and 5 Dec 2026, DB leads 2879 and 2881) and confirmed here on
  the image. The clerk's stream (F0 below) does not read as Japanese at sight: it is dominated by voiced signs
  (ブ x10, グ x6, バ x6). The 9 Nov telegram from the same sender (decode i14_a4584, i14_a0187) reads in plain
  grid kana with word signs, so the grid is the right system for this legation; whether this telegram carries an extra
  layer is the question.
- i14_a4670: 49 katakana in four columns (two doubtful), settled by two readers (47/49 agree, the blind reader first).
  Columns 2 and 3 repeat a 13-sign run with two differences. No key is known.

## Question
Does a simple, period-plausible extra layer turn either text into Japanese of the period?

## Families tested (every member is tried; nothing else is tried under this plan)
Target A (i14_a4582; 82 groups, the final 97110000 left out of scoring, 5500 = cell 55 + dakuten):
- F0: the clerk's values (grid, column first).
- F1: shift of the 81-cell index (column-major) by k = 0..80, figures read column-first or row-first (162).
- F2: separate shifts of column and row digit, a, b = 0..8 (not both 0), both readings (160).
- F6: digit complement (10 - d) of the first, second or both digits, both readings (6).
- F4: shift of the clerk's kana by k = 1..44 in the 45-sign grid order of the kana columns 1-5 (word signs and
  voicing kept) (44).
- Reading orders, each with all the above: as written; reversed; the 9 x 10 layout read by columns top-down,
  left-right and right-left; boustrophedon (5).
Target B (i14_a4670; 49 signs in reading order C1-C4; C1 sign 9 is '?' and scores as an unknown sign; C1 sign 16
is taken as ビ, both readers' first choice):
- G0: as written.
- G1: the Army's 1877 kana tables (reversed iroha, 44 signs; upstream kagoshima1879 key header), all 44 rotations
  (covers the 22 issued tables); ン and voicing carried over.
- G2: iroha Caesar shifts in the 45-sign grid order (44) and in the 44-sign iroha (43).
- G3: kana -> 1874 grid cell -> column/row shift and/or transposition -> kana (161).

## Scoring (fixed)
- S: interpolated character trigram (0.6/0.3/0.1, add-0.5 unigram), signs decomposed into base kana + voicing mark,
  log2 probability of the decoded text per cipher token. Training text: Fukuzawa, Gakumon no susume (Aozora Bunko 47061)
  converted to katakana by the macOS Japanese tokenizer, minus its last tenth, plus the upstream kana-telegram
  plaintexts (meiji1874, kagoshima1879, army1901, army1901in, army1902) minus every fifth line, weighted x5.
- W: share of signs covered by greedy longest matches of the frozen lexicon `lexicon_ja_telegram.txt` (194 words).
- Tool check (plants): 20 synthetic messages per target, cut from the held-out text (last tenth of Gakumon, every fifth
  telegram line), enciphered with a random family member; recall = share where the search returns that member (or an
  identical decode). A family set with recall under 0.6 "could not decide".
- Null: 1000 replicates; for A each replicate is the best family score over 5 independent shuffles of the group order
  (matching the 5 reading orders); for B over 1 shuffle of the sign order.

## Pass mark (written before the run)
A target counts as read under this plan only if ALL hold for its best candidate:
1. S above the 99th percentile of its null;
2. W >= 0.50;
3. my own reading finds Japanese of the period: by the repo's strict rule (certain + probable words over all words),
   at least 60% for "read in part" and 95% for "read".
Otherwise it is a miss under this plan, and the miss is reported first. A miss does not rule out a key outside these
families (for example a general substitution table, a code book, or a garbled transmission).

## Not run under this plan
A general number-to-kana substitution search for A (39 types in 82 groups is far below the unicity distance of an
unconstrained table); a general substitution for B (49 signs).
