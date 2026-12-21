# rucellai1487: Bernardo Rucellai to Lorenzo de' Medici, Naples, 24 April [1486-87] (catalogue 11292)

Status: attempted, open (20 Dec 2026). No letter key found and nothing is read. Attempt notes by Brice Dudout (issue
#2800, 19 Dec 2026), filed here by the round-18 intake so that the transcription and the held-out run R03 are kept in
the repository. Period key sheets that could hold the letter table are still untested, so the target is not blocked.
Not the same system as `targets/rucellai1482` (Rucellai's HP sign cipher of 1482).

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.140, c. 5r (Manus record 611159; Teca idr BNCF0003828101,
seq. 9). Naples, 24 April, year not written (probably 1486 or 1487). Only c. 5r carries cipher (c. 5v is show-through).
Seven cipher runs in a clear letter on the talks with the Duke of Calabria and King Ferrante, the pope and Girolamo
Riario (Manus summary). The public image is 1017 x 1097 px, the only size served. No image is in this folder.

## Files

- `transcription_A.txt`: pass A, copied unchanged from issue #2800 (run, line | clear before | cipher | clear after,
  with its sign codes in the header). One pass by Claude Opus 5.5 agents; no blind second pass. The clear words are the
  contributor's quick reading, not a checked edition.
- `tokens_training.txt`: the cipher tokens of R01, R02 and R04-R07 (85 tokens).
- `tokens_heldout.txt`: run R03, lines 5-7 (72 tokens). **Held out.** It was decoded only once, by the rejected LXXII
  183 alphabet (gibberish). Train and tune on the other runs only, freeze a key, then test it once on R03.
- Lengths measured with `python docs/_check_profile.py --measure <file> --drop-first`: 157 tokens in all. The
  contributor gives 36 types; a plain split gives 37 distinct strings, because doubtful forms in parentheses count
  apart. The issue gives R03 as 90 tokens and the training runs as 67; split on spaces they are 72 and 85 (round-18
  review). The unicity argument below holds either way.

## What was tried (Brice Dudout with Claude agents, 19 Dec 2026; issue #2800)

A protocol was hashed before any decoding (hash not in this folder; the issue gives none), with two branches: period
keys used as they are, and a crib or homophonic attack trained on R01, R02 and R04-R07 with R03 held out.

- Branch 1, the Medici chancery alphabet (ASF MAP LXXII 183, the same alphabet in 189 bis and in Ginori Conti 29.114.a
  cc. 1r and 18r): rejected. Shape gate passed (28 of 36 types, 0.78); lexical coverage S = 0.126 against 0.311 for the
  best of 2,000 permuted-value controls (bar fixed in advance: S >= 0.55 and >= best control + 0.20).
- Ruled out by sight only (alphabets read off, no formal decode; a declared departure from the protocol): Ginori Conti
  29.114.a cc. 3r, 7r, 14r, 15r, 16r ("Cifra con el S. Don Federigo") and 19r, which give impossible values to the
  frequent signs m, 9 and 4; the HP key of `rucellai1482`; Gabbrielli no. 14.
- Branch 2 not run: the training runs are too short for a homophonic attack (below the unicity point for about 28
  types), so an annealer result would prove nothing.
- Hypothesis (analysis, not a reading): the name codes are those of the Naples nomenclator ASF MAP LXXII 181 (about
  1485-89): Re Ferrando = Δ fits the clear "per la pratica di 16 col Δ havendone io parlato prima col duca"; ⊙ (Don
  Federigo) occurs 4 times and + (Dota) 5 times in the runs; the clear text speaks of a dowry for a daughter, of
  pratiche, of the king and of the pope.

## Transcription doubts

- T / Γ / ⊓; ⊙ / ⊖; +; 9 / q / ꝗ; 5 / s; whether "&" is the clear "et" or a cipher sign; whether "16" (clear text of
  line 1, and the end of R07) is a number code of the same nomenclator - read: as in pass A; checked: none yet (one
  pass, no second transcription); listed by the contributor for a better image.

## Remaining gaps

- The letter table of the 1486-87 Naples embassy - blocker: workable; untested: Ginori Conti 29.114.a cc. 8r
  (syllabic), 11r, 12r and 17r (a-e missing), ASF MAP LXXII 178-180, 182 and 184-188 (the nomenclators of LXXII 188
  "Diverse cifre", whose alphabet only was compared), Gabbrielli vol. 1.
- Sign doubts above - blocker: illegible at 1017 x 1097 px for the listed signs only.

## Escalation

- [ ] siblings: other Rucellai letters from Naples with a contemporary decipherment (ASF MAP; Meli's edition) not
  searched; the 19 Dec 2026 Ginori Conti paging found no sibling in 29.140
- [x] clear-pages: the clear text of c. 5r used for the name-code hypothesis
- [x] known-keys: MAP LXXII 183 measured and rejected; 29.114.a cc. 3r, 7r, 14r, 15r, 16r, 19r, the rucellai1482 key
  and Gabbrielli no. 14 ruled out by sight; [ ] 29.114.a cc. 8r, 11r, 12r, 17r and MAP LXXII 178-180, 182, 184-188 untested
- [ ] print: the Meli edition of Rucellai's letters and Comanducci 1996 not opened
- [ ] key-rebuild: not attempted (too few training tokens)
- [ ] retry: waits on the untested sheets

## Credits

Brice Dudout (direction), with Claude Opus 5.5 agents (transcription, key tests and notes), issue #2800. The lead
(catalogue 11292) comes from Daniel Bourdeau's Internet Culturale sweep (18 Dec 2026).
