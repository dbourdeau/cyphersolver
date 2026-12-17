# Count Palatine Johan Casimir (Stockholm) to Gustav II Adolf, 1631-1632: two-digit letter cipher with a nomenclator (catalogue 5436, 5437, 5392, 5348, 5349)

Status: in progress (key recovered from adjacent plaintext (glossed duplicate of 5 March 1632), decoded, not yet read: the
polyphony is confirmed by the gloss, the held-out test of the key failed at 0.738; see the addendum of 9 Dec 2026)

Stockholm, Riksarkivet, *Skrivelser till Gustav II Adolf*, SE/RA/1133/1133.07/27 (image series R0002222, Public Domain
Mark). Letters of Johan Casimir, Count Palatine (Pfalzgraf Johann Kasimir of Zweibrücken-Kleeburg), from Stockholm, clear
French or German with dot-separated two-digit groups (letters) and three- and four-digit groups (words):

| catalogue | date | language | images | groups (measured, his transcription) |
|---|---|---|---|---|
| 5436 | 7 Mar 1631 | French | 93R-94R, second witness 95R-96R (his transcription from 94L) | 280 |
| 5437 | 20 Mar 1631 | French | 98R-100L, duplicate 100R-102R, postscript 102R-103 | 870 |
| 5392 | 18 Apr 1632 | French | 178R | 242 |
| 5348 | 21 Jan 1632 | German | 150R-151L, second witness 146R-147L | 383 |
| 5349 | 12 Mar 1632 | German | 173R | 52 |

Not the key of `casimir1629` (Johann Casimir to Ludwig Camerarius, BSB Clm 10382): the catalogue vetting tested the 1629
key on these openings and it does not fit (`research/sweep_2026-12-08_scans100_casimir/`). One key across the five
letters, as far as his table shows: one target folder.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1574, 9 Dec 2026**, with a Zenodo deposit
10.5281/zenodo.25003755 (CC BY 4.0; shared with issues #1572 Wrangel and #1573 Banér; downloaded 9 Dec 2026, SHA256SUMS
checked for the files copied). His gist could not be reached from here. Files in `contributor_kvant/`; the transcriptions
and his mechanical decryptions are split out per letter here (`transcription_<id>.txt`, `decryption_<id>.txt`), unedited.

## What he reports

A 27-group two-digit table (24-95) in which most groups stand for two or three unrelated letters (73 e/m, 36 e/t, 30 i/r,
32 o/t, 38 f/u/v, 44 b/k/x ...), "polyphonic", plus 14 nomenclator values (503 Fußvolck, 1200 Reuter, 884 l'Empereur, 885
Sa Majesté, 1607 the Little Toll ...; 8 graded probable by him). A polyphonic Viterbi decode scored by fr17/de17 beats
1,000 permutations of the polyphone tuples (z +5.19 to +11.95). His counts: 68.4%, 89.2%, 79.4%, 80.2% and 64.3% of words
read (sure + probable), "read in part".

## Checked here (round 29, 9 Dec 2026)

- **The decryptions do not read.** His mechanical output, before his sense-reading, gives for 5436 "cevi" (his ceci),
  "phievo", "pe mecond", "qesi", "orons", and for 5348 "vfo", "fvi", "ewsburg" (his Elsburg), "awwer" (his aller), "qte
  o?o". The words in his readings come from choosing, per occurrence, among two or three letters, then correcting by sense.
- **The test does not separate a true table from a fitted one.** A Viterbi that picks one of two or three letters for each
  occurrence will fit a language model on any text; permuting the tuples does not control for that freedom. A table where
  one group stands for unrelated letters (e/m, o/t, i/r) is not attested for this period as far as checked here, and needs
  outside evidence: a gloss.
- **There is a gloss to test it on.** The separate dispatch of 5 March 1632 in the same volume (frames 162-169) survives
  bare and in a partly glossed copy (`research/sweep_2026-12-08_scans100_casimir/candidates.json`). He says the
  table is shared by "the neighboring Relation 00107R and 00163"; no test against the gloss of that dispatch is reported. That is the next step.

Outcome: **not solved** (decoded, not read), key partial.

## Key recovered from adjacent plaintext (glossed duplicate of 5 March 1632), decoded, not yet read — Brice Dudout, 9 Dec 2026

