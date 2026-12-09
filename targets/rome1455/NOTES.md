# Four cipher letters from Rome to Francesco Sforza, May-October 1455, read with Prabal Gupta's R5523 key (ASMi cart. 1598; catalogue 2632, family E of catalogue 1311)

Status: in progress. Read in part, 649 read of 743 total cipher words (87.3%, an upper bound: see Review) with Prabal Gupta's R5523 key, tested unchanged on these letters first (Andrew Beling with AI agents, PR #1621). Not written up: under the 95% bar, and the gaps at two-valued signs are open codes, not outside blockers; ASMi Potenze Estere, Roma, cart. 41-42, which may hold clear copies, has not been looked for online.
Key state: recovered (Prabal Gupta's R5523 key; 20 values added or corrected here after the frozen test, graded).

Family E of `targets/sforza1598` (catalogue 2632: R5520, R5523, R5535, R5537, R5541; grouping by Daniel Bourdeau, 14 Nov 2026).
R5523 stays in `../sforza1598/outside_prabal-rje_2026-11-19/` with Prabal Gupta's key and reading (pull requests 825
and 929; Daniel Bourdeau's review: two thirds in sentences). This folder adds the other four letters of the family.
Whether R5523 should move here too (one key, one entry, as for families B and C) is the maintainers' decision.

## Documents
Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598, via DECODE (scans of about 1,800 px width;
DECODE status N/A). Clear text only in the address and the subscription.

| DECODE | cart. 1598 no. | date line (read in cipher) | signs |
|---|---|---|---|
| R5535 | 61 | Rome, 6 May 1455 (".vi. maii ... M.CCCC.LV.") | 605 |
| R5537 | 63 | [Rome], 7 or 17 May, "presente" [anno], so [1455] | 630 |
| R5520 | 46 | Rome, 10 July [1455] | 950 |
| R5541 | 67 | Rome, [day not read] [Oc]tober [1455] (month read with two letters supplied: "d'[o]cto[b]re") | 1,257 |

Sign counts: `test/sign_counts.json` (positions in `transcription_*.txt`, damage marks included).

## Writer, recipient, date
Recipient: Francesco Sforza, duke of Milan ("Illustrissime princeps" on R5537; "la S.V." throughout). Writer: not named
in the cipher or the clear subscriptions ("Dominationis Vestre servus fidelis", "servus fidelissimus", R5541
"Eiusdem(?) servus fidelissimus"); the same hand and key, writing in the first person from Rome. Nicodemo Tranchedini
da Pontremoli was Sforza's ambassador at Rome in spring 1455 (Pastor, History of the Popes, Calixtus III), and a
"bishop of Novara, Milanese ambassador at Rome" wrote on 4 July 1455 (Calendar of State Papers, Milan, 1385-1618): both are
candidates, neither is shown. Year: R5535 gives 1455 in cipher; the other three share the people and the affair
(Jacopo Piccinino and the Church's pay; the Sforza-Aragon marriages of 1455) and are dated 1455 by inference.
"El conte Iacomo" in R5535 is taken to be Jacopo Piccinino by inference: R5537, R5520 and R5541 spell "Iacobo/Iacomo
Picenino", and the bishop of Novara's despatch from Rome of 29 June 1455 calls Piccinino "el conte Iacomo" (Pastor,
Ungedruckte Akten I, 1904, no. 34).

## Cipher and key
Homophonic substitution, about 60 sign shapes (geometric and letter-like: divide-like bars with one dot, infinity,
omega, pi, beta, barred and capped loops, crossed q and p, 8 with an X above or a stroke through), with nulls,
abbreviation points (".S.V." = la Signoria Vostra), and in R5537 and R5520 thin strokes between words. Sign labels
are those of `test/SIGNS.md` (made blind on R5535/R5537 and extended on R5523, R5520, R5541; additions in
`test/SIGNS_ADDED_A.md`, `test/SIGNS_ADDED_B.md`).

Key: Prabal Gupta's R5523 key (recovered by him from the ciphertext alone, 16-19 Nov 2026). His labels are page-local,
so they were carried to shapes: a blind reader transcribed R5523 in our sign list and `test/map_labels.py` aligned that
transcription with his rows (45 shapes; value purity 0.88 or more for every shape with 8 or more tokens except q+, 0.69).
The blind R5523 transcription with this shape key gives 510 of 537 letters of his decode (0.95).
`key.json` holds the frozen key and, apart, the 20 values set after the test (`post_freeze`, each graded sure,
probable or guess against all its occurrences in the four letters, and checked again with the language model: gl = r
and p = t are guesses, 2 = b probable) and the probable second values (`second_values`).

## How it was read
1. **Frozen transfer test, R5535 and R5537** (`test/PROTOCOL.md`; manifest stamped by DigiCert RFC 3161, 9 Dec 2026
   11:13:27 GMT, before any decoding). Two transcriptions of each letter (the second blind), all 114 differences settled
   on enlarged crops of the image. Score: letter 4-gram log probability; null: 1,000 keys with the values shuffled among
   the shapes; pass mark written first: beat all 1,000 and reach the null mean plus half the R5523 control's gap.
   R5523 control -2.51 (null mean -4.55, max -3.96); **R5535 -2.97, null max -3.85, z 9.3: pass; R5537 -2.67, null max
   -3.88, z 9.8: pass**. The frozen decode alone gives continuous clauses and names; letters it does not give are in brackets:
   "Antonio da Pesoro el [q]uale insta [...] per far[e] condure el conte Iacomo al soldo de la C[h]iesia" (R5535);
   "tentass[e] pratica con Iaco[b]o P[.]iceni-no" (R5537); "secretario d[e]l re d'Ara[g]ona s'andato [q]ui da lui
   adciò che 'l papa non facia" (R5520); "de non [h]auer[e] Iac[o][b]o Picenino ne le so terre" (R5541).
2. **Addendum, R5520 and R5541** (`test/PROTOCOL_ADDENDUM_R5520_R5541.md`; stamped 12:52:45 GMT, before decoding).
   Two blind transcriptions (agreement 0.889 and 0.898), all 236 differences settled on the image by a third blind
   reader. Same key unchanged: **R5520 -2.67, null max -3.94, z 11.1: pass; R5541 -2.56, null max -3.93, z 11.7: pass**.
   With the values found after the first test (rule C, a held-out test of them on these two letters): R5520 z 17.8,
   R5541 z 18.2 (`test/RESULT_add1.json`).
3. **Reading.** A first reader read R5535 and R5537 (`test/READING_first_reader.md`); a second reader read all four from
   the decodes and compared (disagreements settled in favour of the reading that keeps closer to the signs); a third
   step checked every reading line against the settled signs with the listed values (no unmarked change left).
   All readers are AI agents (Claude Opus 5.5); no person has read the letters.

Scores are from `test/transfer_test.py` and `test/transfer_test_addendum.py` as run in the work folder; the language
model was built from the Morosini 1588 plaintext already in this repository (`targets/morosini1588/plaintext_by_record.txt`) and Manzoni's I promessi sposi (Project
Gutenberg 45334, not shipped), SHA-256 19a3787d...c6c1 and 4cdd962f...3612. `python targets/rome1455/test/verify_freeze.py`
checks every frozen file against its manifest; `python targets/rome1455/test/replay.py` reruns every step from the
shipped files and compares the outputs (`test/README.md`). The shipped `test/transfer_test.py` differs from the frozen
file (SHA-256 60193f14...8288) only in lines 7-8, the corpus paths, which were absolute paths on the machine where it ran.

