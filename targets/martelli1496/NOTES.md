# martelli1496: Carlo Martelli to Domenico Bonsi, Rome, 1496 (catalogue 11297; leads 11350-11353)

Status: decoded, not read. The key is recovered from the decipherment of the time on c. 64r and the glosses on c. 54r, and it passed one pre-registered held-out test on c. 62r. The cipher words of c. 62r read at 50% by the strict count (73% with probable and restored words), so no letter is counted as read.

## The document

Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64), c. 62r-v (Manus record 612825; Teca book
BNCF0003832102, seq. 123). Dated and signed in clear, "Rome xv octobris 1496 / Amicus noster"; about 20 lines, nearly
all cipher, with clear words between ("alla supplica", "al piombo", "ordinario", ".12. et .14."). The public image is
1003 x 821 px, about 10 px per letter. No image is in this folder.

Same file, same writer and correspondent (Ginori Conti paging sweep, `research/sweep_2026-12-19_ginori_conti_paging`,
19 Dec 2026): c. 49r (26 Jun 1496, catalogue 11350), c. 54r (8 Aug 1496, lead 11351, five cipher runs partly glossed in
a second hand), c. 60r (Sept-Oct 1496, catalogue 11352) and c. 64r (late Oct 1496, lead 11353, a 4-line cipher block
with its plaintext written below in a second hand). Martelli's clear letters to Bonsi of 11 Sept, 13 Oct and 22 Oct
1496 are at cc. 60-63. The five leaves use the same sign set (checked by eye on 21 Dec 2026; see Key).

## Witnesses

Florence, Biblioteca nazionale centrale, Ginori Conti 29.91.e (cc. 47-64, Manus record 612825), letters of Carlo Martelli in Rome to Domenico Bonsi, 1496. Images: BNCF Teca, volume idr BNCF0003832102, one size only (about 840-1,000 px wide); no image is reproduced here.

| Leaf | Teca image idr | Date | Cipher | Lead |
|---|---|---|---|---|
| c. 49r | BNCF0003832199 | 26 June 1496 | 6 short runs, 80 signs | 11350 |
| c. 54r | BNCF0003832209 | 8 Aug 1496 | 5 runs, 49 signs; glosses of the time on two runs | 11351 |
| c. 60r | BNCF0003832221 | Sept-Oct 1496 | 2 lines, 51 signs | 11352 |
| c. 62r | BNCF0003832225 | 15 Oct 1496 | about 20 lines, 811 signs | 11297 |
| c. 64r | BNCF0003832229 | late Oct 1496 | 5-line block with the clear of the time below it (second hand) | 11353 |

## Files

- `transcription_B.txt`: pass B, copied unchanged from issue #2794 (one character per sign, clear text in `{}`, codes in
  its header). Transcription by Claude Opus 5.5 agents, corrected by a blind shape sheet (MT1-1912, 39 questions, two
  of three controls right, the third badly placed) answered by Brice Dudout. The byte-frozen copy used for the
  measurement is `frozen/transcription/c62r_passB.txt` (without the intake header).
- `signs_training.txt`: the cipher signs of lines L02-L11 and L16-L21, one token per sign, clear and struck-out text
  removed (658 signs; `python docs/_check_profile.py --measure targets/martelli1496/signs_training.txt --drop-first`).
- `signs_heldout.txt`: lines L12-L15 (153 signs). **No longer held out:** decoded once on 21 Dec 2026 in the pre-registered
  test below (`frozen/cle64r/MESURE-H-2112.txt`). Do not use it as an untouched test again.
- The protocol was hashed by the contributor before any computation; the hashes are in `frozen/SHA256SUMS`.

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

## Prior work

The leaves were found by Daniel Bourdeau's page-by-page pass through Ginori Conti on 19 Dec 2026 (research/sweep_2026-12-19_ginori_conti_paging). The earlier attempts on c. 62r alone (issue #2794) are recorded under "What was tried" above. Searches of pull requests and issues for 11350-11353, 11356 and "martelli" found no other work on these leaves (21 Dec 2026). The cipher block of c. 64r was deciphered at the time: that reading is EXISTING, and here it is used only as key material.

## Key

The system is a letter cipher with homophones (Greek-like and Latin signs) and code words written as ordinary words (codewords.md). `key.tsv` gives each value with its source:

- c. 64r: the cipher block aligned with the clear of the time ("io so chosa", "vuole", "lo stato", "per", "animo", "prosperando", "fiero", "diavolo", "liva").
- c. 54r: the gloss "ha molto tentato" aligns sign for sign with its run (14 of 14).
- c. 62r training lines (L02-L11, L16-L21): values completed by sense (Liuorno twice, Fabritio three times, landare, honore, pareua, Napoli, beneficii, alla chiesa).

The key used for the measurement is frozen as `frozen/cle64r/KEY.tsv`. After the measurement two values were changed from new evidence: T = e (frozen: r), and Q = r (q with a crossed or hooked tail, separated from q = e in transcription pass C). Words that depend on them count as probable.

## Measurement

The protocol is in French and frozen byte for byte: `frozen/PREREG.md` (19 Dec 2026), `frozen/AVENANT-1-PREREG.md` (pass B) and `frozen/AVENANT-2-PREREG.md` (key and reductions, 21 Dec 2026). Hashes are in `frozen/SHA256SUMS`. Lines L12-L15 of c. 62r (153 signs) were held out from 19 Dec 2026. They were not decoded or counted before the single run; since then they are decoded and no longer held out.

