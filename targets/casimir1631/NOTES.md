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

## Remaining gaps

- the five catalogued dispatches: decoded with K4 (letter sets), not read; held-out test 0.738 against the 0.85 bar -
  blocker: not-attempted; a key with French values, then a fresh held-out passage (these five are spent for K4)
- values for the French letters (c, f, p, q, v, x hardly attested in the German construction letter) and numbers 13, 33,
  34, 48, 56, 63, 94, 95 - blocker: not-attempted; look for a French glossed copy in R0002222, or check Kvant's 5 March
  readings on the gloss
- the nomenclator groups he lists as open (270, 293, 295, 393, 401, 428, 483, 581, 645, 681, 1021, 1211, 1299, 1326, 1327,
  1339, 1605 ...) - blocker: not-attempted; about 20 code groups were valued by the 5 March alignment (Dudout), not
  checked one by one

## Escalation

- [x] siblings: the glossed Doublet of 5 March 1632 (frames 166-168) aligned with the bare original (163-164): polyphony
  confirmed, key K4 (Dudout, 9 Dec 2026). Kvant tested his frozen v1 table on the same pair (PR #1636, filed separately).
  The rest of R0002222 (more Casimir dispatches) not paged.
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
