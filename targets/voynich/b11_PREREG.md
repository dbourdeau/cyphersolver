# b11: a simple no-plaintext method against the cipher (pre-registration)

Written 14 Dec 2026 before `b11_generators.py` and `b11_run.py` exist or are run. The user's question: can a
procedure simple enough for a 15th-century scribe, with no plaintext, match the manuscript better than the cipher?
T9 (b9, b10) had no plaintext but carried C7's table of thousands of forms, so it is not such a procedure. T7 (b7)
was simple but its three-slot word form capped the vocabulary at 2,563 types (v_b7). R11 is the fair re-match.

## R11, "rule and reuse": everything the scribe needs

One sheet with three columns of glyph groups (b5's PREFIX 12, CORE 14, SUFFIX 19: 45 entries, the same columns C7's
forms are built from; no Voynich frequencies are read), and five habits:

1. **New word.** Pick one entry from each column, preferring the top (weight 0.6^rank, as C7). With probability
   `p_long` put a second prefix and core in front (the long form C7 gives its list words). Invalid glyph sequences
   are redrawn (`a4.valid`, as C7).
2. **Reuse.** With probability `p_reuse` look back instead at a word already written in the same dialect, a
   distance back drawn from an exponential with mean `tau` words, and copy it; with probability `p_mod` change one
   of its column entries on the way.
3. **Fit to the last word.** Six candidates are made by 1 and 2; one is chosen with weight
   exp(kappa x pref[last glyph of the previous word in the line][first glyph of the candidate]). The preference
   table is b10's (seed 4109), fixed for every run. Not applied to the first word of a line.
4. **Line start.** For the first word of a line, with probability `gamma` a gallows-initial candidate is chosen if
   one of the six is.
5. **Two dialects.** On B pages the column weights are rotated by `ab_rot` places (as T7 and C7); each dialect
   looks back only at its own words.

Seven parameters: p_reuse (0 to 0.9), tau (2 to 2,000, log), p_mod (0 to 1), p_long (0 to 0.6), ab_rot (0 to 6),
kappa (0 to 3), gamma (0 to 1). C7 has nine and a table of 10,800 entries; C7 with the two habits has eleven.

## Tuning and scoring

Tuned on the 23 fit items of b9 (b7's 21 plus within-line link and line-initial gallows), all seven parameters
together, tuning seed 101, 150 random trials then 75 refinements (b7's budget and objective: most items within
tolerance, then smallest capped distance), search seed 7111. Scored once on seeds 1 to 5 with b9's scoring code
on the 23 fit and 24 held-out items; "reached" is 3 of 5 seeds. Five-seed mean counts are reported beside the
reached counts.

Comparators, already scored on the same split: C7 19 fit / 16 held-out; S2 19 / 16; T9 as run in b10 21 / 17
(19 to 20 typical over preference tables, v_b10); C7 with the two habits about 20 / 16 (v_b10, implied).

## Readings, fixed now

- **Ahead:** held-out reached 19 or more and fit reached 19 or more. A simple contentless method then fits
  better than the cipher on items it was not tuned on.
- **Level:** held-out 14 to 18 and fit 17 or more. Then simplicity costs nothing: the method does without the
  10,800-entry table and scores the same.
- **Behind:** held-out 13 or fewer, or fit 14 or fewer. Then this simple method does not do what the cipher
  does, and that is reported as evidence against this version of the hoax account.
- Anything else: **between**, with numbers.

Limits stated now. The columns are b5's hand-built ones, shared with C7, so word-shape items favour neither. The
preference table is the one b10 used, known to be favourable for one item (adjacent exact repeats). A 226-trial
search is not a proof that no better setting exists. "Level" or "ahead" is sufficiency: it shows a contentless
method can do it, not that the manuscript was made that way. Independent check to follow before any claim.
