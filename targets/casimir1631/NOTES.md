# Count Palatine Johan Casimir (Stockholm) to Gustav II Adolf, 1631-1632: two-digit letter cipher with a nomenclator (catalogue 5436, 5437, 5392, 5348, 5349)

Status: in progress (decoded, not read: the proposed polyphonic table is not established and the decryptions do not read
without sense-correction; see "Checked here")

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

## Remaining gaps

- the two-digit table, polyphonic or homophonic - blocker: not-attempted; align the glossed and bare copies of 5 March 1632
  (frames 162-169) and test the table on them
- the nomenclator groups he lists as open (270, 293, 295, 393, 401, 428, 483, 581, 645, 681, 1021, 1211, 1299, 1326, 1327,
  1339, 1605 ...) - blocker: not-attempted; the 5 March gloss may value some

## Escalation

- [ ] siblings: the glossed 5 March 1632 copy (frames 162-169) not used as a test.
- [n/a] clear-pages: the letters are clear apart from the runs.
- [x] known-keys: the 1629 Casimir-Camerarius key does not fit (catalogue vetting).
- [ ] print: not searched.
- [ ] key-rebuild: open, see above.
- [ ] retry: after the gloss test.

## Transcription doubts

- none checked here: the transcriptions are his (two AI readers) and were not compared with the images in round 29; his own
  notes flag 4/9 confusions and blotted digits on 94L L17, 100L, 151L L5, L8, L12, L13.