## Read share
Words (repository rule: a word with a supplied or changed letter, a doubtful word and each unread word are holes;
values of `key.json`, frozen or graded, count as the key): R5535 108 of 127 (0.850), R5537 103 of 123 (0.837),
R5520 186 of 209 (0.890), R5541 252 of 284 (0.887); all four 649 of 743 (0.873). `count_words.py` reproduces
`COUNTS.json`. Letters given by the frozen key alone, by layer (`test/read_share.py`, `test/READ_SHARE.json`):

| | frozen key | + post-freeze values of the first round | + all graded values |
|---|---|---|---|
| R5535 | 0.738 | 0.812 | 0.855 |
| R5537 | 0.796 | 0.880 | 0.893 |
| R5520 | 0.816 | 0.871 | 0.908 |
| R5541 | 0.823 | 0.871 | 0.898 |

## What the letters say
- **R5535**, Rome, 6 May 1455: the marquis of Ventimiglia and Antonio da Pesaro have arrived; Antonio presses to have
  Count Jacopo Piccinino taken into the Church's pay; Piccinino wants nothing but to meet the Duke's men-at-arms; the
  Catalans hope to make themselves lords of Italy; the Duke should stay on guard.
- **R5537**, [Rome], 7 or 17 May [1455]: the Duke might secretly open talks with Piccinino, whose affairs are going
  badly, through Antonio da Pesaro; plots can be laid every day against his state and his sons.
