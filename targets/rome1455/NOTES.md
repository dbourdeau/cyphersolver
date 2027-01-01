# Five cipher letters from Rome to Francesco Sforza, May to November 1455, in Prabal Gupta's R5523 key (ASMi cart. 1597 and 1598; catalogue 2632, family E of catalogue 1311)

Status: **read in part, open avenues** (31 December 2026). 851 of 1023 cipher words (83.2%): 584 of 743 in the four letters below and 267 of 280 (95.4%) in R5424, which is read. No letter is under 74%.
Key state: recovered (Prabal Gupta's R5523 key; 20 values added or corrected here after the frozen test, graded).

Family E of `targets/sforza1598` (catalogue 2632: R5520, R5523, R5535, R5537, R5541; grouping by Daniel Bourdeau, 14 Nov 2026).
R5523 stays in `../sforza1598/outside_prabal-rje_2026-11-19/` with Prabal Gupta's key and reading (pull requests 825
and 929; Daniel Bourdeau's review: two thirds in sentences). This folder adds the other four letters of the family.
Whether R5523 should move here too (one key, one entry, as for families B and C) is the maintainers' decision.

## R5424, added 31 December 2026

Archivio di Stato di Milano, Carteggio Sforzesco, cart. 1597 no. 124 (DECODE R5424), Rome, 26 November, no year. Until now in catalogue 2401. Transcription, key, reading and translation by Mikael Hammarlind, with an AI agent, issue [#5798](https://github.com/dbourdeau/cyphersolver/issues/5798), CC BY 4.0.

- He found the key from this letter alone: homophonic annealing, 11 of 16 runs with the same key; split in half, 584 of 586 and 557 of 591 signs come out right (his figures). In the review 36 of his signs could be paired with ours by the written shapes, and all 36 have the same value. The pairing was made with the values in view, but 36 of 36 leaves no real doubt. So two people found one key from two letters: Prabal Gupta first, from R5523 (November 2026), and Mikael Hammarlind from R5424.
- Count: 267 of 280 words. The contributor has 269; *intelligetia* and *uoglinno* are holes here, like his *pricipio*. The margin over 95% is one word. *pratanto, stasendo, potreue* and *possibele* are taken as spellings of the writer.
- Files: `transcription_R5424.txt`, `key_R5424.tsv`, `decode_R5424.py`, `decryption_R5424.txt`, `reading_R5424.md`, `translation_R5424.md`. `docs/_replay.py` works on this letter only; the other four are counted by `count_words_strict.py`.
- The writer does not give his name. He calls himself the Duke's subject and for five years secretary at the court of Rome. Catalans in power in Rome fit the time of Calixtus III (1455-1458); the other letters in the key, May to October 1455, speak for 1455. Not proved.
- Not checked: the DECODE image, the solver runs, Cerioni 1970.

Status then (10 December 2026, four letters): in progress. Read in part, 584 read of 743 cipher words by the strict count (78.6%; words resting on probable or guess values, or with a value-bearing or unvalued sign left out, are holes, `count_words_strict.py`), with Prabal Gupta's R5523 key, tested unchanged on these letters first (Andrew Beling with AI agents, PRs #1621 and #1685). Not written up: under the 80% of the open-avenues tier by 11 words and under the 95% bar; the probable values rest on these four letters only: none of the 208 Sforza key records of ASMi cart. 1591, 1597 and 1598 on DECODE carries this family's alphabet, and the four unsorted letters next to these in cart. 1598 are in other ciphers (planned and stamped tests, 10 Dec 2026, `test/followup_2026-12-10/KEYSHEET_SCREEN.md`).

### Open avenues

- Eight values that were graded after the tests now have a second witness. His list also has h for a ring with its bar to the left, which ours does not part from the ring with its bar to the right; q for f; u for "2 joined to o"; and b for 2, which we graded probable. Nobody has tried these on R5520, R5535, R5537 and R5541. They may turn doubtful words there into sure ones.
- *theo* or *..eo iohane* (line 2) and *fortolie* (line 3) need a look at the image.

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
Strict count (README Conventions; 10 Dec 2026): `count_words_strict.py` aligns each reading line with its signs under
`key.json` (with `transcription_corrections.tsv`) and counts as holes, besides the unread, doubtful and supplied words
of `count_words.py`, every word that rests on a post-freeze value graded probable or guess or on a probable second value,
and every word that leaves out («X») a sign with a letter value in key.json or with no value (R5535 L10 "Leva«ast»nte",
ast = e; R5541 L08 "mol«8xs»te", 8xs unvalued; R5520 "biso«o»gno" is a hole already).
Those words are marked `[?word]` in the readings and listed with the sign and value in `probable_words.tsv`.
`python count_words_strict.py --check` reproduces `COUNTS_strict.json`, the list and the marks.

| | cipher words | holes (count_words.py) | probable values or a left-out sign | read | share |
|---|---|---|---|---|---|
| R5535 | 127 | 19 | 14 | 94 | 0.740 |
| R5537 | 123 | 19 | 10 | 94 | 0.764 |
| R5520 | 209 | 23 | 17 | 169 | 0.809 |
| R5541 | 284 | 32 | 25 | 227 | 0.799 |
| all four | 743 | 93 | 66 | 584 | 0.786 |

One marked word, R5537 L03 "le", reads p+ with its frozen value l where key.json has m; it is a hole either way.
No letter is under 60%; the overall 78.6% is under the 80% of the open-avenues tier. The earlier count
(`count_words.py`, `COUNTS.json`, kept as it was; now 650 of 743 after the R5537 L06 correction) is an upper bound.
Letters given by the frozen key alone, by layer (`test/read_share.py`, `test/READ_SHARE.json`):

| | frozen key | + post-freeze values of the first round | + all graded values |
|---|---|---|---|
| R5535 | 0.738 | 0.812 | 0.855 |
| R5537 | 0.796 | 0.880 | 0.893 |
| R5520 | 0.816 | 0.871 | 0.908 |
| R5541 | 0.823 | 0.871 | 0.898 |

## What the letters say
(?) marks a point that rests on a word counted as a hole by the strict count (a [?word] or a supplied letter).
- **R5535**, Rome, 6 May 1455: the marquis (?) of Ventimiglia and Antonio da Pesaro have arrived; Antonio presses to
  have Count Jacopo Piccinino taken into the Church's pay; Piccinino wants nothing but to meet the Duke's men-at-arms;
  the Catalans hope to make themselves lords of Italy (?); the Duke should stay on guard.
- **R5537**, [Rome], 7 or 17 May [1455]: the Duke might secretly (?) open talks with Piccinino, whose affairs are going
  badly, through Antonio (?) da Pesaro; frauds can be devised (?) every day against (?) his state and his sons.
- **R5520**, Rome, 10 July [1455]: the Pope governs himself (?) by the counsel (?) of the Camerlengo (?); the King of
  Aragon's secretary has come to him so that the Pope does only (?) what the King wants; they work, with the Venetians'
  consent, to have Piccinino hired by the Church (?) as a standing adversary (?) of the Duke and keep the Duke's and
  the Florentines' troops from moving; if (?) Siena comes to terms with Florence (?), those troops should openly
  feign (?) attacks on Piccinino to expose the fraud.
- **R5541**, Rome, October [1455]: the Venetians at Rome resent the Duke's marriage alliance with the King of Aragon,
  will begin the war within eight (?) months if the King lives, seek a pact (?) with the King of France and passage
  through Savoy; messer Pietro da Vicenza, a courtier, and the bishop (?) of Pavia are named as sources.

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
- 13 words of R5424 - blocker: illegible; blots, a hole in the paper, slips and two doubtful words
- 66 words that rest on values fitted on these four letters and graded probable or guess (2 = b; the second values s = h, u = h, bt = l, q = b, p = o, + = b; p = t, gl = r, a = a, B^ = s, gam/gam^ = t, k^ = g; phi as a null), or that leave out a sign with a letter value or with no value (Leva«ast»nte, mol«8xs»te, biso«o»gno), marked [?word]; the second value dd = p and the null H stand inside no counted word - blocker: open-codes.
  No outside test has been found: none of the 208 Sforza key records of ASMi cart. 1591, 1597 and 1598 on DECODE
  carries this alphabet, and the four unsorted letters next to these in cart. 1598 (nos. 62 and 64-66) are in other
  ciphers (10 Dec 2026, `test/followup_2026-12-10/KEYSHEET_SCREEN.md`). A clear copy in ASMi Potenze Estere, Roma,
  cart. 41-42, or a letter in this key elsewhere, would still test them.
- 93 unread, doubtful or supplied words, mostly at signs with no value (y, single shapes) or where no value reads - blocker: open-codes.
- Dates: the day of R5537 (vii or xvii) and of R5541 (one unclear sign) - blocker: illegible.
- The writer's name and the year of R5537, R5520, R5541 (ASMi Potenze Estere, Roma, cart. 41-42, 1454 to November 1455; no edition of the Milanese despatches from Rome under Calixtus III found) - blocker: needs-physical-access.

## Escalation
- [x] siblings: R5523 (Prabal Gupta's key letter) used as the key source; the other family-E records are these four.
  The four unsorted letters next to these (cart. 1598 nos. 62 and 64-66) were screened on 10 Dec 2026: other ciphers.
  The other unsorted records of cart. 1598 were not screened.
- [x] clear-pages: none on the leaves (clear text only in the addresses and subscriptions)
- [x] known-keys: Prabal Gupta's R5523 key applied unchanged and tested (two frozen tests, RFC 3161); all 208 Sforza key
  records of cart. 1591, 1597, 1598 on DECODE compared with family E's alphabet under a stamped plan (10 Dec 2026):
  none matches; the closest sheet agrees on 2 of the 29 frozen shapes and disagrees on 3, which 10% of 10,000 shuffles
  reach (`test/followup_2026-12-10/KEYSHEET_SCREEN.md`)
- [x] print: web search for the letter of 26 November 1455 on 31 December 2026, nothing found. Before that: Pastor, Ungedruckte Akten I and CSP Milan searched (9 Dec); no edition or calendar of the Milanese
  despatches from Rome of 1455 found (10 Dec; the Carteggio degli oratori sforzeschi alla corte pontificia reaches
  Nicholas V); Margaroli (1992), Senatore's guide to the Calixtus III correspondence (Revista Borja 2) and Cerioni's
  Sforza ciphers (1970) not read; no online reproduction of ASMi Potenze Estere, Roma, cart. 41-42 found
- [x] key-rebuild: 20 values added or corrected after the tests and graded (key.json post_freeze); checked on R5523
  for the two that occur there (`test/followup_2026-12-10/`): not confirmed
- [x] retry: the three signs a sampled check had doubted were re-read on the image (Transcription doubts); two
  corrected in `transcription_corrections.tsv`, one kept; the readings and the strict count use the corrections
- Open: whether R5523 moves into this folder (one key, one target) is decided at write-up.

## Transcription doubts
- R5424: *theo* (line 2), *fortolie* (line 3), *qua* (line 13) - read: holes; checked: image (contributor), decode
- y (R5535-R5541, 9 tokens) - read: no value, r, u or o supplied by context ({+x}, so holes); checked: image, decode, transcription; probably two or three look-alike shapes the scans do not separate.
- bt and bx (all letters) - read: as settled (bt = s, bx = l); checked: image, decode, transcription; the closest pair in the sign list; R5537 L02 sign 14 stays doubtful (stem above the cap as on bx; "aut" and "se" read with bt).
- w and oo (all letters) - read: as settled; checked: image, decode, transcription; both i in the key, so no reading depends on it.
- # and ? (R5535 L07 and L11, R5537 L02 and L07, R5520 L08, R5541 L01, L14 and L18) - read: no sign, where holes, stains and a paper patch hide it; checked: image, decode, transcription; the words around them are holes, except in R5537 L02, where the # is a small blot after eq with no sign under it ("Picenino" is read from visible signs), and in R5520 L08, where it stands alone at the torn left edge before "gente".
- o (R5537 L06 sign 39) - read: s, corrected 10 Dec 2026 from o; checked: image, decode, transcription; on a 3x crop the sign has its own top stroke joined to that of the s before it (two o under one stroke are both s, test/SIGNS.md); the lead agent and a blind helper agent (crops and sign list only; s 88%) agree, as did the sampled check of 9 Dec and a second cold check of 10 Dec (its own blind helper: s 80%); "machinare" now has no supplied letter but rests on s = h (probable), so it stays a hole.
- 1 (R5520 L01 sign 26) - read: sl, a divider, corrected 10 Dec 2026 from 1; checked: image, decode, transcription; a thin stroke leaning right, taller than the short upright 1 later in the line; lead agent about 2 to 1, blind helper sl 60% (1 35%), sampled check sl, second cold check of 10 Dec sl (its blind helper 60%, 1 35%); it stands before the unread word after "qui", so no word changes.
- p (R5541 L19 sign 61) - read: p, as frozen; checked: image, decode, transcription; tall straight stem with the bowl at the top right, unlike the small looped e earlier in the line; lead agent and blind helper (p 75%, p^ 18%) read p against the sampled check's e, and a second cold check of 10 Dec read p (its blind helper 85%: the stem drops straight, where e curves left); "vescovo" rests on the second value p = o (probable), so it stays a hole.
- signs the sampled check of 9 Dec found undecidable at DECODE's resolution (R5535 L06 sign 30 dd?; R5520 L01 signs 49 w or o and 69 p or pt; R5520 L02 signs 11 z4 or 2, 64 9 or rc and 69 a or s; R5541 L02 sign 6 q or g; R5541 L19 sign 16 w or u, same value) - read: as settled; checked: image, decode, transcription; they stay doubtful until a better image.
- every other sign where the two transcribers differed (all letters) - read: as settled on the image; checked: image, decode, transcription; listed in `test/SETTLEMENT_*.tsv` and `test/settleAB_*_decisions.tsv`.

## Follow-up of 10 Dec 2026 (Andrew Beling, with AI agents)
What missed: the probable values could not be fixed from outside the four letters. The tests were planned, hashed and
stamped (DigiCert RFC 3161, 10 Dec 2026 04:07:33 GMT) before any new evidence was opened
(`test/followup_2026-12-10/PROTOCOL_v2.md`): (A) screen the Sforza key sheets of ASMi cart. 1591, 1597 and 1598
(208 DECODE records) for family E's alphabet, and (B) test the values on a further letter in this key. Both ran later
the same day, under an amendment stamped at 04:43:54 GMT before anything was opened (it adds a shuffled-key null and
names the four letters), and both missed: no key sheet carries family E's alphabet (the closest agrees on 2 of 29
shapes and disagrees on 3, within shuffles), and the four unsorted letters next to these are in other ciphers
(`test/followup_2026-12-10/KEYSHEET_SCREEN.md`); the values graded sure after the freeze are untested by either. A check on the sister letter R5523, outside the plan and not a held-out test, did
not support the two values that occur there (2 = b ranks 12th, s = h after a c-sign 4th; `R5523_VALUE_CHECK.json`).
What was done: the strict count and the marks (Read share; a second independent check of 10 Dec, an AI agent of ours, found two words that leave out a sign counted as read, Leva«ast»nte and mol«8xs»te, now holes: 584 of 743); the three doubted signs re-read on the image
(Transcription doubts); print searched (Escalation). The readings were read again as Italian (points of the summaries that rest on holes are marked (?) under What the letters say): they construe as
sentences with scattered holes, as graded at review.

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

## Review (maintainer, round 33, 10 Dec 2026)
- Integrated from PR #1685 (Andrew Beling, with AI agents). `count_words_strict.py --check` and `count_words.py --check`
  reproduce `COUNTS_strict.json` (584 of 743, 78.6%) and `COUNTS.json` (650 of 743, the upper bound);
  `test/followup_2026-12-10/verify_v2.py` verifies both RFC 3161 replies (04:07:33 and 04:43:54 GMT) and the hashes;
  `test/verify_freeze.py` 0 differences. The key-sheet screen and the neighbouring letters are recorded misses; known-keys
  is done for the DECODE key records of cart. 1591, 1597 and 1598, except R5380 (`targets/sforza1597`), not screened.
- The strict count is the one that stands: 584 of 743, 11 words under the 80% of the open-avenues tier, so the target
  stays `Status: in progress` with no page. The escalation step print stays open (Margaroli 1992, Senatore's guide to
  the Calixtus III correspondence and Cerioni 1970 not read). The readings were not regraded (B, round 31).