- The criterion was lexical cover of the decoded held-out lines (lexmeasure.py: repository Italian lexicon, words of 4 letters or more), at 0.55 or more and at least 0.20 above the best of 200 keys with shuffled values.
- The result was a cover of **0.646**, against a best control of 0.322 (mean 0.145). It passed. The output is in `frozen/cle64r/MESURE-H-2112.txt`.
- The gate on the training lines before the run was 0.5577, just above 0.55.

Deviations from the protocol:

- The key was tuned on the training lines by sense.
- Reductions R3 (oo -> one sign) and R4 (q3 -> one sign) were chosen on the training lines.
- The freeze was local only: the manifest did not leave the machine before the run.

`frozen/scripts/lexmeasure.py` differs from the hashed file (SHA-256 b5a46cd7…) by one line only: the path of the repository clone (`CS`). With it, `python -I frozen/scripts/measure2.py measure` (run from `frozen/`) reproduces the published output on this repository: lexicon 20,620 words, SHA-256 prefix c24b3739, S_H 0.6463.

The lexicon is built by a glob over other folders of `targets/`, so the score reproduces only while those files do not change. The 20,620 words are therefore frozen in `frozen/lexicon/lexicon_20620.txt` (hash in `frozen/SHA256SUMS`, README beside it). `python3 -I frozen/scripts/replay_frozen_lexicon.py` replays the gate and the single measurement from that file alone (S_T 0.5577, S_H 0.6463, best witness 0.3224); `--compare-live` says whether the glob still gives the same set. `measure2.py`, `lexmeasure.py` and the key are unchanged.

## Readings (decoded, not read)

- c. 62r (`c62r/`): transcription pass C, decryption, and a reading draft. Of 160 cipher words, 80 are read, 35 probable, 2 restored and 43 unread: 50% strict, 73% with probable and restored words. The former held-out lines read best: 28 of 36 words are sure, 32 with the four probable ones. They tell of "ducati trentacinque mila et la chasa" given by the pope "di chontanti", of "cento milia", of a census that "se è scoperto", and of a brief that the pope "scriveva alla reina dove tutto questo si conteneva, che capitò alle mane del re". Elsewhere: Fabritio (three times), re Alfonso, del papa, alla chiesa, che la reina, chastello nuovo, e dispensato, devoluto alla, benefitii, stanno di male voglia, ha male animo, pareva alli amici vostri, tenere pratiche segrete, s'a Napoli, l'andare a Livorno … Livorno è perso (the siege of Livorno, Oct 1496).
- c. 64r: the clear of the time; see `frozen/cle64r/PAIRES-64r-54r.md`.
- c. 54r (`c54r/`): run 2 is glossed "ha molto tentato" (EXISTING) and decodes to it; run 5 decodes "del reame". The other runs are not read.
- c. 60r (`c60r/`): decodes in part ("e venuto…", "volentieri"). Not read.
- c. 49r (`c49r/`): decodes in part ("secreto", "molto"). Not read.
- The transcriptions of 60r, 49r and 54r are single passes by an AI agent on the public images, with doubtful signs marked `?` (French headers).

## Transcription doubts

Pass B doubts as recorded in issue #2794 (o/a, x/v, F/v, H/J, K/x; review sheet doubts o/ɑ, Ħ/Ħ/, λ/x, ω/ϖ) stay open on the 1003 px image. The doubtful signs are listed for a review sheet that has not been built. One question asks about the shape of a sign itself; another asks about a mark next to it, such as the tail of q:

- q against Q (tail plain, or crossed / hooked);
- "oo" (σ+o) against one sign;
- ɑ against σ (stroke above);
- the value of T;
- ε against ξ (54r t, 64r i);
- f against ϕ (54r n, 64r m);
- F at L04;
- λ against ω at L09;
- the Latin capital D of 49r and 54r;
- the barred Λ of 60r and 54r;
- p of 62r (= n) against ρ of 64r (= r);
- ϛ against c.

## Remaining gaps

- c. 62r: 43 words unread (L02, L06, L07 mostly). Blocker: workable. Re-transcribe with q/Q and ɑ/σ split, then read again; a review sheet of the doubts above.
- c. 49r, 54r, 60r: second transcription and reading. Blocker: workable.
- Code words probo, piombo, comparitione, irregularita, Conlegparetoe: blocked; no gloss found.
- Image resolution: one size only on Teca (about 10 px per letter). Blocked from outside; a reproduction from the BNCF was not ordered.

## Escalation

- [x] siblings: cc. 49r (11350), 54r (11351, glossed), 60r (11352) and 64r (11353, deciphered below) of 29.91.e, found
  19 Dec 2026, compared with c. 62r on 21 Dec 2026: same sign set; see Key
- [x] clear-pages: the clear sister letters c. 61r and c. 63r used for cribs (negative)
- [x] known-keys: the key sheets of Ginori Conti 29.114.a, including the c. 14r "Nihil importantes" signs (negative)
- [ ] print: no edition of the Martelli-Bonsi letters searched
- [x] key-rebuild: homophonic annealing with a calibrated control (negative); a solver with a no-repeat-at-distance-2
  constraint, real Italian 4-gram statistics and dU / iM / LD as single units is the contributor's next step
- [x] retry: sibling key material used on 21 Dec 2026 (Key, Measurement)

## Credits

Brice Dudout directed the work. Transcription, key, measurement and write-up are by Claude Opus 5.5 agents (Anthropic) run by him. An earlier independent transcription of c. 62r was made by Claude Fable 5.2 (Anthropic) via the API (issue #2794). Daniel Bourdeau supplied the leads: 11297 from the Internet Culturale sweep (18 Dec 2026) and 11350-11353 from the Ginori Conti paging sweep (19 Dec 2026). The decipherer and glossator of the time are anonymous.