- **R5520**, Rome, 10 July [1455]: the Pope is ruled by the Camerlengo and the King of Aragon's secretary, who with
  the Venetians' consent work to have Piccinino hired by the Church as a standing adversary of the Duke and keep the
  Duke's and the Florentines' troops from moving; if Siena comes to terms with Florence, those troops should openly
  feign attacks on Piccinino to expose the fraud.
- **R5541**, Rome, October [1455]: the Venetians at Rome resent the Duke's marriage alliance with the King of Aragon,
  will begin the war within eight months if the King lives, seek a pact with the King of France and passage through
  Savoy; messer Pietro da Vicenza, a courtier, and the bishop of Pavia are named as sources.

## Prior readings and editions
R5520 and R5541 were decoded first by Prabal Gupta, from the ciphertext alone, with a key he fitted to each page
(`../sforza1598/outside_prabal-rje_2026-11-19/r5520.md`, `r5541.md` and `key/`, pull requests 825 and 929). His public
pages (github.com/prabal-rje/branicki-1757, `sforza-160-records/records/r5520.md`, `r5541.md`) give a gloss and a partial
English text of both: for R5520 the King of Aragon's secretary, "Iacomo Picenino" in the Church's pay, the Florentines
and "At Rome, the [tenth?] of [July?]"; for R5541 the Venetians, messer Petro, the King of Aragon, eight months to war,
the King of France and the duke of Savoy. What this folder adds for these two letters: one key for the whole family,
tested unchanged; a word-divided reading line by line; the Camerlengo, the marriage alliance, Pietro da Vicenza and
the bishop of Pavia; the date of R5520 read in full. His decodes and pages were not used in our transcription, test or
reading. For R5535 and R5537 no earlier decipherment was found: none on the leaves, none in DECODE (status N/A), none in
this repository or on Prabal Gupta's pages. Searched for print
(9 Dec 2026): Pastor (Calixtus III chapter: Nicodemo da Pontremoli's despatches of March 1455 quoted, nothing of May-
October); the Calendar of State Papers, Milan (England-related items only); web searches for editions of the Milanese
despatches from Rome of 1455 and for Antonio da Pesaro with Piccinino. Pastor, Ungedruckte Akten zur Geschichte der Päpste I (1904):
it prints the bishop of Novara's despatches from Rome of 2 and 7 March, 20 April and 29 June 1455 and Calixtus III to
Giovanni Ventimiglia, 9 July 1455 (ASMi, Potenze Estere), none of them these letters. Not seen: P. Margaroli,
Diplomazia e stati rinascimentali (1992; it ends with the Italian League of 1455), and F. Senatore's guide to the
correspondence of Calixtus III. A clear copy or chancery decipherment may survive in ASMi, Carteggio
Visconteo-Sforzesco, Potenze Estere, Roma, cart. 41 (1454 - June 1455) and 42 (July - November 1455): not checked.

## Remaining gaps
- Unread or doubtful words in all four letters (94 holes of 743 words), mostly where a sign has two values (s c/h,
  u a/h, bt s/l, q o/b, p t/o) or no value (y, single shapes) - blocker: open-codes.
