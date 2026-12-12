# Plan: ciphertext-only solve of catalogue 446 (written 11 Dec 2026, before any solver run on the letter)

Writer: AI agent (Claude Opus 5.5). Ciphertext: transcription/transcription_settled_v1.txt (sha256
2e09953746c50e00159dbdf2b750ef24d6c6c6c2bc7a54841f615b5ea462ff4c), settled first choices, marks [n5] and [^] dropped,
clear words and the doubtful word {<się>/s.U} left out, words split by a line end written '-' or '=' joined.

## Disclosure (before this plan)
While transcribing, the agent noticed patterns and formed an informal partial guess that has NOT been tested:
E.D.L.B.L.E could be "miałam", E.L.E.D.3 before nothing / after the clear "twoiey" could be "mamie", the repeated
P3 group l.3.l.3 L l.3.l.3 could be French "tête à tête" (giving E=m, D=i, L=a, B=ł, 3=e, l=t). The solver below
is not seeded with this guess. P3 was seen in full, so the held-out test in 3 is not blind to the agent; it is blind
to the solver.

## 1. Hypothesis and model
H: one sign = one letter of Polish (possibly with French words), several signs may stand for the same letter;
diacritics are written as separate marks (dropped here) or not at all; word spaces are true.
Plaintext alphabet: a-z after folding Polish diacritics to base letters and 18th-century spelling (j -> i/y).
Language model: character 4-grams with word spaces from the Wolne Lektury corpus (142 texts, 18th- and 19th-century
Polish, sources/raw/pilot_catalogue_2026-12-11/wolnelektury/txt) normalised the same way. Word list: corpus words seen
>= 2 times, plus the repository's French lexicon (lang/lexicons/fr.json.gz) normalised the same way.

## 2. Solver and controls (scripts/solve446.py, test/run446.py)
- Simulated annealing on the sign->letter key; moves: reassign one sign, swap two signs; 200 restarts x 20,000
  steps on the real text; best 4-gram score kept. Seeds fixed in the script.
- Positive control first: 3 planted texts, each a run of consecutive corpus words with the same number of words (143)
  enciphered by a random key with two extra homophones; the same settings must recover >= 90% of letters on each.
  If the plants fail, the solver is changed and the plants rerun before the real text; the change is logged.
- Negative control: 20 texts made by shuffling all sign tokens of the letter across positions (word lengths kept),
  solved with 50 restarts each.
- Measure D = share of the 143 cipher words whose decode is in the word list.

## 3. Pass marks (fixed now)
- Main: D(real) >= 0.60 and D(real) >= max D(shuffled controls) + 0.25.
- Held-out: key fitted on page 1 only (same solver), applied unchanged to the double-page words:
  D(P3) >= 0.50 and D(P3) >= max over 1,000 controls (the page-1 key's letters permuted among its signs) + 0.20.
- Reading: the agent then reads the full decode as 18th-century Polish. "Read" requires sentences that make sense;
  fluent nonsense is a miss. Strict count: a cipher word counts only if its decode is a sure word in its sentence with
  diacritics restored and no letter changed; anything else is a hole. The strict share and its denominator are reported.
- Any key change after the run (manual fixes, signs settled by sense) is reported as post-test and does not change the
  test result.