Contributed by Brice Dudout (with Claude Opus 5.5 agents). Builds on Viktor Kvant's transcriptions and his polyphony hypothesis (issue #1574),
and follows the next step named in round 29: the 5 March 1632 dispatch in the same volume. No images are included.

**The glossed duplicate.** The 5 March 1632 dispatch survives twice: the bare original in Casimir's cipher (R0002222 frames 163-164) and a
"Doublet" (frames 166-168) enciphered in a *second*, nearly monoalphabetic two-digit cipher, over which a contemporary hand wrote the
plaintext of most runs. We transcribed both (`transcriptions/construction_0305_*.txt`), learned the Doublet's key from its glosses (61 values),
decoded the Doublet, and aligned the two copies word by word on the clear text (`scripts/align.py`, `alignment_0305_original_doublet.tsv`,
230 aligned cipher words).

**The polyphony is real.** The alignment gives one number for two or three letters, independently of Kvant's table:
27 = h/a (haupt = 27.27.38.29.32, haben = 27.27.35.36.64), 30 = i/r, 32 = o/t, 50 = a/d, 55 = l/s, 28 = b/g, 35 = b/i, 73 = e/m/r,
36 = e/t (vota = 82.39.36.27); words: 36.82.52.64.28.73.52.35.55.42.27.36 = evangelische, 85.30.55.52.73.49 = willen,
40.36.55.32.30.32.82.30.73.30.36.64 = restituiren, 38.36.29.64.61 = feind. Code groups seen in the same alignment: 1537 zu, 1590 in/zu,
749 and 796 Haus, 1108 Österreich, 1206 Reich, 1244 Schweden, 543 and 500 Frankreich, 885 König, 754 halten, 227 assistentz, 278/328 Bayern
(single or double occurrences, by alignment, not checked one by one).
Key `key_k4.tsv` (23 numbers): K1 from equal-length aligned words, K2 by DP alignment of unequal words, then five values read on construction
words only (38 f, 52 a, 73 r, 29 i, 36 t). Numbers 13, 33, 34, 48, 56, 63, 94, 95 and most codes remain without value.
Calibration on the construction letter: 0.914 of words of >= 3 groups readable (controls max 0.406).

**Held-out test: FAIL.** Pre-registered (`verification/PREREG-C1632.md`, frozen hashes timestamped by DigiCert 2026-12-09 19:03:58 GMT;
blind transcriptions frozen 18:58:04 GMT before any decoding). Two independent blind transcriptions of 5436, 5392, 5349, 5437 and 5348 by
four fresh agents (agreement 93%), mechanically arbitrated (`transcriptions/heldout_*`). Metric: share of enciphered words of >= 3 groups with
at least one polyphonic reading in a French + German lexicon (sha256 e33e76b0…, 178,075 forms, not copied here), against 200 keys with the
letter sets permuted (same freedom). Result: **S = 0.738** (5348 0.809, 5349 1.0, 5392 0.471, 5436 0.842, 5437 0.691; 160 eligible words,
94 excluded for unknown numbers or '?'), controls max 0.275, margin +0.463 → **FAIL** on the 0.85 bar (margin bar passed). These five letters
are now spent as a test for this key. The French letters lose most: the key was learned on one German letter, and French needs values
(c, f, p, v, q, x) that it hardly attests.

**Decodings** (`decoded_k4_heldout.txt`): each word gives every lexicon reading (at most three) or its letter-set pattern; e.g. 5436
55.32.52.61.50.32.55 = soldats, 52 50.38.36.39.73.64.73 = l'automne. These are decoded, not read; no fraction read is claimed.

