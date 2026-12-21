# martelli1496: 'Amicus noster' (Carlo Martelli, Rome) to Domenico Bonsi, 15 October 1496 (catalogue 11297)

Status: attempted, open (20 Dec 2026). No key found and nothing is read. Attempt notes by Brice Dudout (issue #2794,
19 Dec 2026), filed here by the round-18 intake so that the transcription and the held-out lines are kept in the
repository. Period key material in the same file (c. 64r, with its plaintext written below the cipher) is known and
untried, so the target is not blocked.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64), c. 62r-v (Manus record 612825; Teca book
BNCF0003832102, seq. 123). Dated and signed in clear, "Rome xv octobris 1496 / Amicus noster"; about 20 lines, nearly
all cipher, with clear words between ("alla supplica", "al piombo", "ordinario", ".12. et .14."). The public image is
1003 x 821 px, about 10 px per letter. No image is in this folder.

Same file, same writer and correspondent (Ginori Conti paging sweep, `research/sweep_2026-12-19_ginori_conti_paging`,
19 Dec 2026): c. 49r (26 Jun 1496, catalogue 11350), c. 54r (8 Aug 1496, lead 11351, five cipher runs partly glossed in
a second hand), c. 60r (Sept-Oct 1496, catalogue 11352) and c. 64r (late Oct 1496, lead 11353, a 4-line cipher block
with its plaintext written below in a second hand). Martelli's clear letters to Bonsi of 11 Sept, 13 Oct and 22 Oct
1496 are at cc. 60-63. Whether cc. 49r, 54r, 60r and 64r use the sign set of c. 62r has not been checked.

## Files

- `transcription_B.txt`: pass B, copied unchanged from issue #2794 (one character per sign, clear text in `{}`, codes in
  its header). Transcription by Claude Opus 5.5 agents, corrected by a blind shape sheet (MT1-1912, 39 questions, two
  of three controls right, the third badly placed) answered by Brice Dudout.
- `signs_training.txt`: the cipher signs of lines L02-L11 and L16-L21, one token per sign, clear and struck-out text
  removed (658 signs; `python docs/_check_profile.py --measure targets/martelli1496/signs_training.txt --drop-first`).
- `signs_heldout.txt`: lines L12-L15 (153 signs). **Held out and never decoded.** Do not train or tune on them.
- The protocol was hashed by the contributor before any computation; the hash is not in this folder (issue #2794 gives
  none).

## What was tried (Brice Dudout with Claude agents, 19 Dec 2026; issue #2794)

- Homophonic annealing, about 80 + 36 restarts on two transcription variants: every run falls to the same gibberish
  score. Control: the same solver recovers 94% of letters of a Florentine 1513 plaintext enciphered homophonically at
  the same length.
- Nulls and doubled-letter signs as in Florentine keys; the "Nihil importantes" signs of the key sheet Ginori Conti
  29.114.a c. 14r; the other key sheets of 29.114.a (none matches these signs): negative.
- Cribs from the clear sister letters c. 61r (13 Oct) and c. 63r (22 Oct): Ascanio, San Piero in Vincula, Pisa, Livorno
  ("allivorno"), Napoli, armata. Homophones leave 100-500 compatible positions per name, so none anchors.
- Follow-up (comment of 19 Dec 2026): Claude Fable 5.2 (via API) transcribed L02-L11 and L16-L21 again from 48 strips of
  the Teca image, without seeing pass B; it agrees with pass B at 0.942 (620 of 658 signs; differences o/a 8, x/v 3,
  F/v 2, H/J, K/x and single signs). That second transcription was not posted and is not in this folder. Its annealing
  was unstable (2 of 33 signs stable over 4 restarts).
- Statistics (contributor's, not rerun here): kappa at distance 2 is 0.019 against 0.049 +/- 0.008 for shuffled
  controls (z about -3.8), below chance at distances 1, 3, 4 and 6 and normal from 7: the writer seems to avoid
  repeating a sign at short distance (analysis, not fact). 30 repeated 4-grams against 1.3 +/- 1.2 in controls.
  Pairs in excess: dU 11 (0.9 expected), iM 8 (1.7), LD 7 (1.6), perhaps double signs or word signs. A two-class split
  {q o e L + H K 3 C} against the rest may separate vowels from consonants (no control).

Recounted by the round-18 review from the pass B block: 658 training signs, 153 held-out, 36 sign types, IC 0.0485;
`F+cJeoo3` three times (L05, L09, L16) and `8eaHJw` twice (L21). `aHiMq3` occurs once (L18); the second instance the
issue counts is L20 `oHiMq3`, which counts only if that o is read a.

## Transcription doubts

- o/a, x/v, F/v, H/J, K/x (the places where pass B and Fable's pass differ; review sheet doubts o/ɑ, Ħ/Ħ/, λ/x, ω/ϖ) -
  read: as in pass B; checked: transcription (Fable's second pass, 0.942 agreement); not yet settled on the image. The
  1003 px image is the only size served.

## Remaining gaps

- The whole cipher of c. 62r (811 signs) - blocker: workable; period key material in the same file is untried: c. 64r
  (lead 11353) has its cipher block written out in plaintext below in a second hand, and c. 54r (lead 11351) has glosses.
  First check whether they use the c. 62r sign set; if so, build a key from them on the training lines only and measure
  it once on L12-L15.
- Sign doubts listed above - blocker: illegible at 1003 px for the listed pairs only; a better image would settle them.

## Escalation

- [ ] siblings: cc. 49r (11350), 54r (11351, glossed), 60r (11352) and 64r (11353, deciphered below) of 29.91.e, found
  19 Dec 2026, not yet compared with c. 62r
- [x] clear-pages: the clear sister letters c. 61r and c. 63r used for cribs (negative)
- [x] known-keys: the key sheets of Ginori Conti 29.114.a, including the c. 14r "Nihil importantes" signs (negative)
- [ ] print: no edition of the Martelli-Bonsi letters searched
- [x] key-rebuild: homophonic annealing with a calibrated control (negative); a solver with a no-repeat-at-distance-2
  constraint, real Italian 4-gram statistics and dU / iM / LD as single units is the contributor's next step
- [ ] retry: waits on the sibling key material

## Credits

Brice Dudout (direction, review sheet), with Claude Opus 5.5 agents (transcription and attacks) and Claude Fable 5.2
(second transcription and statistics), issue #2794. The lead (catalogue 11297) and the sibling leads come from Daniel
Bourdeau's sweeps of Internet Culturale (18 Dec 2026) and Ginori Conti (19 Dec 2026).