- Dates: the day of R5537 (vii or xvii) and of R5541 (one unclear sign) - blocker: illegible.
- The writer's name and the year of R5537, R5520, R5541 - blocker: needs-physical-access (ASMi Potenze Estere, Roma,
  1455, and the editions named above).

## Escalation
- [x] siblings: R5523 (Prabal Gupta's key letter) used as the key source; the other family-E records are these four
- [x] clear-pages: none on the leaves (clear text only in the addresses and subscriptions)
- [x] known-keys: Prabal Gupta's R5523 key applied unchanged and tested (two frozen tests, RFC 3161)
- [ ] print: Pastor, Ungedruckte Akten I and CSP Milan searched; Margaroli (1992), Senatore's guide to the Calixtus III
  correspondence and ASMi Potenze Estere, Roma, cart. 41-42 (1454 to November 1455) not seen
- [x] key-rebuild: 20 values added or corrected after the tests and graded (key.json post_freeze)
- [ ] retry: the three settled signs a later blind check found probably wrong (R5537 L06, R5520 L01, R5541 L19) are
  left as frozen; to re-decode with them, and with the two-valued signs regraded word by word
- Open: whether R5523 moves into this folder (one key, one target) is decided at write-up.

## Transcription doubts
- y (R5535-R5541, 9 tokens) - read: r, u or o by context; checked: image, decode, transcription; probably two or three
  look-alike shapes the scans do not separate.
- bt and bx (all letters) - read: as settled; checked: image, transcription; the closest pair in the sign list.
- w and oo (all letters) - read: as settled; checked: image, transcription; both i in the key, so no reading depends on it.
- R5535 L07 and L11, R5537 L02 and L07, R5541 L14 and L17 - read: "#" or "?" where holes, stains and a paper patch hide a
  sign; checked: image.
- A later check of sampled lines against the image (a further blind reader) found three places where the settled
  sign is probably wrong; the transcriptions are left as frozen: R5537 L06, the "o" after "s" in "machinare" is
  probably s (both o's under one stroke, so "cc" = ch and no supplied h); R5520 L01, the "1" after "w" is a thin slanted
  stroke, probably the divider sl ("che qui | [...] usa"); R5541 L19, the last sign is probably e (= o), giving
  "vescovo" without the p = o second value.
- Every other difference between the two readers: settled on the image, listed in `test/SETTLEMENT_*.tsv` and
  `test/settleAB_*_decisions.tsv`.

## Review (maintainer, round 31, 9 Dec 2026)
- Integrated from PR #1621 (Andrew Beling, ajbeling, with AI agents). Both RFC 3161 replies (`test/MANIFEST.tsr`,
  11:13:27 GMT; `test/MANIFEST_add1.tsr`, 12:52:45 GMT) verify against their manifests with OpenSSL ("Verification:
  OK"), and `test/verify_freeze.py` reports 0 differences. The tests are not in `tools/holdout/` form (`check.py` finds
  no result to check). The order of stamp and decoding rests on the stamps plus the contributor's record.
- The read share counts words that rest on post-freeze values graded probable or guess (2 = b, k^ = g, gam/gam^ = t,
  B^, a, H, phi probable; gl = r and p = t guesses) and on the probable second values (s = h, u = h, bt = l, q = b,
  p = o, dd = p) as read. Under README Conventions a probable value is a hole. The transcriptions hold about 110 tokens
  of the probable/guess-graded signs in the four letters (35, 20, 15, 39 in R5520, R5535, R5537, R5541; sign 2 is also
  counted where it stands with o for u/v, so this overstates), plus the second-value tokens, so 649 of 743 (0.873) is an
  upper bound. `count_words.py` should mark those words before the share is final.
- Outcome method kept: read after matching with key from external sources (Prabal Gupta's key, recovered from the
  ciphertext of the sister letter R5523, had not been connected with these four letters). Prior art: Prabal Gupta's
  page-fitted decodes of R5520 and R5541 (PRs 825, 929) predate this work; stated above and in the profile credits.
- Images (DECODE) were not opened at review.
- Status set to in progress (see the head of this file).