Remaining: values for the French letters (a French glossed copy, or Kvant's 5 March readings checked on the gloss); the code groups;
a fresh held-out passage for any future key (the R0002222 volume has more Casimir dispatches not yet transcribed).

Declared deviations: the lexicon includes the clear text around the cipher in the held-out letters; Kvant's transcriptions and the failed
casimir1629 decode of 5436 were seen by the coordinating agent only, not by the transcribers, and K1-K4 were built without them.
Scripts keep the local paths of our working machine.

## Round 32 (9 Dec 2026): the 5 March 1632 parallel (PR #1636)

Files: `contributor_kvant/r31_2026-12-09/` (`casimir_5mar1632_parallel_proof.md`, `casimir_5mar1632_frozen_test.tsv`).

- **The two copies.** Images R0002222_00163 and 00167 opened here (IIIF, 2600 px). 00163 left is the bare original in this
  system; 00167 left is the "Doublet" in a separate two-digit cipher with a German gloss of the time. The same sentence
  stands in both: 00163L "Wie das 61.30.36, 36.82.52.64.28.73.52.35.55.42.27.36 ... zuforderst für 61.36.30.32,
  27.27.38.29.32 1590, 754, und dem 1206.1244 28.73.28.36.64 50.52.52.36, 38.36.29.64.61. 1537" against the gloss on
  00167L "die evangelische ... dero haubt zu halten ... Königs Schweden gegen alle feind". So the glossed doublet is a
  plaintext of the bare copy, from outside the five letters, as he says.
- **His frozen table on it** (recomputed here from `gustav2adolf_all3_keys.json`, the Zenodo v1 file deposited before
  this test was proposed): of the 88 letter tokens in his 32 aligned words, 84 have the gloss letter inside the code's
  frozen set (u/v folded). A random letter would fall in the sets about 10 times in 88 (German letter frequencies over
  the same sets). The table's sets are far from random on a text they were not built from.
- **What it shows about polyphony.** In the same sentence one code stands for unrelated letters: 30 is *i* in die,
  liga, viel, evangelische and *r* in dero, under; 32 *o* in dero, *t* in haubt; 50 *a* in alles, liga and *d* in des,
  das; 27 *h* and *a* in haubt. These rest on the doublet's gloss, not on a fitted table, so the polyphony is now
  supported from outside. Two corrections to his summary: his frozen set for 52 is {l, w}, not {a, l} (the *a* of
  evangelische, 00163L line 10, is one of his four misses), and 29 is {p, c} in the frozen table but *b* in haubt and
  *i* in feind (two more misses).
- **Not a held-out measure.** His 84 of 88 counts a hit when the gloss letter is anywhere in the code's polyphone set,
  so it picks among the sets after the fact; it shows the sets contain the right letter, not that the table predicts the
  letter, and it is not a held-out score. Brice Dudout's K4 key (PR #1638, integrated separately) was built from this
  same 5 March pair, so the pair cannot serve as an independent test of K4 either.
- **Limits.** The 32 words were chosen by him; whether misses were left out of the alignment cannot be told from the
  file. The test is a set test: it shows the right letter is among the code's values, not which one a reader picks in a
  bare letter. Nothing was frozen in the repository before it was measured (README, held-out tests): it stands as his
  result, with the Zenodo date as the proof that the table came first.
- **Readings.** The five letters are still not counted: no marked reading file was sent, and the decryptions of 5436 and
  5348 still need sense-correction to give his words. State unchanged: decoded, not read.
- **Next step.** The doublet gives far more than 32 words: aligning the whole of 00163-00164 with the glossed doublet
  00166R-00168R gives every code's letters from a text of the time (key recovered from adjacent plaintext), and a marked
  reading of the five letters with that table could then be counted.

## Round 37 (10 Dec 2026): group table from the whole 5 March alignment, coverage of the five letters, R0002222 paged (issue #1574, item N9)

Files: `round37/group_table.py` (own code), `round37/group_table_0305.tsv`, `round37/coverage_five_letters.tsv`.

- **Group table.** From the whole alignment file of the 5 March 1632 pair (`alignment_0305_original_doublet.tsv`: the bare
  original 00163-00164 against the glossed Doublet 00166-00168, 230 aligned entries), every aligned word whose original has as
  many letter groups as the Doublet word has letters (76 words; 46 unequal or with an unread group left out) gives one letter
  per group. 23 letter groups get values, with counts: e.g. 36 e:45 u:3 i:2 ..., 30 i:16 r:13 ..., 32 t:11 o:7, 50 a:12 d:7,
  55 s:12 l:6, 27 h:12 a:6, 73 e:23 m:3, 64 n:25. The two-and-three-letter groups of K4 and of Kvant's frozen table come
  out again from a count that takes no choice; the single stray letters in some rows (27 n, t, u ...) are misalignments
  of the equal-length rule, not values. 60 word codes are met in the alignment with their gloss or Doublet decode (227
  assistentz, 543 Frankreich, 1244 Schweden ...). Numbers 13, 33, 34, 48, 56, 63, 94, 95 do not occur in it, and the German
  text gives no French letters (c 4 times, p 4, no f, q, x; v folded with u).
- **The five letters against it** (his transcriptions; a cipher word is a run of groups between clear text, so it can
  hold more than one plaintext word). Most letter groups have a value (5436 250 of 255, 5437 815 of 835, 5392 225 of 227,
  5348 334 of 346, 5349 49 of 49); the missing ones are 34, 48, 63, 94, 95 and groups he marks unread. What stops a count is
  the word codes and the polyphony. Cipher words touched by a group with no value or by a word code the alignment does
  not give: 5436 24 of 74, 5437 45 of 182, 5392 16 of 56, 5348 39 of 101, 5349 2 of 14. So even if every polyphonic choice
  were right, the strict count is at most 50 of 74 (68%), 137 of 182 (75%), 40 of 56 (71%), 62 of 101 (61%) and 12 of 14.
  **Key insufficient** for a count by the read bar: no marked reading of the five letters was made, because with
  a third to a quarter of their words on codes no gloss gives, any reading would rest on sense alone; and every word in a
  polyphonic group is a choice that the held-out test (0.738) did not support.
- **R0002222 paged** (all 227 images at 700 px, contact sheets of 24). At that size the interlinear gloss of 00166-00168
  shows only as dense, dark pages; no other page looks like them. 00105-00106 (dense) opened at 2,000 px: a clear German
  memorandum, no cipher. No French glossed copy found; a gloss over short runs in a French letter would not show at this
  size, so the search is not exhaustive. The volume runs 1629 (from 00003) to 1632 (from 00145); many letters of 1629-1631
  are in clear French.

## Remaining gaps

- the five catalogued dispatches: decoded with K4 (letter sets), not read; held-out test 0.738 against the 0.85 bar
  (Dudout); round 37: cipher words touched by an unvalued group or an ungiven word code 24 of 74 (5436), 45 of 182 (5437),
  16 of 56 (5392), 39 of 101 (5348), 2 of 14 (5349), so the strict count cannot pass 61-86% with this key; no marked
  reading - blocker: workable; a key with French values and the word codes, then a fresh held-out passage (these five are
  spent for K4)
- values for the French letters (c, f, p, q, v, x hardly attested in the German construction letter) and numbers 13, 33,
  34, 48, 56, 63, 94, 95 (none occurs in the 5 March alignment, round 37) - blocker: workable; R0002222 paged at 700 px in
  round 37 with no French glossed copy seen; a page-by-page look at full size, or Kvant's 5 March readings checked on the
  gloss, remain
- the nomenclator groups not met in the 5 March alignment (60 codes are met there, round 37 `group_table_0305.tsv`; the
  five letters use many others: 270, 293, 295, 393, 401, 428, 483, 581, 645, 681, 1021, 1211, 1299, 1326, 1327, 1339,
  1605 ...) - blocker: workable; another glossed dispatch of Casimir's would give them

## Escalation

- [x] siblings: the glossed Doublet of 5 March 1632 (frames 166-168) aligned with the bare original (163-164): polyphony
  confirmed, key K4 (Dudout, 9 Dec 2026). Kvant tested his frozen v1 table on the same pair (PR #1636, filed separately).
  R0002222 paged at 700 px in round 37: no other glossed copy seen. Kvant's frozen table tested on the same doublet (round 32,
  his alignment, recomputed here).
- [n/a] clear-pages: the letters are clear apart from the runs.
- [x] known-keys: the 1629 Casimir-Camerarius key does not fit (catalogue vetting).
- [ ] print: not searched (Rikskansleren Axel Oxenstiernas skrifter och brevväxling, Gustav II Adolf's received letters).
- [ ] key-rebuild: K4 from one German letter; French values open.
- [ ] retry: after a French key or new gloss.

## Transcription doubts

- none checked here: the transcriptions are his (two AI readers) and were not compared with the images in round 29; his own
  notes flag 4/9 confusions and blotted digits on 94L L17, 100L, 151L L5, L8, L12, L13.
- Dudout's blind transcriptions of the five dispatches (two per letter, four agents, 93% agreement) were arbitrated
  mechanically (`transcriptions/heldout_arbitrated.txt`); the divergent groups were not checked on the images by a person.
