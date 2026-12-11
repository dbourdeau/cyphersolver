# JUDGE BRIEF: paulmyer_bare, word-level strict judge, one pass (5 Dec 2026)

You judge one decoded letter at a time. You get only the decode file for that letter (paulmyer_<letter>.dec) and this brief.
Do not look at any other file: no reader transcription, no consensus or agreement table, no key, no earlier decode, reading,
judge table or figure for these letters. Do not search the web. Judge once; do not revise after you have finished a letter.

## What you are judging
- Each line is `LINEID|text`. Ordinary text outside «...» is the letter's clear French: context only, never judged or counted.
  A '_' in the clear text is a hole in the clear text: not judged.
- Each «...» is one cipher run, decoded. Units inside a run are separated by '·'. A unit is one of:
  a plain value (a letter or syllable, e.g. `a`, `de`); a `{code word}` (a whole word or name given by the key);
  a `(value?)` (a value the key marks as weak); `[n]` (a number or label not in the key); `[_]` (a hole: the readers did not agree).
- Only the cipher runs are judged and counted.

## Word rule (declared on Cyphersolver #1023 before scoring)
1. Split each run into French words as the units fall. A word may run across '·' units; a run may hold several words.
   Do not move, add, drop or change units to make words (no emendation).
2. A `{code word}` counts as one word, however many words its value holds.
3. Each word gets one verdict:
   - S (sense): every unit in the word gives the word as written in a 1660s French letter, and the word makes sense in its place.
     Period spelling is fine (e.g. 'traitté', 'estant'). A `(value?)` unit is judged on its letters as given.
   - E (error): the word is recognisable but has a slip (a wrong, missing or extra letter or syllable).
   - N (no sense): no word can be found, or the word has no sense in its place.
4. Any word that holds a `[n]` or `[_]` unit is N. A `[n]` or `[_]` standing alone counts as one N word.
5. Strict figure per letter = S / (S + E + N), counted by count_words.py from your table. Letters are never pooled.

## Output: one TSV per letter, named JUDGE_<letter>.tsv (e.g. JUDGE_1664-04-18.tsv)
Header line, then one line per word in reading order, tab-separated:

    word	units	verdict	reason

- word: the word as you read it (for N with no word found, write the units).
- units: the units of that word exactly as in the decode, joined by '·'.
- verdict: S, E or N (exactly one capital letter).
- reason: a few words (e.g. "clear", "a for o", "hole", "no word found").
Every unit of every run must belong to exactly one word line. Give no figures yourself; the count is done by script after your
tables are frozen.
