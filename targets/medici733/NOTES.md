# Medici 733: Cardinal Giulio de' Medici to an unnamed correspondent, Florence, 14 May 1522 (ASFi MAP filza 137, doc. 733, c. 741; catalogue 2395)

Status: read in part, open avenues (17 Dec 2026). Key recovered from ciphertext-only (contributed): a syllabary of consonant bases that take their vowel from a detached mark, with single letters, doubles, a few word signs, nulls and stops (162 forms). Key and cipher reading by prinz-ai, credited as asked "prinz and GPT-6.3 Astra" (issue #2600, 17 Dec 2026), on the coordinate transcription of minimumnz with OpenAI Codex GPT-6 (issue #1664, PR #1688, PR #1809, PR #1827). **368 cipher words and fragments: 241 strong, 110 probable, 11 tentative, 6 open; 351 of 368 (95.4 %) strong or probable** (the contributor's grades in `prinz_2026-12-17/words.tsv`, reproduced by `verify.py`). Not classed "read": section K (r23.27-v2.14, 17 units across the page turn) does not build a sentence, so the share read as sense is at most 338 of 368 (91.8 %), and the losses at the right edge and the page turn are not measured. Folded in on 17 Dec 2026 by an intake agent for the maintainers (review round 12).

**The date and the recipient.** The closing reads *Florentiae xiiij Maii M.D.xxij* (Andrew Beling's date review, PR #1577). The address gives no name, and the MAP inventory (Morandini IV, p. 284) leaves the recipient unnamed; doc. 734 of the next day names Galeotto de' Medici and is in a different cipher (`targets/medici1521/`). The catalogue entry's "to Galeotto de' Medici, May 1520/21" is corrected to 14 May 1522, recipient unnamed.

## Result (17 Dec 2026, issue #2600)

Giulio reports a talk with Ascanio Colonna's envoy, who offered help against the Orsini and then a turn of their troops against the Duke of Urbino. Giulio will not betray the duke, asks that nothing be said so as not to displease Ascanio, and sets out a way to pursue a claim to the state of Urbino through Don Gio. (very likely Juan Manuel, the imperial ambassador; the contributor's identification) and a party written with a sign the contributor calls Y. Messer Augustino is to be told. The envoy wanted the answer *in scriptis*; Giulio declined and will answer Ascanio *per altra via*. After the clear request of the Cardinal of Sion (Schiner) for a loan of 1,000 ducats, four cipher lines say that Giulio must also help *l'impresa di Genova*. The clear text then proposes that Don Gio. serve the cardinal out of money owed, or that the cardinal pledge Giulio's goods.

- Reading (Italian and English, section by section, with the evidence for each choice): [`prinz_2026-12-17/Reading.md`](prinz_2026-12-17/Reading.md). Line by line: `prinz_2026-12-17/lines.md`; position table `positions.tsv`; key `key.tsv` (162 forms, six unvalued); word table `words.tsv`; the 17 tentative and open units `open-cases.tsv`; method `method.md`; references `Sources.md`. Mechanical output of the 38 lines: `prinz_2026-12-17/decryption_lines.txt` (`python -I verify.py --lines`).
- Source: prinz-ai/historical-ciphers, folder `clement-1522`, commit fc7b22b3422c77abd3fdf0fb0a09b66606a99fc2 (the printable PDF is not copied; it is linked from the issue). The ledger file `ledger.tsv` there is this project's PR #1827 export under the project's MIT licence (`CypherSolver.LICENSE`); the source repository has no licence file of its own; the files were sent to this project for inclusion in issue #2600.
- `verify.py` (stdlib only, reads its own TSVs) rerun here, 17 Dec 2026: "Checked 1,104 positions, 162 key forms, 38 lines and 368 words or fragments. 241 strong, 110 probable, 11 tentative and 6 open. Seven unknown positions remain."
- Contamination: the key was recovered on the ciphertext ledger (simulated annealing over syllables, letters, doubles, words and nulls with Italian letter and syllable frequencies, then context). The contributors knew the clear passages and the cross-face repeats, and used period Italian (Guicciardini, Machiavelli, Castiglione, Vettori) to choose words such as TRADIRE and DI NON OFFENDENDO. Their first key (SHA-256 ed0d5866...) was saved before they decoded v12-v15 and scored 0.4951 nats per letter over a restarted model, 0 of 9,999 shuffles as good; it was never registered with this project, so it is their internal check, not a frozen held-out test.
- Prior art: no decipherment of doc. 733 is known. Not in this repository before 17 Dec 2026, no DECODE record, none found by the review's web search (Italian query on the letter, MAP CXXXVII, Ascanio, Urbino); Mark Vladimir Prizmic (*Medici Diplomatic Ciphers, 1514-1522*, Zenodo) and Daniele Corso (preprint on 734) leave the cipher of 733 open (the contributor's Sources, no. 5). The contributor makes no priority claim.

### Evidence for the key from outside the deciphered text

The detached marks were described in minimumnz's ledger (PR #1827, 12-13 Dec 2026) before any key existed. Cross-tabulating that `mark` column against the vowel of the assigned value over all 1,104 positions (review of #2600, rerun here 17 Dec 2026): no mark -> A 88 of 100; dots_below -> I 79 of 80; curl -> E 77 of 77; bar_above -> O 61 of 63; dots_above -> E 31 of 31; seven -> O 27 of 27; bar_below -> U 23 of 23; single_dot_above -> E 19 of 20; double_bar_above -> O 3 of 3. The vowel follows the recorded mark the same way for every base, which is the structure the earlier base-and-mark trial (`mark_trial/`) looked for and did not find; only the consonant of each of about 25 bases is a free choice against 1,104 positions. Caveat: the key makers saw the marks, so this shows the key is consistent with a mark structure fixed before it; it is not a blind test. The reading also fits the clear passages of the same letter (the Sion loan, Don Gio., Messer Augustino, Boninsegni) and the events of May 1522 the contributor cites (Francesco Maria della Rovere back in Urbino; the imperial and Medici expedition against Genoa).

### The PR #1827 ledger taken in (17 Dec 2026)

PR #1827 (minimumnz, branch `contribute/medici733-schiner-may`, head 3ab6451b, closed unmerged 16 Dec 2026) is the base of the key, so its files are now in this folder (fetched with `git fetch origin +refs/pull/1827/head`). main had changed nothing in this folder since the branch's merge base except six lines of NOTES, so every file is the branch's, and this NOTES carries both. The four asks of the earlier gap entry:

1. Merge: done by taking the branch's files; `last_line.py` now runs and writes the 1,104-position export (886 positions in 98 families, 218 open; main's export had 863 in 95).
2. The six disputed signs, settled on one record each: **r8.24** joined with r8.25 into one sign (both exports agree; r8.25 = `U-` ET in the key); **r14.10** a single cup (both exports; null `F:`); **r14.11** left open in the ledger as on the branch (the lower dots coincide with reverse ink); prinz-ai reads an arch with points below, a null (`f.`), so the reading does not depend on it; **r14.18** the right-terminal bar r18.14 as on the branch (`B-` TA, grade A); **r11.17**, **r12.5**, **v3.25** have the same single assignment in both exports (r11.17 `h-` PER, r12.5 `V-` I, v3.25 `G*` CHE after the contributor's image check).
3. Scripts rerun on the merged files (17 Dec 2026, scratch copy): `last_line.py` 1,104 positions; `gap_repeat_control.py` one-gap alignments 26, 13, 4 for 733 and 3, 0, 0 for 734 (the branch's figures); `repeat_control.py` cross-face exact repeats of 3-7 signs 36, 16, 7, 3, 1, all far above the controls (0 of 3,000 shuffles reach them except one for length 7); `cycle_test.py --coordinate-export --triples` runs (98 forms).
4. Solution steps added to `profile.json`.

prinz-ai's `ledger.tsv` is byte-identical (line endings aside) to this `last_line.py` export: the key rests on the reconciled ledger.

### Known keys of 1522 compared (17 Dec 2026)

The two Florentine key sheets of 1522 in Gabbrielli's volume II (DECODE R5899 = ASFi_SIVol2_15, R5900 = ASFi_SIVol2_16) were fetched from DECODE with the project account and viewed in full. R5899 is headed "an. 1522 · Cifra · Carteg. Otto di Pratica · Castellari Bernardo, filze 24, 25"; R5900 "an. 1522 · Cifra · Carteg. Otto di Pratica · Medici (de) Galeotto, filze 22, 24, 25", with a note "avvisi Cardinale de' Medici". Both are letter alphabets with two or three homophones per letter in letter-like signs (n, q, 3, o, 2 ...), ten double-letter signs, eight nulls and a nomenclator (Papa, Imperatore, Genova, Cardinale Svizzero ...). Neither has 733's syllabary of bases with vowel marks, so neither is its key. Galeotto's dispatches of 13-16 May 1522 in Otto di Pratica filza 25 are therefore in a different key (inferred from the R5900 heading; not opened).

### Image check (17 Dec 2026)

ASFi scans A0001669 and A0001670 fetched by `fetch-scans.sh`'s route; both hashes match `source-images.sha256`. v3.12-20 (*to ... in scriptis*) seen at 3x: the shapes are those of the ledger (terminal bar with 7, loop with descender, crossed seven, obliquely crossed cap, upper-turn crossed bar, right arm with low points, bar with two downstrokes, terminal bar with low curl, obliquely crossed cap); the two S signs v3.15 and v3.20 are the same shape. The other 53 value changes from the contributor's 187 image re-checks were not checked here.

## Transcription doubts

- r1.3 (741r line 1) - read: PA (`T-`) of *parlamo*; checked: image, decode; the contributor finds the cross that gave FA on the back, and PA gives *parlamo con l'homo* (not rechecked here at full size)
- r10.3 and r23.28 (741r) - read: NO, a possible extra vowel treated as silent; checked: image, decode; the underline under NO at the page turn could cancel it; open
- r11.14 and r17.8 (741r) - read: VE in HAVENO and HAVERIA; checked: image, decode; upper points 31 px above the fitted centres on both (`ring-heights.tsv`, `transfer.tsv`)
- r11.15 (741r) - read: barred 7 at writing height, HAVENO; checked: image, decode; the 7 of *havemo* is raised (`sevens.tsv`, `other-sevens.tsv`, `bars-seven.tsv`)
- r13.22 and r18.5 (741r) - read: Y, unvalued; checked: image, decode; the stems end at the foot (`foot-profiles.tsv`, `foot-match.tsv`); the spot above the first is *difficile* on the back; open
- r14.11 (741r) - read: null (`f.`), ledger open; checked: image, decode, transcription; the lower dots coincide with reverse ink (PR #1827); the reading does not depend on it
- r17.32-33 (741r) - read: X, a barred oval with a separate J-shaped hook, unvalued; checked: image, decode; open
- r20.26-27 and r21.27-28 (741r, right edge) - read: VO LU and U R, completed as *volu(ntà)* and *Ur(bino)*; checked: image, decode; paper lost, extent unknown
- r21.17-25 (741r) - read: DI NON O FFE N DE N DO; checked: image, decode; the two points under the bracket are on this face; tentative where the notch gives O
- v1.7-8 and v1.17 (741v) - read: unvalued (a wide ring after *el duca*; a B shape between two nulls after *fatto*); checked: image, decode; open (`ovals.tsv`, `middle-stroke.tsv`)
- v3.13-20 (741v) - read: I N S C RI P TI S, *in scriptis*; checked: image, decode, transcription; seen at 3x here, the low curl of v3.19 visible (above)
- v3.25 (741v) - read: CHE (`G*`); checked: image, decode, transcription; of two apparent dots one is on the back (the contributor); same single assignment in both exports
- v11.14 and v11.22 (741v) - read: a trace, and two points over a tall sign, probably padding; checked: image, decode; open (`upright-spacing.tsv`)
- v13.19-21 (741v) - read: GE NO VA, *Genova*; checked: image, decode; GE competes with ME, and the dot above the last ring is darker on the other face (favouring VA over CHE); probable
- r1.14, v5.6, v5.8, v6.17, r6 after x1178, r7.28, r19.31 and the other shape doubts of the transcription (minimumnz, below) - read: as in the PR #1827 export; checked: image, decode, transcription; listed one by one under "Transcription doubts before the key"

## Transcription doubts before the key (minimumnz, 10-12 Dec 2026)

- The [last verso line](LAST-LINE.md) begins with three signs also found on recto lines 8 and 16. The [review table](last-line-review.tsv) records the omitted reverse ink at v15.17, the unresolved left edge at v15.19, and the other disputed positions. Run `python last_line.py` for the revised coordinate transcription.

- The full [sign ledger](signs.tsv) identifies positions using face, cipher-bearing line, sequence number and native scan coordinates. Every M or L row carries its own description of a tentative shape or boundary. P labels preserve pale marks at the left edge of verso lines 1–8. The independent observer's additional pale or uncertain centers on lines 9–15 appear in [the second pass](verso-center-check.tsv).
- v2.15, x671. The apparent ring belongs to the recto. Checked both scans after reflection and local alignment. Its ledger row is flagged as opposite-side ink.
- v2.18–19, x785 and x833. A rounded lower outline, a C shape and two dots show through from the recto. Checked both scans and the repeat at the end of recto line 6. The amended descriptions retain the foreground strokes.
- r6, immediately after x1178. The low isolated dot's association with the last sign remains uncertain.
- r11, near x264. The dots beside the squared loop match darker dots on the verso. The terminal sign at x284 carries an overbar.
- v11 around x618, v14 around x640 and v15 around x670–918. Two independent passes give different boundaries in these regions. Both sets of centers are retained. No key or plaintext is available to adjudicate them.

- r15–23. [A second independent segmentation](recto-center-check.tsv) gives 280 positions against 266 in the accompanying detailed reading. Differences include the broad sign around r20 x727 and the exposed sliver near the paper edge on r22 x1148. The last candidate on r17 x1224 has weak ink and limited reverse-side coverage.
- r7.28. The C-shaped base is open to the right. Its two lower dots persist when compared with the opposite face. It recurs at r11.25.
- r1.14 and v5.6. The first lower dot of the corner at r1 x939 is faint. Two high dots near v5 x320 sit closer to the previous line's bracket. These affect the degree of confidence in the first part of the eight-base comparison.
- v5.8 and v6.17. The apparent overbar on the former and low dots on the latter align with darker marks on the reverse. The common foreground base is a crossed lower corner.
- r19.31. The fourth sign of the group is faded where it approaches the paper edge. Its match with v3.18 is probable.

- v8.8–9 and v8.11. Two other copies of the passage confirm the corner and foot belong to a single sign. Both the apparent cup at x470 and both upper ticks belong to the recto. The adjacent v8.12 curl remains a separate foreground sign.
- r9.28, r19.11 and v8.17. Overbars are visible on all three. Reverse-side writing still obscures the base on r19.11. The extra ticks on r19.12 are genuine although the accompanying body is poorly resolved. [Three-way alignment](three-way.tsv)
- The [independent shape check](shape-check.tsv) retains probable and held-out entries alongside the strong matches for rings, threes and zigzags. Only repeated shapes with accepted assignments enter the sign concordance. R7.12, for example, remains unassigned.

The [base-and-mark trial](mark_trial/README.md) records two distinct bases with a full series of five detached marks. A frequency test recovered the known five-vowel permutation on Pandolfini 307. The Medici faces did not yield a consistent permutation.

The [extended transcription and five-base comparison](BASE-PASSAGES.md) identify 800 foreground positions and correct four earlier classifications. Recto lines 15 and 23 have five consecutive bases in common with three changes of mark.

The [line-by-line reading of the surrounding Italian](CLEAR-PASSAGES.md) identifies a request by the cardinal of Sion for a 1,000-ducat loan and an offer of goods to pledge. The text abbreviates the proposed intermediary as “don Gio.” Contemporary correspondence suggests Juan Manuel.

The [folio checks](FOLIO-CHECK.md) identify 815 foreground positions. They document the exception to the usual corner before a loop with two ticks below, two copies of a square with a curl, and the upper mark that disqualifies v8.25 from the underline-only bracket family.

The [doublet and null comparison](DOUBLETS.md) corrects the two joins on r12, giving 815 classified positions out of 1,108. The sign stream has no immediate repeats in the 613 fully classified adjacent pairs within a line. Two four-sign passages return to the same form after three steps.


## Maintainer review (10 Dec 2026, round 33, PR #1688 / issue #1664)

- Cherry-picked minimumnz's ten commits. What is claimed: a 38-line position-level transcription of 741r (23 cipher lines)
  and 741v (15), 815 of 1,108 positions classified in 92 shape families, 293 open; a seven-sign repeat across the faces;
  a fixed-letter Italian trial and a base-and-mark trial, both with controls, neither giving plaintext; the clear Italian
  around the last block (the cardinal of Sion's request for 1,000 ducats). No reading is claimed, and none is adopted.
- Not checked in review: the scans (archiviodistatofirenze.cultura.gov.it) and the sign classifications; the scripts were
  not rerun (several read the scans). `source-images.sha256` names four scans that are not in git; the hash check reports
  no new mismatch.
- The dating evidence (14 May 1522) is Andrew Beling's, reviewed in #1577.

## Combined transcription, 12 December 2026

Run `python last_line.py` for the coordinate export. It applies the final
image reviews after `sign_stream.py --latest`. Of 1,104 positions on 38
lines, 886 belong to 98 recurring sign families (556 recto, 330 verso).
These are shape assignments. No plaintext value has been established.
Earlier running totals below describe intermediate transcriptions.
The [four-sign match](LETTER-TESTS.md#repeating-the-loan-search-on-the-coordinate-export)
at r4.24–27 and v13.5–8 reaches into the passage following the loan request.

## Remaining gaps

- section K (r23.27-v2.14, 17 word units across the page turn: *con [?non] ... el duca ... l'haremo fatto ... questa republica era libera*) - blocker: workable; does not build a sentence; recheck the page turn on both faces and test the cancellation of NO (CON N<T RA>, as in section C)
- the 11 tentative units (PAPA at r14.14 and r21.3, ANCHORA at r18.24 and v14.17, QUANTO at r20.8 and v10.17, TANTO at v10.5, VOLU at r20.26-27, UR at r21.27-28, CON and NON at r23.27-29) - blocker: workable; context values for single signs; a second letter in this key or a key sheet would test them
- the two party signs Y (r13.22, r18.5) and X (r17.32-33) - blocker: open-codes; name signs with no key sheet; Charles V is the contributor's candidate for Y, not checked
- the other open units (v1.7-8, v1.17, v11.22) - blocker: workable; a ring, a B shape between nulls, and two points over a tall sign; recheck on both faces
- the losses at the right edge (r20, r21) and at the page turn - blocker: illegible; paper lost, extent not measured
- 53 of the contributor's 54 value changes after the image re-checks, and the tentative and open units, not checked on the scans by the project - blocker: workable; a sample check on both faces (only v3.12-20 seen here)
- the key has no frozen held-out test (`tools/holdout/`); the contributor's first-key check on v12-v15 was not registered - blocker: workable; freeze the key and measure it on a passage it was not fitted to, or on a second letter in this key
- the recipient (unnamed in the address and the inventory; *costì* is probably Rome) - blocker: workable; the Otto di Pratica and MAP filze of May 1522

## Escalation

- [x] siblings: doc. 734 (Galeotto, 15 May 1522) is a different key (`targets/medici1521/`, used as a control); the 741 bis leaves (clear continuation and dateline) read; no other letter in this key is known
- [x] clear-pages: the clear Italian around the last block and on 741 bis transcribed (CLEAR-PASSAGES.md, `prinz_2026-12-17/Reading.md`); it is not a decipherment of the cipher
- [x] known-keys: the 1522 key sheets R5899 (Castellari) and R5900 (Galeotto de' Medici, Otto di Pratica filze 22-25) viewed in full on DECODE, 17 Dec 2026: letter alphabets with homophones, doubles, nulls and a nomenclator, not 733's base-and-mark syllabary; the 734 key differs too
- [x] print: no decipherment of 733 in the literature the contributor searched (Castiglione, Guicciardini, Machiavelli, Vettori, Büchi's Schiner, Prizmic and Corso on 734, who leave 733 open) or in the review's web search (17 Dec 2026); Tomokiyo and Lasry's GL.htm checked at vetting (6 Nov 2026): nothing
- [ ] key-rebuild: open; the word signs (PAPA, QUANTO, TANTO, ANCHORA) and the six unvalued forms
- [ ] retry: open; section K and the open units with any extended key

## Earlier gap entries (kept for the record)

Before 17 Dec 2026 this section listed: the whole cipher (no key, no reading); the Galeotto letters of filza 25 with their contemporary decipherments (their key is R5900, a different system: see "Known keys of 1522 compared"); the two key sheets R5899 and R5900 (now viewed); and the four open items of PR #1827 (now done: see "The PR #1827 ledger taken in").

## Finding contemporary cipher and cleartext pairs

The letter is dated Florence, 14 May 1522. Galeotto is named on the neighboring document 734. The recipient of 733 remains unidentified. The following dispatches from Galeotto in Rome provide comparison material. The 2025 inventory pairs the ciphertext with the contemporary decipherment for each dispatch, sometimes several folios away. [Dating and adjacent document](CLEAR-PASSAGES.md) · [Otto di Pratica, Responsive, filza 25, printed pp. 398–399](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=456)

| Item | From Rome | Cipher folios | Decipherment folio | Inventory note |
|---|---|---|---|---|
| 43 | 13 May 1522 | 96–97 | 66 | p. 399, n. 16 |
| 45 | 15 May 1522 | 100–101, partly in cipher | 102 | p. 399, n. 18 |
| 46 | 15 May 1522 | 106–107 | 94 | p. 399, n. 19 |
| 31 | 16 May 1522 | 68–69 | 103 | p. 398, n. 11 |

In particular, folios 102 and 103 give decipherments for two different *days*. For the two dispatches singled out in the maintainer review, the folios to obtain are 94, 100–102 and 106–107. These identifications are from the inventory. Images of those leaves and a key shared with 733 remain to be established. [Inventory entries and notes 18–19](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=457)

Vincent Ilardi identifies the second volume of Pietro Domenico Gabbrielli's cipher alphabets at the Archivio di Stato di Firenze as covering the Otto di Pratica correspondence from 1482 to 1530. Yale's public scans of reel 58 cover part of volume I, for the Dieci di Balia. Volume II can be searched through the public DECODE2LOD metadata. [Ilardi, p. 374, n. 1](https://dgagaeta.cultura.gov.it/public/uploads/documents/Rassegna/665d5211994db.pdf#page=46) · [Yale Dataverse, reel 58](https://doi.org/10.60600/YU/XKVOWE)

Of the 111 records named `ASFi_SIVol2_` followed by a number in Palma and Megyesi's public export, two have a start year of 1522. Each describes a one-page Italian key. The neighboring entries, nos. 14 and 17, begin in 1518 and 1523. Earlier keys could have continued in use. The two live record pages give no correspondent. Their public 200 × 266 pixel previews show the alphabet and three columns of entries below. The headings and individual signs are too small to transcribe securely. DECODE's image viewer requires sign-in. The connection to Galeotto and the use of either alphabet on 733 are both open. [No. 15, DECODE R5899](https://de-crypt.org/decrypt-web/RecordsView/5899) · [No. 16, DECODE R5900](https://de-crypt.org/decrypt-web/RecordsView/5900) · [Public metadata, pinned version](https://github.com/Glottocrisio/Decode2LOD/blob/1ab5dac5da1fbb65b3b851b31e21f2257f715c6d/populated_decryptontology.ttl)

The catalogue links can be checked against a known case. Entry 23 in the same series, R5907, is the key Andrew Aymeloglu identified for Domenico Canigiani in issue #1103. The state inventory independently cites Canigiani's key as *Cifrari, 2, n. 23 (c. 51rv)*. This supports the volume and entry numbering. Canigiani's identification applies to entry 23 alone. [Cyphersolver's Canigiani brief](https://cyphersolver.com/solve/3798.html) · [Inventory, filza 37, n. 47](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/6920605475308.pdf#page=116)

A possible alphabet has two checks here. First reconstruct its values from one paired dispatch, then use the other dispatch and its filed decipherment to check each proposed value where the signs recur. Only matching distinctive forms and a coherent new reading on 741r or 741v would support transferring it to Giulio's letter. The [twelve-sign alignment](BASE-PASSAGES.md#a-twelve-sign-passage-across-the-first-line-break) gives an additional test for a proposed key on 733 itself.

## Sign boundaries and a recurring sequence (11 December 2026)

Comparing the two faces resolves two double-counted positions. A separate comparison at r11.4–7 and v2.20–23 finds four matching base shapes with a change in the upper mark of the third sign. The updated export assigns 834 positions to repeated shapes. The letter remains unread. [Positions, image comparisons and replay](LAST-LINE.md#two-sign-boundaries-and-a-four-sign-comparison)

## Checking both ends of repeated passages (11 December 2026)

Two repeats stop at visibly different signs. After the seven-sign match on recto line 6 and verso line 2, the recto continues with a looped upright and the verso with a barred arch. Before a five-sign match on recto line 10 and verso line 5, only the verso bowl has a descending stroke. Checking both faces added 20 sign assignments. The fixed-letter trial can now score 304 held-out verso positions and still yields no coherent passage. [Manuscript comparisons and coordinates](LAST-LINE.md#where-two-repeated-passages-end-11-december-2026) · [Solver and controls](LETTER-TESTS.md#rerun-with-the-folio-741-coordinate-transcription-11-december-2026)

On 15 May 1522, the day after Giulio's letter, Schiner sought 1,000 ducats from unnamed people in Rome. The [May loan records](CLEAR-PASSAGES.md#schiners-instructions-from-rome-15-may-1522) identify the agent instructed to help raise funds and distinguish a documented 1,050-ducat loan from the sum Giulio mentions. The identity of the prospective lenders and the reading of the neighboring cipher remain open.

## Comparing three signs with document 734

The reconstructed [key for 734](../medici1521/KEY.tsv) assigns plain diagonal X to *t*, an ordinary short 3 to *e*, and an open round-bottomed cup to *c*. The first cipher line on [734, folio 742r](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137/A0001673.ptif/full/full/0/default.jpg) shows all three. The current export for 733 includes two plain cups. The earlier comparison omitted both. The cross and three still differ from their proposed counterparts.

| 734 sign | Related forms in 733 | Count | Example in 733 |
| --- | --- | ---: | --- |
| Diagonal X | Upright cross, plain or overbarred | 6 + 4 | r1.3 and r2.23 |
| Short 3 | 3 with upper ticks or an overbar, or a crossed 3 | 16 + 5 + 11 | r2.29, v6.28 and r5.2 |
| Open cup | Plain cup | 2 | r20.2 and v9.3 |
| Open cup | Cup with upper ticks, lower ticks, an overbar, or an adjacent seven-shaped mark | 19 + 8 + 17 + 2 | r7.21, r1.2, r1.18 and r5.19 |

This comparison leaves all three letter values unassigned in 733. Counts cover the classified positions in the coordinate export. The unclassified positions were outside this test.

Replay from this directory:

```sh
python last_line.py | awk -F '\t' '$7 ~ /^(cross|three|crossed_three|cup)$/ {print $7, $8}' | sort | uniq -c
```

### Testing a third plain cup on 741r

In [734’s token alignment](../medici1521/decryption-tokens.tsv),
the nine active C signs are read as c. Two unmarked cups are now
classified on 741, one on each side. The ambiguous body at r17.12
has a dark rounded bottom. The tall oblique above its left side
is stronger on the reverse. Another upright on the right overlaps
r17.13. The neighboring letter suggests a shape to compare, but
there is no key linking the two letters.

Run the [image test](plain_cup.py) from this directory with NumPy,
OpenCV and Pillow. Use a fresh directory for the trial export.

~~~sh
d=$(mktemp -d)
OPENBLAS_NUM_THREADS=1 python plain_cup.py "$SCANS" --trial "$d/cup.tsv"
python inspect_signs.py "$SCANS" "$d/cups.png" --context r17.12 r20.2 v9.3 r17.13 v9.17 v2.28
~~~

The [existing comparison](crossing_controls.py) subtracts a fraction
of the reflected reverse’s local contrast from each face and compares
32-pixel-wide patches under small shifts. Rank classified signs on
the opposite face. A mutual match requires that each also ranks the
other first when unclassified positions are admitted. The lead below
is over the next classified sign, measured from r17.12. For the
52-pixel-high patches the result depends on the weight.

| Reverse weight | Rank of v9.3 | First choice | Score of first | Lead | Mutual with v9.3 |
|---:|---:|---|---:|---:|---|
| 0 | 1 | v9.3 | .8513 | .0462 | no |
| .25 | 1 | v9.3 | .9296 | .1323 | yes |
| .50 | 1 | v9.3 | .9630 | .1167 | yes |
| .75 | 1 | v9.3 | .8824 | .0213 | yes |
| 1 | 30 | v2.28 | .7918 | .0151 | no |

At half weight, r17.12 and v9.3 also select each other at heights
24 and 40. At height 52, 236 of the 886 classified positions have
a mutual classified match. Of these 184 agree on the full family.
Requiring a lead of .09, chosen after inspection, leaves 32 positions.
Of these 28 agree on the base and 25 on the family. These are
directional checks against the working labels. Some are the two ends
of the same pair. The seven disagreements and sensitivity to reverse
weight warrant caution.

The separate trial gives r17.12 the family of v9.3 (r20.2), bringing
the classified count to 887 if applied alone. It adds no repeated
sequence of two or more signs even when marks are ignored. Keep the
main export at 886 and leave the letter value open.

### April dispatches with filed decipherments

The 2025 inventory gives five earlier Galeotto
comparisons in Otto di Pratica, Responsive, filza
22. These broaden the May set with explicit
cipher-to-decipherment references.

| Dispatch from Rome | Cipher | Decipherment | Inventory |
| --- | --- | --- | --- |
| 7 April | c. 220 | c. 219 | Item 93, n. 39, probable association |
| 15 April | cc. 340–341 | c. 342 | Item 150, n. 51 |
| 22 April | cc. 373–374 | c. 375r | Item 166, n. 57 |
| 23 April, addition | c. 377 | c. 375v | Item 170, n. 60 |
| 30 April | cc. 403–404 and c. 406 | c. 407 and c. 405, respectively | Item 179, n. 62 |

The first pair sits alongside the 7 April letter
at cc. 217–218. The inventory describes that
association as probable. On 30 April, c. 409
could be another addition, with a less certain
connection. Keep it out of any initial alignment.
The separately catalogued cipher dispatches
of 16 and 29 April are comparison letters
without a decipherment linked by this inventory.
In particular, c. 342 belongs with 15 April,
rather than with the adjacent numbered
entry for 16 April.
[7 April, inventory p. 369](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=427)
· [15 and 16 April, inventory p. 372](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=430)
· [22–30 April, inventory p. 373](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=431)

The oldest securely paired April dispatch is
now an additional place to reconstruct a
documented key, with the other pairs available
to test reuse before comparing 733. The public
inventory gives descriptions and folio references.
The Cyphersolver cards for the 16 and 29 April
dispatches require reading-room images.
For the two 1522 key sheets, the Florence
archive's collections list gives the inventory
locator **Cifrari, V/319–320**. The full images
for volume II, entries 15 and 16 were not found
in the public catalogues reviewed. No key
values have been transferred.
[16 April card](https://cyphersolver.com/solve/4501.html)
· [29 April card](https://cyphersolver.com/solve/4502.html)
· [Florence collections list, Cifrari](https://archiviodistatofirenze.cultura.gov.it/asfi/strumenti/elenco-dei-fondi/elenco-alfabetico/elenco-alfabetico-c)

### Same-day correspondence and the outgoing registers

The Florence study-room inventory dates **Otto di
Pratica, Missive 37** from 10 June 1521 to 14 June
1522 and **Missive 38** from 10 June 1520 to 10 June
1522. Both cover 14 May 1522. The inventory refers
to the separate printed *Missive* index, **S/42**.
These registers give places to check for official
outgoing letters to Rome or a recorded parallel.
The inventory ranges alone cannot place a particular
dispatch within them.
[Florence study-room inventory N/9, Missive](https://archiviodistatofirenze.cultura.gov.it/asfi/fileadmin/risorse/allegati_inventari_on_line/n9_inventario.pdf#page=168)

The incoming filza has a specific lead on the
same date as 733. **Otto di Pratica, Responsive,
filza 25, c. 87** is a copy of a letter from
Galeotto in Rome to **Bartolomeo Valori**, dated
14 May and held until 15 May. It is filed as an
attachment to item 39. Folio 86 is a separate
16 May letter to Valori. The 14 May copy is
contemporary Roman evidence, and its direction
and named recipient differ from Giulio's 733.
The inventory does not mention the loan in
its description, and the text has yet to be
checked.
[Inventory p. 399, item 39 and n. 14](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=457)

The same inventory identifies two more direct
cipher comparisons in filza 25, beyond the
previously recorded 13–16 May pairs. The 17 May
dispatch, item 55, is at cc. 130–131 with
its decipherment at **c. 132**. The 19 May
dispatch, item 54, is at cc. 126–127 with
its decipherment at **c. 128**. The separate
copy of a 17 May letter to Valori at c. 125
and the copy of a 19 May letter to Valori
at c. 121 have their own inventory notes.
They should not be substituted for the
linked decipherments. The new references
put two more tests of key reuse within a
few days of Giulio's letter.
[Inventory p. 400, items 54–55 and nn. 22–24, 28](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=458)

### Two marks in recto line 14

At **r14.10**, two high strokes are visible, as in the
families represented by **r19.27** and **r6.20**. The
lower region overlaps a dark descending stroke on the
registered reverse. The surviving outline does not
distinguish a single cup from the alternatives securely.

At **r14.11**, the small marks below the broad rounded
shape form a cluster. It is denser than the clear
vertical pair below the arch at **r19.22**. The
registered reverse includes dark spots at the cluster
as well. This location supplies no secure assignment
to that dotted arch family. Leave r14.11 open. Retain
the provisional single cup at r14.10 from #1809 because
the central downstroke is stronger on the verso.

From the repository root, with the four archive JPEGs
in `SCANS`:

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-line14.jpg \
    r14.10 r19.27 r6.20 r14.11 r19.22 r17.7
~~~

### Recto 14.9 and 14.18

The high curl at **r14.9** appears to run into the top
of the corner, while the curls at **r15.8** and **r23.11**
are detached. A lower parallel stroke overlaps dark
reverse ink. Keep r14.9 open rather than grouping it
with the corner-and-curl family.

At **r14.18**, the foreground horizontal finishes in a
right terminal, as at **r21.16** and **r23.25**. The
lower horizontal and medial upright are darker on the
registered reverse. The reviewed transcription assigns
r14.18 to the plain right-terminal bar family **r18.14**.
The combined export now classifies **886 of 1,104**
positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-corner-check.jpg \
    r14.9 r15.8 r4.16 r23.11 r15.26 r12.3
python targets/medici733/inspect_signs.py SCANS /tmp/medici-bar-check.jpg \
    r14.18 r14.16 r10.19 r4.27 r21.16 r23.25
python targets/medici733/last_line.py > /tmp/medici-reviewed.tsv
~~~

### Rechecking the raised marks on recto line 14

**r14.26** has an open rounded cup and a raised mark
with a transverse head and a short descending stroke.
It matches the cup with a raised seven at **r5.19**,
confirming its existing assignment. The dark double
slant in the registered reverse differs from the
foreground seven.

**r14.24** resembles a right-terminal bar but the
lower marks sit beside the terminal rather than
beneath the middle, as they do at **r15.16**. A faint
horizontal above the bar is darker on the registered
reverse. Leave the modifier and the family open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-line14-signs.jpg \
    r14.26 r5.19 r14.24 r15.16 r18.14
~~~

### Lower dots and paired bars on line 14

Compare **r14.24** with the dotted terminal bars at
**r3.27**, **r6.8**, **r9.27**, **v8.16** and **v13.28**.
Those five examples vary in where the dots sit along
the bar, but all keep them visibly to the left of the
upright. At r14.24 the spots sit beneath the terminal,
and a dark spot persists on the registered reverse.
The proposed dotted family remains unconfirmed.

On the verso, **v14.28** appears to have two parallel
foreground horizontals, the upper one shorter. Compare
the plain bar at **r3.5** and the bar with raised seven at
**v1.12**. The lower-right trace in v14.28 sits at the
adjacent bracket **v14.29**. At **v14.14**, an apparent
parallel pair has its short member below, with the short
stroke stronger on the registered recto. These two
positions provide no secure pair for a bar with a
detached upper bar. Keep v14.28 and v14.14 open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-dotted-bars.jpg \
    r14.24 r3.27 r6.8 r9.27 v8.16 v13.28
python targets/medici733/inspect_signs.py SCANS /tmp/medici-paired-bars.jpg \
    v14.28 v14.29 v14.14 r3.5 v1.12
~~~

### Context of the new right-terminal bar assignment

The assignment at **r14.18** makes a fourth instance of
the pair `r10.25 r18.14` in the reviewed stream. The four
starts are **r14.17**, **r18.13**, **r21.6** and **v1.20**.
The known following families at three of those sites are
different. The fourth, **r18.15**, overlaps slanting
reverse strokes and shows no separate raised seven
like **r14.19**. There is also no clear match between
the bar and curl at **r14.20** and **r18.16**. The
unknown predecessor **v1.19** shows a compressed
shape with a dot above, unlike the two uprights at
**r14.16**. The images provide no extension of the
pair. An exact search through length nine finds no
repeat of three or more certain signs containing the
new assignment.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-bar-context.jpg \
    r18.15 r14.19 v2.22 r18.16 r14.20 v2.20 v1.19 r14.16 r10.19
python targets/medici733/last_line.py > /tmp/medici-reviewed.tsv
~~~

### Marked variants of the terminal-bar pair

Compare the pair by base shape, setting aside the
modifier on the terminal bar. Its ten starts are
**r8.27, r9.26, r14.17, r16.20, r18.13, r19.9,
r21.6, v1.20, v8.15, v15.2**. Four terminal bars
are plain, three have an upper bar and three have
two lower dots. Two of the dotted variants, at
r9.26 and v8.15, are followed by a seven with an
upper bar. The third puts that prediction at
**r19.11**. The upper bar is visible there, but the
base overlaps a dense cluster on the registered
reverse. The visible ink gives no secure seven.
Keep r19.11 open.

Two instances of the plain pair have a left-open
bracket two positions after the terminal bar
(r14.20 and r21.9). The brackets have different
modifiers and the intervening signs have different
bases. This looser pattern gives no additional
exact repeat.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-dotted-context.jpg \
    r19.11 r19.12 r19.13 r9.28 v8.17 r9.29 v8.18
python targets/medici733/last_line.py | awk -F '\t' '
    $1 == face && !($1 == "v" && line < 12 && $2 >= 12) &&
        prior == "obliquely_crossed_cap" && $7 == "right_terminal_bar" {
        print ref, $8
    }
    {face=$1; line=$2; ref=$3; prior=$7}'
~~~

### Checking missing-sign predictions against classified signs

For each center, look up identical flanks elsewhere in
the transcription. Join written lines within each cipher
section, keep all flank positions classified and exclude
overlapping witnesses. Predict the center only when
all eligible witnesses agree. First test on previously
classified centers, then count predictions for gaps.

| Compared values | Neighbors per side | Correct | Wrong | Conflicting witnesses at classified centers | Gaps with a prediction |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full family | 1 | 76 | 67 | 8 | 12 |
| Full family | 2 | 18 | 4 | 0 | 0 |
| Full family | 3 | 2 | 4 | 0 | 0 |
| Base shape | 1 | 81 | 110 | 148 | 33 |
| Base shape | 2 | 31 | 4 | 0 | 0 |
| Base shape | 3 | 6 | 2 | 0 | 0 |

Agreement between immediate neighbors is weak evidence
for the center. The two full-family gap predictions
with two witnesses are **r7.23** and **v14.10**.
The crops show overlapping ink at the stem and bowl
of r7.23, and at the terminal of v14.10. Both remain
open. Run `python targets/medici733/context_predictions.py`
to list all twelve full-family predictions from the
immediate flanks.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-gap-predictions.jpg \
    r7.23 r10.18 v5.5 v14.10 r9.32 r19.16
~~~

### Asymmetric flanks around missing signs

The same script tests three classified neighbors with
different positions relative to the center. It uses full
sign families in these comparisons.

| Neighbors before + after | Correct | Wrong | Conflicting witnesses at classified centers | Gaps with a prediction |
| --- | ---: | ---: | ---: | ---: |
| 2 + 1 | 36 | 16 | 0 | 1 |
| 1 + 2 | 36 | 8 | 0 | 2 |
| 3 + 0 | 34 | 28 | 10 | 3 |
| 0 + 3 | 27 | 36 | 12 | 1 |

The two tests using both sides predict **r15.22** at
**r15.20**, **r4.21** at **r19.14** and **r17.5** at **r13.18**. At r15.20 the
foreground includes a low curve under the bar, unlike
the crossing and raised right tip in the witnesses.
At r19.14 the dark upper ink overlaps writing on the
reverse, and the visible base lacks a secure ring.
At r13.18 the apparent second slant intersects a dark reverse
loop. All three remain open. The extra one-sided
predictions are listed by the script for image checks.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-asymmetric.jpg \
    r19.14 r9.30 r4.21 r15.20 r10.30 r15.22
~~~

### Manuscript checks on the one-sided predictions

For **v1.6**, the predicted underlined bracket
(**r5.28**) is contradicted by a clearly rounded
three with a detached seven above. The reviewed
concordance has a three with ticks above and a three
with a bar above, but no paired exemplar of this
three-and-seven form. Retain the outline in the
coordinate ledger and leave the family open.

At **r10.24**, the scan shows a low rounded loop
without the raised bowl and descending foot at the
predicted witness **v5.12**. The reverse ink also
crosses the base. At **v8.18**, crossed ink is visible,
but the upturned terminal seen at the predicted
**r9.29** is obscured by the opposing horizontal and
uprights. At **r19.31**, the apparent bar and strokes
are faint and the registered reverse is clipped at
the folio edge. The prediction of the same family as
**v3.18** remains tentative. These comparisons leave
v8.18 unclassified. The combined ledger retains the earlier
image assignments at r10.24 and r19.31. Also open are the
previously checked **r19.11** and **r19.14**.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-one-sided.jpg \
    v1.6 r5.28 r19.31 v3.18 r10.24 v5.12 v8.18 r9.29 r19.11 r9.28
~~~

### Comparing the upper marks on numeral-three shapes

A crop comparison of numeral-three candidates finds no
second raised seven like **v1.6**. At **v13.22**, the
detached top mark is a short horizontal, as at **v6.28**,
**v9.29** and **v15.13**. The rounded upper and lower
lobes are visible on the verso. The crossing upright
and lower spot coincide with the darker recto ink.
Assign v13.22 to the three with upper bar family
**v6.28**. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-three-comparison.jpg \
    v1.6 v13.22 v6.28 v9.29 v15.13 v1.28
python targets/medici733/last_line.py > /tmp/medici-reviewed.tsv
~~~

### Comparing unresolved marks shaped like a seven

Check the ten unassigned ledger positions whose shape descriptions
contain *seven* against the six classified families with that
upper mark. Keep the upper sign and its base separate when
comparing the two registered faces.

At **r4.7** and **r9.10**, the darkest parts of the apparent
stack coincide with dark opposing ink. At **r8.20** and
**r11.21**, a detached angular mark is visible above a
wide base, but opposing strokes cross the lower structure.
At **v15.5**, the upper mark is clear and the registered
recto accounts for part of the bracket below. The remaining
horizontal alone is insufficient to assign the bar-and-seven
family **v1.12**. At **r23.1**, the apparent seven overlaps
upright strokes on the reverse. At **r23.28**, the visible
seven sits between two short horizontals with little opposing
ink in the corresponding crop. At **v9.5** and **v10.2**,
the diagonal is at the height of the main sign. Neither gives
a second example of the detached seven above a numeral three
at **v1.6**. These checks add no family assignments.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-seven-open.jpg \
    r4.7 r8.20 r9.10 r11.21 r23.1 r23.28 v1.6 v9.5 v10.2 v15.5
python targets/medici733/inspect_signs.py SCANS /tmp/medici-seven-controls.jpg \
    v2.22 r18.7 v1.12 r6.10 r5.19 v7.2
~~~

### Verso loops with descending stems

Compare the four P-shaped or descending loop candidates with
the established **v3.13** and **v1.2** families. At **v10.7**,
a broad rounded bowl and short lower tip are visible in the
foreground. The long oblique downstroke through that area is
much clearer on the recto. The bowl differs from the small
right-hand loops on tall staffs at the two controls.

At **v9.25**, the right-hand dots have matching recto
positions, so they are poor evidence for a dotted variant.
Its downward stem is longer than the secure foreground tip
at v10.7. At **v11.16** and **v11.22**, the descending
shapes follow dark strokes in the registered recto. At
**v9.24**, the lower loop similarly overlaps a recto curve.
The short open body of **v13.15** sits over a dense group of
recto uprights and lacks the clear horizontal tail of
**r10.28**. Leave these positions unassigned.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-verso-loop-candidates.jpg \
    v9.25 v10.7 v11.16 v11.22 v3.13 v1.2 v9.24 r6.21 v13.15 r10.28 v11.14 v8.20
~~~

### Unassigned signs by line position

Before the latest assignment, the first and last three positions
of each recto line had 18 and 10 unresolved signs respectively
out of 69 each. Interior positions had 129 out of 552. On the
verso the corresponding counts were 6 and 4 out of 45 each at
the ends and 87 out of 327 in the interior. These are counts in
the reviewed stream, so they describe the unresolved work and
also reflect which signs have been examined. Recto line 17 had
the most unresolved positions on a single line, 14 of 33.

At **r17.1**, a dark upright crosses a short horizontal, matching
the plain cross at **r1.3**. The curved and slanted writing visible
on the registered reverse does not account for the straight upright
or the crossbar. Assign r17.1 to that family. At **r17.3** and
**r17.15–16**, opposing ink obscures the lower strokes. The ring
at **r17.32** also has a faint ring at the corresponding reverse
position. Those positions remain open. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-r17-target.jpg \
    r17.1 r1.3 r17.3 r15.10 r17.11 v3.13 r17.12 r17.18 r17.25 r17.32 r17.15 r17.16
python targets/medici733/last_line.py > /tmp/medici-reviewed.tsv
~~~

### Underlined right-terminal bar at r17.18

At **r17.18**, the long horizontal ends at a short upright
on the right. A shorter detached horizontal sits below it.
The registered verso has a sloping stroke through the left
side and a curve by the right end, but it lacks the short
underline. The placement of the upright and underline
matches **r15.12**, **v3.10** and **v7.21**. This confirms
the existing r17.18 assignment in the final export.

At **r17.25** the dots are visible but opposing writing
obscures the positions of the lower uprights. At **r17.12**
and **r17.13** the neighboring cups and tall strokes overlap
opposing writing, and **r17.33** remains faint at the edge.
Leave their families open. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-r17-underline.jpg \
    r17.18 r15.12 v3.10 v7.21
python targets/medici733/last_line.py > /tmp/medici-reviewed.tsv
~~~

### Plain ring at v10.8

At **v10.8**, the dark closed oval matches the body at
**r2.17** and **v3.25**. The small apparent mark near the
oval's lower right coincides with a dark dot below the
recto bracket. The bracket's upper stroke and right upright
are also visible through the verso. The ring itself is
clear on the verso. Assign **v10.8** to plain ring **r2.17**.
The coordinate export now has **855 of 1,107** assigned
positions in 97 families.

At **v10.20**, a curl and an upright on a horizontal base are
visible, but two nearby horizontal strokes and overlapping
recto ink make the extent of the sign uncertain. At **v10.28**,
the curl is below and to the left of the apparent bar, whereas
the comparable bar-and-curl family **v5.1** has its curl above.
Both positions remain open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v10-ring.jpg \
    v10.8 r2.17 v3.25 v10.20 r5.17 v10.28 v5.1 r6.6
python targets/medici733/last_line.py > /tmp/medici-reviewed.tsv
~~~

### Upright with upper curl at v7.14

At **v7.14**, an upright rises from the middle of a short
horizontal base, and a detached rising curl sits above and
to its right. The curl is much darker on the verso than at
the registered point on the recto. The top of the upright
and the placement of the curl match **r5.17**. Assign v7.14
to that family. By comparison, **v7.19** has two clear dots
but its terminal upright is dark on both faces, and **v8.6**
has almost the same closed outline on both faces. Leave the
two family assignments open. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v7-curl.jpg \
    v7.14 r5.17 r6.6 v10.20 r17.6 v7.19 v8.6 r2.17
~~~

### Upper marks on unresolved corners and brackets

At **v4.4**, the upper bar and the left upright of the
corner are both dark on the verso. The right-side strokes
align with recto ink. At **r20.11**, the corresponding
verso crop contains an overbar, much of the underlying
body and the lower dots. The two positions therefore
supply unequal evidence for a repeated corner with an
overbar. At **r13.5**, the upper dot has a counterpart
in the registered verso and the lower right upright is
more distinct there. The corner remains unassigned.

At **r5.21**, the overbar and main outline resemble the
left-open bracket family **r15.1**. A dark short foot
below the right upright remains visible on the recto,
unlike the bracket controls. At **v7.6**, a raised
inverted T is visible as well as the lower bar, while
the control **r5.28** has the lower bar only. At
**v13.18**, the dots coincide with a cluster of dots
on the recto. Leave those bracket families open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-overbar-corner.jpg \
    v4.4 r20.11 r13.5 r13.12 r15.26 r15.17
python targets/medici733/inspect_signs.py SCANS /tmp/medici-bracket-controls.jpg \
    r5.21 v7.6 v13.18 r5.28 --family r15.1
~~~

### Mixed flank comparisons and the foot at r2.26

Compare three neighboring signs around each open position,
using complete families for some neighbors and base shapes
for the others. Keep the predicted center at family level
and use the same nonoverlap rule as `context_predictions.py`.
With two signs to the left and one to the right, the pattern
family–base–family returned 34 correct and 18 incorrect
predictions on classified signs. It proposed **r10.28** at
**r2.26**. The scan rejects that proposal. The recto has an
upright with a rightward foot, and a detached rising curl
above and to the right, matching **r6.6** and **v13.19**.
On the registered verso the nearest upright continues down,
whereas the recto upright rises from the foot. Assign
**r2.26** to **r6.6**.

With one sign to the left and two to the right, the pattern
base–base–family returned 38 correct and 12 incorrect
predictions. It proposed **v2.21** at **r7.9**. The square
outline with a slanted leg is clearer on the registered
verso than on the recto, so it cannot establish that family.
The counts precede the r2.26 assignment. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-mixed-context.jpg \
    r2.26 r21.23 r10.28 r7.9 v4.20 v2.21
python targets/medici733/inspect_signs.py SCANS /tmp/medici-r226.jpg \
    r2.26 r6.6 v13.19
~~~

### Right arm and curl at v1.23

The dark upright at **v1.23** extends below the junction
with its rightward arm. A detached rising curl sits above
the arm. The same placement occurs at **r7.30**. The
nearby reverse diagonal does not account for the verso
horizontal, and the curl is darker and sharper on the
verso. The arm meets the upright near its midpoint,
whereas the rightward foot of **r6.6** meets the bottom
of the upright. Assign **v1.23** to **r7.30**.

At **v15.21**, the apparent curl and much of the body
appear strongly on the registered recto. At **r16.4**,
the foot and second upright overlap opposing ink and
the next sign. These two remain open. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v123.jpg \
    v1.23 r7.30 r15.3 r6.6 r16.4 v15.21
~~~

### Overbarred cross and ring on the recto

At **r13.26**, a horizontal crosses a dark short upright,
with a longer detached bar above. The registered verso
has a tall curve and irregular lower strokes. It lacks the
detached bar and the straight central upright of the cross.
The recto matches the overbarred cross **r2.23**.

At **r20.26**, a rounded ring and a short detached bar are
visible without competing strokes in the registered verso
crop. Their placement matches the overbarred ring **r4.21**.
Add both assignments. At **r13.17**, the dark reverse
includes a lower enclosure, so the outline of the overbarred
body still cannot be classified securely. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-overbars-new.jpg \
    r13.13 r13.17 r16.21 r13.26 r2.23 r20.26 r4.21
~~~

### Exact repeats after seven more sign assignments

Compare the current coordinate stream with the seven positions
added since `c21e9626e` masked again. Keep the two sides separate
and split the verso at line 12, as in the context comparison.
Count only fully classified family sequences with two disjoint
occurrences. In both streams there are 30 distinct repeated
triples, 15 quadruples, nine sequences of five, three of six
and one of seven. There are none of eight. The seven-sign
match still starts at **r6.21** and **v2.16**. It has different
classified predecessors and different classified followers at
the next position where both sides can be read. The new
assignments therefore improve transcription coverage without
extending the longest exact match.

~~~python
from collections import defaultdict

from last_line import transcription

recent = {"r17.1", "v10.8", "v7.14", "r2.26", "v1.23", "r13.26", "r20.26"}
for masked in (recent, set()):
    sections = defaultdict(list)
    for face, line, ref, _, _, family, *_ in transcription():
        sections[face, face == "v" and int(line) >= 12].append(
            (ref, "?" if ref in masked else family)
        )
    for size in range(3, 9):
        index = defaultdict(list)
        for section, rows in sections.items():
            for start in range(len(rows) - size + 1):
                refs, families = zip(*rows[start:start + size])
                if "?" not in families:
                    index[families].append((section, start, refs[0]))
        repeated = [
            [ref for _, _, ref in hits] for hits in index.values()
            if any(a[0] != b[0] or abs(a[1] - b[1]) >= size
                   for a in hits for b in hits)
        ]
        print(bool(masked), size, len(repeated), repeated if size >= 7 else "")
~~~

### Longer repeats with up to two unresolved positions

Keep the same sections as in the exact family comparison.
Compare disjoint windows of lengths 8–11 with up to two
aligned positions unresolved. Require equality wherever
both positions have assigned families. The sole match is at
length eight, starting at **r6.21** and **v2.16**. It pairs
the unresolved **r7.1** with **v2.23**, whose family is
the overbarred gate **r22.29**. At r7.1, opposing writing
crosses the dark central strokes and the detached overbar
and gate are unclear. The image leaves r7.1 open. There
were no compatible windows of lengths 9–11 under this test.

With `sections` as built above for the current export:

~~~python
from itertools import combinations

for size in range(8, 12):
    windows = [(sec, i, rows[i:i + size]) for sec, rows in sections.items()
               for i in range(len(rows) - size + 1)
               if sum(k == "?" for _, k in rows[i:i + size]) <= 2]
    for (sec, i, a), (other, j, b) in combinations(windows, 2):
        if sec == other and abs(i - j) < size:
            continue
        gaps = [(p, k, q, h) for (p, k), (q, h) in zip(a, b) if "?" in (k, h)]
        if len(gaps) <= 2 and all(k == h or "?" in (k, h)
                                 for (_, k), (_, h) in zip(a, b)):
            print(size, a[0][0], b[0][0], gaps)
~~~

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-repeat-extension.jpg \
    r7.1 v2.23 r22.29 r6.21 v2.16
~~~

### Block-shuffle comparison for the seven-sign repeat

Run `python targets/medici733/repeat_shuffle.py` on the final
export. Each shuffle keeps the unresolved positions fixed,
permutes independently within each of the three sections used
above and holds the family counts fixed. Shuffling intact
pairs or triples preserves the immediate ordering inside those
blocks. Adjacency between blocks is free to change. In 2,000
trials per block size, the counts of streams with a disjoint
exact repeat were:

| Block size | At least five signs | At least six signs | At least seven signs |
| --- | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 |
| 2 | 2 | 0 | 0 |
| 3 | 15 | 3 | 0 |

The seven-sign repeat is unusual under these particular
randomizations. The shuffles break longer dependencies,
so this comparison cannot distinguish a repeated plaintext
phrase from a repeated cipher convention or copied formula.

### Document 734 as a comparison for the shuffle test

Run `python targets/medici733/repeat_shuffle.py --control-734`
on the 259 active signs of the neighboring document, keeping its
nulls in the cipher stream. The longest disjoint repeat has five
signs, `W N W B K`, at 09.5 and 11.18. The existing key gives
four letters, `ssip`, and one null at both occurrences.

| Block size | At least five signs | At least six signs | At least seven signs |
| --- | ---: | ---: | ---: |
| 1 | 47 | 2 | 0 |
| 2 | 100 | 9 | 0 |
| 3 | 163 | 17 | 1 |

Each row again uses 2,000 trials. The neighboring cipher shows
that a repeated cipher span can contain a repeated null as well
as repeated letters. It also has a different sign distribution
and a shorter stream, so these counts are a comparison, not a
calibration of the significance of the seven-sign repeat in 733.

### Testing whether a single null family hides a longer repeat

Delete each of the 97 classified families in turn, across
the whole 733 transcription. Keep the same section boundaries
and retain unclassified positions as barriers to exact matching.
Count only disjoint repeats that span a deleted sign in at least
one occurrence. No deletion creates a fully classified repeat
of seven, eight or nine remaining signs. The established
seven-sign repeat remains the longest confirmed match.

In 734, removing the 21 known nulls produces a different
five-sign repeat, `V U W W B`, at 05.18 and 09.3.
The active-stream repeat `W N W B K` shortens to four
signs. The control shows that removing nulls can change
which passage ranks first. The 733 test is specific to a
single null family and exact family equality.

With the current unmasked `sections` from the exact-repeat
comparison above, reproduce the 733 test with:

~~~python
for size in (7, 8, 9):
    hits = []
    candidates = {k for rows in sections.values() for _, k in rows} - {"?"}
    for omitted in sorted(candidates):
        index = defaultdict(list)
        for section, rows in sections.items():
            retained = [(i, p, k) for i, (p, k) in enumerate(rows) if k != omitted]
            for start in range(len(retained) - size + 1):
                positions, refs, keys = zip(*retained[start:start + size])
                if "?" in keys:
                    continue
                lo, hi = positions[0], positions[-1]
                skipped = hi - lo + 1 > size
                for other, prior_end, prior_ref, prior_skipped in index[keys]:
                    if (other != section or lo > prior_end) and (skipped or prior_skipped):
                        hits.append((omitted, prior_ref, refs[0]))
                index[keys].append((section, hi, refs[0], skipped))
    print(size, hits)
~~~

### Eight matching bases with one differing mark

Index disjoint repeated windows by base shape in the same
three sections as above, excluding unclassified positions.
There are three pairs of length seven, one of length eight,
and none of length nine or ten. The eight-base pair begins
at **r1.13** and **v5.6**. Seven complete families agree.
In the fifth position, **r1.17** and **v5.10** both use
the right-arm base. The visible marks are a curl on the
recto and two separate dots on the verso, matching the
respective controls **r7.30** and **r10.17**. The other
strokes visible on the opposing faces do not make the
two upper marks alike. Keep the family distinction.
This pair isolates one mark change within otherwise
identical sign sequences. It supplies no plaintext value
for either mark.

With the current `transcription()` export:

~~~python
from collections import defaultdict
from itertools import combinations

sections = defaultdict(list)
for row in transcription():
    face, line = row[:2]
    sections[face, face == "v" and int(line) >= 12].append(row)
for size in range(7, 11):
    index = defaultdict(list)
    for section, rows in sections.items():
        for start in range(len(rows) - size + 1):
            window = rows[start:start + size]
            bases = tuple(row[6] for row in window)
            if "?" not in bases:
                index[bases].append((section, start, window))
    for hits in index.values():
        for (sec, i, a), (other, j, b) in combinations(hits, 2):
            if sec != other or abs(i - j) >= size:
                print(size, a[0][2], b[0][2],
                      [(x[2], y[2]) for x, y in zip(a, b) if x[5] != y[5]])
~~~

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-base-repeat.jpg \
    r1.17 v5.10 r7.30 r10.17
~~~

### How often different marks share an exact context

Group classified center signs by their base shape and
identical fully classified flanks at family level. Across
all bases, there are five pairs with different center
families and one identical neighbor on each side. With two
or three matching neighbors on each side, the sole pair
is the curled and dotted right arm at **r1.17** and
**v5.10**. No pair shares four neighbors on each side.
The curl and two dots have no second instance of this
contextual correspondence. This leaves a possible shared
value to test against a key or plaintext, with no other
equivalent contexts to corroborate it.

Use the same `sections` from the preceding base comparison:

~~~python
for width in range(1, 5):
    index = defaultdict(list)
    for rows in sections.values():
        for i in range(width, len(rows) - width):
            center = rows[i]
            flanks = rows[i - width:i] + rows[i + 1:i + width + 1]
            families = tuple(row[5] for row in flanks)
            if center[5] != "?" and "?" not in families:
                index[center[6], families].append((center[5], center[2]))
    pairs = [(a, b) for hits in index.values()
             for a, b in combinations(hits, 2) if a[0] != b[0]]
    print(width, len(pairs), pairs)
~~~

### Testing one shared value at a time

The final export contains 117 unordered pairs of distinct
families sharing a base. Merge each pair in turn for comparison
only, keeping the three sections and excluding unresolved signs
from exact matches. Require the matching windows to differ in
the original family stream. The curled and dotted right arm
(**r7.30**, **r10.17**) is the only pair that creates a new
disjoint repeat at lengths six, seven or eight. All of its
new repeats at those lengths are overlapping subwindows of
one passage pair, starting at **r1.13** and **v5.6**.
A single merge therefore yields one longer match and no
second independent passage of comparable length. The
transcription retains both families.

With `sections` from the base-window comparison above:

~~~python
variants = defaultdict(set)
for rows in sections.values():
    for row in rows:
        if row[5] != "?":
            variants[row[6]].add(row[5])

for size in (6, 7, 8):
    for families in variants.values():
        for first, second in combinations(sorted(families), 2):
            index = defaultdict(list)
            for section, rows in sections.items():
                for i in range(len(rows) - size + 1):
                    window = rows[i:i + size]
                    original = tuple(row[5] for row in window)
                    if "?" not in original:
                        key = tuple(first if k == second else k for k in original)
                        index[key].append((section, i, window[0][2], original))
            for hits in index.values():
                for a, b in combinations(hits, 2):
                    if a[3] != b[3] and (a[0] != b[0] or abs(a[1] - b[1]) >= size):
                        print(size, first, second, a[2], b[2])
~~~

### A nine-sign repeat with one family difference

Compare fully classified disjoint windows of length 7–11,
allowing exactly one position to differ. Across the same
three sections there are nine pairs of length seven, four
of eight, one of nine, and none of ten or eleven. The
nine-sign pair begins at **r9.19** and **r19.2**. Its
fourth sign is an overbarred cup (**r9.22**, family
**r1.18**) in one passage and an overbarred left-open curl
(**r19.5**, also seen at **v9.2**) in the other. The
scan shows a low cup with a right rim at r9.22 and a
left-open curl with a horizontal lower return at r19.5.
This difference survives comparison with the registered
reverse. Keep both families in the transcription.

Using the same `sections` of export rows as in the
base-shape comparison:

~~~python
for size in range(7, 12):
    index = defaultdict(list)
    for section, rows in sections.items():
        for start in range(len(rows) - size + 1):
            window = rows[start:start + size]
            refs = tuple(row[2] for row in window)
            keys = tuple(row[5] for row in window)
            if "?" in keys:
                continue
            for j in range(size):
                signature = j, keys[:j] + keys[j + 1:]
                for other, prior, seen, value in index[signature]:
                    if (section != other or start - prior >= size) and value != keys[j]:
                        print(size, seen[0], refs[0], seen[j], refs[j], value, keys[j])
                index[signature].append((section, start, refs, keys[j]))
~~~

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-nine-variant.jpg \
    r9.22 r19.5 r1.18 v9.2
~~~

### The corner predicted at v9.18

The one-sign flanks of v9.18 match those at r23.11.
That gives a contextual prediction of the r15.8
corner with a detached rising curl. Check the
same-line control v9.26 and the upper-verso
example v2.9 as well as the recto witness.

The two verso controls have a dark detached
curl directly above the corner. At v9.18 the
upper-right marks are over the following sign.
The area directly above the corner has no
comparable curl. Dark parallel strokes cross the
right part of the corner and are also present
on the registered reverse. The corner-like
base can be seen, but its mark and right edge
remain unresolved. The match of the flanks
does not establish the predicted marked family.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v9-context.png \
    --context v9.18 v9.26 v2.9 r23.11
~~~

The other corner families provide a check on the
lower marks at v9.18. The same-line v9.9 and
recto r10.20 both have two distinct dots below
the stroke. At v9.18 only one faint fleck is
visible in the corresponding area. The raised
inverted T of r13.29 and v6.6 has a detached
horizontal bar with a short centered upright.
There is no matching raised form at v9.18.
The extended concordance has an unmarked
upper-left corner family, listed under r15.26.
Compare that family separately below.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v9-corner-dots.png \
    --context v9.18 v9.9 r10.20 r13.29 v6.6
~~~

#### Comparison with the unmarked corner

The latest coordinate transcription assigns four signs
to the plain upper-left corner family. The first three
are r15.26, v5.27 and v14.19. The later last-line
review also assigns v12.5 after comparing the apparent
upper marks against the reverse. The right side of
v9.18 overlaps extra ink on the reflected reverse,
so the plain form is possible.

The first three classified plain corners precede a
looped bar with two ticks below. At v12.5–6 the plain
corner instead precedes r10.28, the looped bar with
two ticks above. This is the same following family
as at v9.18–19. The other flanks differ: a cup on a
stem and foot precedes v9.18, while a raised dotted
horizontal precedes v12.5. The one-sided match makes
the plain corner a plausible candidate. Keep the
position open because the right contour and lower
fleck remain ambiguous on the image.

To reproduce the count, run `transcription()` from
`last_line.py` and list the successor of every row with
family r15.26. Keep successors on the same line.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v9-plain.png \
    --context v9.18 v9.19 r15.26 v5.27 v14.19 v12.5 v12.6
~~~

[Extended sign table](further-shapes.tsv)
· [Later sign review](last-line-review.tsv)

### The cup with two overbars at r5.23

The open cup and both short horizontal bars above
it are dark on the recto. The registered verso
shows lighter traces of both bars. Its darker
upright and horizontal run through the lower
right of the cup and across the adjacent signs.
The two overbars lie clear of those opposing
strokes and belong to the recto form.

The cup matches the general base of r1.18 and
r19.27. The first has one overbar and the second
has two near-vertical ticks. At r5.23 the marks
are two horizontal bars of similar length, one
above the other. Record this as a distinct
one-occurrence shape in the manuscript notes. The
coordinate export requires two occurrences before
assigning a family. Its letter or code value remains
open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-double-bar-cup.png \
    --context r5.23 r1.18 r19.27 r20.2 v15.24
~~~

#### Checking other double-bar candidates

At r17.15 two horizontal traces are visible above
the crowded baseline. The lower one merges visually
with dark reversed script. The outline below the
bars is too interrupted to establish a single cup.
At v14.28 the two horizontal strokes are clearer,
but the low right angle belongs in the area of
the following bracket, and there is no visible cup
under their centers.

The double overbars at v8.28 and r14.25 show that
the same mark is used above an angular seven. The
cup at v8.29 follows that seven and carries a
separate single bar. The two bars at r5.23 sit
above one isolated cup. None of these comparisons
adds a second occurrence to that form.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-double-bars.png \
    --context r5.23 r17.15 v14.28 v8.28 r14.25 v8.29
~~~

### The ticks between r4.17 and r5.18

The original ledger describes r5.18 as a right-footed
upright with two ticks above. The full-height crop
instead aligns the ticks with r4.17, the looped bar
above. The bar is centered at x700 and the upright
at x686. The ticks sit under the bar's loop, as
below the other classified r15.9 examples. They
are separated from the upright by a visible band
of paper. The rising curl to the left belongs to
r5.17. The angular mark to the right sits over
the cup at r5.19.

This leaves a visible upright and right foot at
r5.18, without a secure attached mark. Candidate
r7.19 has a short separate lower stroke in dark
overlap. Candidate r12.15 has heavy reverse traces
across the foot. Neither supplies a clear second
example of the same full outline. Keep the upright
unassigned and retain the ledger's original note
for comparison.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-foot-controls.png \
    --context r5.18 r4.17 r5.17 r5.19 r7.19 r12.15 r15.9
~~~

### Dots below the left-footed upright at r23.19

At r23.19 the upright ends in a leftward foot, and
two separate dots lie beneath that foot on the recto.
The right-footed family v8.1 also carries two lower
dots, but its horizontal extends in the other
direction.

The left-footed control r16.19 belongs to the family
with dots to the left, above the level of its foot.
At r17.21 the candidate side dot lies between the
neighboring dark forms. The clear low pair farther
right sits under the separate stem and base at
r17.22. The apparent low dots in that wider crop
therefore do not supply a match for r23.19.
The left-footed form with dots below is clear at
r23.19, but remains unpaired in the export.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-left-foot.png \
    --context r23.19 r17.21 r17.22 r16.19 v8.1
~~~

### Centered upright with a detached underline at r20.27

The upright at r20.27 meets its base near the middle, and a
short detached stroke sits below the base. Both are clear on
the recto. The plain centered upright v6.9 provides a control
for the base. The underlined family represented by r15.12
has its upright at the right end of the base.

The closest candidate is v4.15, which has a centered upright
and a short lower stroke. A dot also appears below the lower
stroke. The aligned recto has crossing ink near the right
end of the lower stroke, so this crop does not settle the
lower detail. At v8.14, the base extends right from the stem,
and a reverse stroke crosses its right end. At r19.8,
opposing writing runs across the area of the proposed
underline. Keep r20.27 unpaired pending a clearer match.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-uprights.png \
    --context r20.27 r19.8 v4.15 v8.14 v6.9 r15.12 v3.10 v7.21
~~~

### Lower strokes at v7.13

At v7.13 a dark left upright meets a long upper arm. A
second horizontal extends right from the upright, and a
shorter stroke sits under its right half. On the aligned
recto, an I-shaped sign occupies the right half of this
cluster. Its bottom bar aligns with the lowest stroke, and
its top bar falls across the right end of the middle
horizontal. The part of the middle horizontal nearest the
left upright extends beyond that overlap.

The plain right-arm control v7.30 has one horizontal.
The underlined corner r15.17 has a detached underline
below the lower end of its left stem. At v7.13 the middle
horizontal meets the stem above its lower end. Keep v7.13
unassigned because the overlap leaves the right ends of
the lower strokes uncertain.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-v713.png \
    --context v7.12 v7.13 v7.14 v7.30 r15.17
~~~

### A fourth right-footed upright before the zigzag

At r13.19 the stem turns right and a clear lower dot
lies beneath the corner. The probable upper dot overlaps
writing showing through from the verso. The lower dot
and the orientation agree with the three established
members of family v8.1, at r15.4, v8.1 and v9.6.

Each of those three is followed by the zigzag r2.3,
as is r13.19. Their next signs after the zigzag differ.
The matching visible strokes and the repeated two-sign
sequence together support adding r13.19 to v8.1.
The upper dot remains uncertain in the image. The combined export assigns 886 of 1,104 positions in 98 families.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-right-foot.png \
    --context r13.19 r15.4 v8.1 v9.6
~~~

### The bar over a reverse loop at r13.9

The dark horizontal at r13.9 runs across a dense
looped patch. In the aligned verso the patch contains
a dark rounded loop. The recto view preserves a dark
horizontal across the top of that patch, but the
connection between the bar and a downward dip is
unclear. At r8.19 and r6.21, the downward dip is
continuous with the recto bar and the aligned verso
shows different dark strokes in that position.

The adjacent signs around r13.9 match the context
of v8.3, an angular sign with two dots below. The
recto crop does not establish that angular form or
its dots. Retain the provisional plain loop from #1809 at r13.9. Both the looped-bar
comparison and the contextual prediction depend on
details obscured by the opposing writing.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/medici-r139.png \
    --context r13.9 r8.19 r6.21 v8.3
~~~

### The terminal bar at v11.20

The context comparison points from v11.20 to r22.16.
At r22.16 the horizontal projects rightward from a
left upright, with a detached rising curl above.
The plain right-arm form v7.30 has the same orientation.

At v11.20 the visible lower horizontal instead runs
into a dark upright on the right. The aligned recto
shows dark writing across the upper part of the
cluster. The short upper strokes therefore give little
support for a detached curl on the verso. The
opposite terminal placement also weighs against
the contextual match. Retain v11.20 as unassigned.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-v1120.png \
    --context v11.20 r22.16 v7.30
~~~

### The descending stroke under the barred three at v15.8

The context comparison suggests v14.24, a horizontal
bar under a detached seven. At v15.8 the upper mark
is a short bar and the main shape has two rounded
lobes. The barred threes at v15.13 and v6.28 are
better controls for those strokes.

The long descending trace at v15.8 sits near a rising
stroke on the aligned recto, next to a dark low bar.
The lower end of this cluster is therefore difficult
to trace on the verso. The descending three-like
forms at v15.10 and v13.7 do not have the same clear
overbar. Keep v15.8 open pending a clearer separation
of the stem from the reverse writing.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-v158-controls.png \
    --context v15.8 v14.24 v15.13 v6.28 v15.10 v13.7
~~~

### The closed outline at v8.6

Compare v8.6 with the plain rings v2.28 and r23.14.
The latter two have curved sides and rounded tops.
At v8.6 the right edge is nearly vertical and its
junction with the bottom is more angular. The
aligned recto also shows that angular edge at the
same location. In contrast, the recto aligned with
v2.28 shows a much fainter outline than the verso.

The angular outline at v8.6 may belong to an opposing
stroke cluster. The small size alone gives insufficient
evidence to assign the plain ring family r2.17. Keep
v8.6 open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-rings-next.png \
    --context v8.6 r2.17 v2.28 r4.23 r23.14 v10.8
~~~

### Two dots over the terminal at v7.19

The closest same-line control is v7.23, already in
the family r17.6. Its two dots sit above the bar to
the left of the terminal upright. The dots at v7.19
sit in a comparable position, but the aligned recto
also shows both spots. The terminal at v7.19
continues down much farther than the one at v7.23.
That continuation is especially dark on the recto.

The orientation of the visible verso bar supports
the comparison. The two faces leave the terminal's
length and the dots' ownership uncertain. Keep the
earlier decision to leave v7.19 unassigned.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-v719-controls.png \
    --context v7.19 v7.23 r17.6 r22.26 r23.22
~~~

### Terminal bars with a curl below

At v10.28 the horizontal ends in a rising upright
on the right. The detached curl is below its left
end. Both strokes are darker on the verso than
in the aligned recto. At v3.19 the same elements
are visible. The aligned recto has a dark angled
stroke above its crossing, while the lower curl
in the verso view is stronger and lies to the left.

Group these two signs as v10.28. Their lower curl
distinguishes them from the upper-curl family v5.1.
The pair contributes two of the 886 assigned signs in the combined export.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-curl-low.png \
    --context v10.28 v3.19 v5.1 r20.1
~~~

### The curl above the overlapping strokes at r12.2

There are two separate rising curls above r12.2 and
r12.3. Both are darker on the recto than at the
aligned points on the verso. The second curl is
over the corner and inverted T of the established
family r12.3. The first is over a dense patch that
aligns with ordinary script on the verso. The long
downstroke to the right of that patch is especially
clear on the verso.

The first curl looks like a recto mark. The base
under it is harder to identify. The control r7.30
has a clear rightward arm from a left upright, and
v5.1 has its upright at the right terminal. At
r12.2 opposing strokes obscure the point where
the arm meets the upright. Keep the position open.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-r122-near.png \
    --context r12.1 r12.2 r12.3 r12.4 r7.30 v5.1
~~~

### Dots under the bracket candidates v9.13 and v10.25

At v9.13 the dark terminal is to the right of the
two short horizontal strokes. The two low points
also have dark counterparts in the aligned recto.
The open-left outline at v10.25 is less square.
Its lower bar is dark on the verso, while the
rounded patch at its right edge aligns in part
with a dark loop on the recto. The pair of dots
below the bar is clearer on the verso.

The dots at v13.18 sit in a larger cluster that
is also dark on the opposite face. These crops
support recording a possible lower pair with
v10.25. They leave the comparison with a squared
bracket uncertain, so all three positions remain
unassigned.

~~~sh
python targets/medici733/inspect_signs.py SCANS /tmp/med-dot-squares.png \
    --context v9.13 v10.25 v13.18 r15.1
~~~

### A second slant at r13.18, 12 December 2026

The proposed match between r13.17–20 and v9.4–7 predicts a crossed
seven at r13.18. The lower part of its apparent right stroke crosses a
loop visible on the other face. The two scans let us test whether this
part of the stroke is darker on the recto, even if the loop also contributes.

I selected the lower segment after looking at both images. For each row
12 through 19 pixels below the ledger centre of **v9.5**, take the darkest
pixel from x offsets −4 through +12, choosing the leftmost in a tie.
The resulting offsets are 4, 3, 3, 2, 1, 1, 0, 0. Apply them unchanged
at **r13.18**. An independent search there gives 4, 4, 3, 2, 2, 1, 0, 0.
The measurements below use the coordinates from v9.5 throughout.

For each path, compare the eight recto intensities with the reflected
verso under the registration in inspect_signs.py. Shift the registered
verso by every integer offset up to two pixels in each direction. Positive
mean differences indicate darker recto ink.

| Path | Mean recto gray | Range of mean verso minus recto | Fewest darker recto points across 25 shifts |
| --- | ---: | ---: | ---: |
| Transferred | 49.75 | 24.25 to 43.125 | 7/8 |
| Same offsets in reverse order | 73.625 | −11.5 to 27.375 | 3/8 |
| Five pixels right | 121.75 | −39.375 to 22 | 0/8 |
| Five pixels left | 88.875 | −27.875 to −3.875 | 0/8 |

This supports a foreground slant despite the reverse loop. It does not
decide exactly where the slant joins the bar. The comparison was chosen
from the proposed repeat, so counting the resulting four-sign match as
independent confirmation would be circular. The trial assigns r17.5 to
r13.18, giving **887 of 1,104** positions. The main export retains 886.
Neither version supplies plaintext.

From this directory, with the checked archive images in SCANS and Pillow
installed, the final command writes the trial rows without a header.
Diagnostics go to standard error.

~~~sh
python inspect_signs.py SCANS /tmp/crossing.png r13.18 v9.5 r21.24 r17.5
python crossing_trace.py SCANS --trial > /tmp/733-crossing.tsv
~~~

### A second candidate at r6.7 and controls for r13.18

The eight points transferred from v9.5 measure one stroke. How specific
is that test? Exclude v9.5 throughout. Require a darker foreground at
seven or more points for every one of the 25 shifts. This selects only
5 of 29 other crossed sevens and **67 of 856** other classified signs.
It can support the presence of ink but is poor at identifying the sign.

For a separate check, compare a 32 by 52 pixel crop at every centre with
labelled examples from the opposite face. Subtract a fraction of the
registered reverse darkness from the local foreground darkness. Both
are measured relative to Gaussian smoothing at sigma 7. Remove a further
10 gray levels, floor at zero and smooth at sigma 1.4. Sample every other
pixel, centre and normalize each patch. Use the best correlation over
translations of up to four pixels horizontally and eight vertically in
steps of two. Average the two directions of comparison. The closest
opposite-face example supplies the prediction. No neighbouring sign
labels or word guesses enter this test.

| Reverse fraction | Crossed sevens selected / 29 | Others selected / 856 | Closest to r6.7 | Closest to r13.18 |
| --- | ---: | ---: | --- | --- |
| 0 | 24 | 7 | v4.29 | v14.5 |
| 0.4 | 27 | 7 | v14.26 | v11.17 |
| 0.62 | 23 | 5 | v14.26 | v11.17 |
| 0.8 | 20 | 8 | v7.8 | v10.9 |

The same 16 classified crossed sevens passed at all four settings.
No other classified sign did. **r6.7** is the only unassigned sign to
pass at all four. Its ledger description already records two oblique
strokes crossing a horizontal. In the reflected verso, v6.18 accounts
for a short high bar and a stroke sloping down to the right. On the
recto two strokes slope down to the left, as in v14.26. I propose r17.5
at r6.7. The original v9.5 trace misses it.

At r13.18 the closest sign with no subtraction is a different family.
The other three settings support the earlier trial, but the result
depends on how the two faces are separated. At r4.18 the ticks coincide
with v4.10 and the prediction varies. Keep r4.18 open. These controls
are exploratory. The labels come from the same editorial work and
the four settings reuse the same images.

Use the checked scans, Pillow, NumPy and OpenCV. The optional new file
adds r6.7 to the r13.18 trial, giving **888 of 1,104** classified positions.
The main export stays at 886. No letter values are implied.

~~~sh
python inspect_signs.py SCANS /tmp/medici-six.png r6.7 v6.18 v6.19 v14.26 v7.8
OPENBLAS_NUM_THREADS=1 python crossing_controls.py SCANS --trial /tmp/733-two-crossings.tsv
~~~

### Matching across sign families on both faces, 12 December 2026

For each position, find the closest classified example on each face,
excluding the position itself. Use the normalized correlation above
with all 98 families available and v9.5 restored. Compare 32-pixel-wide
patches at three heights and the same four levels of reverse subtraction.
Require one family across both faces and all settings under consideration.
The comparison uses no adjacent sign labels. The marks may extend beyond
the shortest window and the tallest can include ink from adjacent rows.

| Height | Agrees with ledger | Disagrees | Unassigned with a suggestion |
| --- | ---: | ---: | ---: |
| 52 | 174 | 10 | 15 |
| 64 | 174 | 10 | 15 |
| 76 | 174 | 9 | 13 |
| All three | 126 | 2 | 8 |

Only 128 of the 886 classified positions meet the combined rule.
The two disagreements are r14.10 (single or double cup) and v3.25
(plain ring or dot above). Retain the recorded judgements. This test
cannot suggest a family absent from either face. The repeated windows
reuse the same images and labels, so agreement measures stability
under these choices.

**r23.2** is the clearest new proposal. Each of 24 comparisons selects
the cap with a second leg crossing it, r10.25. The left leg starts at
the horizontal. The other extends above it and leans to the right at
the top. Compare r13.25 and r10.13 with the straight legs at r17.7.
The second stroke is faint on the reflected reverse. The ledger
described the crossing before this search.

Keep the other seven unanimous suggestions open. At r7.16 and r20.19
a horizontal or loop on the reverse coincides with the middle dip.
At r18.16 the putative dots overlap the reverse. The predicted plain
arm at v7.13 misses a second horizontal. The bars at v14.28 lack the
clear angular mark of v1.12. At v15.19 a curled bracket is plausible,
but the reverse cup still hides the left edge. The nearby curl at
v15.20 cannot securely be separated from adjoining strokes.

**r4.13** is a separate, less stable proposal. All twelve recto matches
and eleven verso matches give r10.19. One 76-pixel comparison selects
v9.9 instead. At the bottom horizontal the left upright extends a little
below the line and the second upright rises slightly higher, as at
r6.22 and v7.11. The higher horizontal, third upright and dot below
coincide with the stronger inverted T and low marks at v4.15 on the
opposite surface. The optional export tries r10.19 here.

The earlier r13.18 proposal also depends on the crop. Its neighbour
r13.19 matches zigzags on the verso but switches families on the recto.
Keep the ledger's dotted corner there. The lower point is visible
even where the upper point overlaps the reverse.

Run with the same dependencies as crossing_controls.py. The optional
headerless output starts from the reviewed export and changes only
r4.13 and r23.2. Its 888 classified positions include two different
additions from the earlier 888-position crossing trial. Taking all four
suggestions together would give 890 of 1,104. Neither trial changes the
main export or establishes a plaintext value.

~~~sh
OPENBLAS_NUM_THREADS=1 python family_controls.py SCANS --trial /tmp/733-bars.tsv
python inspect_signs.py SCANS /tmp/733-caps.png r23.2 r13.25 r10.13 r17.7 v5.13 v3.20
python inspect_signs.py SCANS /tmp/733-bars.png r4.13 v4.15 r6.22 v7.11 v9.9
~~~

### A third occurrence of the sequence at r6.22–24 and v2.17–19

The provisional assignment at **r4.13** completes the same three marked
signs at r4.13–15. The two existing copies continue with a curled bracket
open on the left. At r4.16 the rising curl sits over an upper-left corner.
Stop the match at three. The scan comparison originally used r6.22 as
a close example. Removing both r6.22 and v2.17 from the available examples
still gives the proposed baseline with two uprights in 23 of 24 comparisons.

To check other opportunities for such a match, start from the 886-position
classification. Allow line breaks but stop at the page turn and the clear
passage before v12. The 333 three-sign windows with one gap cover 173
different gaps. There are 18 completions at 15 positions that would
reproduce an already classified sequence seen at least twice. For each,
exclude the corresponding signs in all the complete copies and repeat
the nearest-image test on each face, at three heights and four reverse
weights. Only four completions receive any support.

| Gap | Proposed family | Recto / 12 | Verso / 12 |
| --- | --- | ---: | ---: |
| r4.13 | r10.19 | 12 | 11 |
| r7.23 | r10.18 | 3 | 9 |
| r19.11 | r10.22 | 0 | 5 |
| v7.19 | r16.21 | 0 | 2 |

The bowl at r7.23 resembles r10.18 and v5.5, but the foot intersects
a reverse stroke. Keep it open. Another opportunity is **v13.12** in the
loan continuation. The following two signs match r4.14–15, but no
comparison picks r10.19 at v13.12. A slant descends below its bar where
the proposed family has two rising strokes. Do not extend the sequence
there. These comparisons reuse the same scans and are exploratory.

The combined trial counts pairs of disjoint occurrences, including
shorter windows within longer ones. It adds eight pairs of length two,
four of length three and one of length four. Removing each proposal
in turn gives the following losses. The final column excludes the
corresponding signs in all new exact matches involving that position.

| Removed | Pairs lost | Longest lost | Image votes from remaining examples / 24 |
| --- | ---: | ---: | ---: |
| r4.13 | 4 | 3 | 23 |
| r6.7 | 2 | 2 | 17 |
| r13.18 | 5 | 4 | 17 |
| r23.2 | 2 | 2 | 24 |

The four-sign pair is the one that suggested r13.18. At r23.2–4 the
three **bases** match r9.31–33 and r19.15–17. The detached seven above
the right arm at r23.4 limits the full match to two signs. At r6.6–8
the bases match r2.26–28, but the final terminal bar has dots below
instead of a seven above.

Generate the two trial files as described above. The command below checks
their disjoint changes and writes a new headerless file with all four
proposals (890 of 1,104). Omit the scans option to run just the repeat
audit and export with standard Python. The main export remains unchanged.

~~~sh
OPENBLAS_NUM_THREADS=1 python combined_trial.py /tmp/733-bars.tsv /tmp/733-two-crossings.tsv --scans SCANS --output /tmp/733-four.tsv
python inspect_signs.py SCANS /tmp/733-three.png r4.13 r4.14 r4.15 r4.16 r6.22 r6.23 r6.24 r6.25 v2.17 v2.18 v2.19 v2.20
python inspect_signs.py SCANS /tmp/733-other.png r7.23 r10.18 v5.5 v13.12 v13.13 v13.14
~~~

### What can a mark tell us about the next sign? 13 December 2026

On folio 741 the choice of mark on a given shape is associated with
the following base. Evidence for a mark having the same function on
*different* shapes is much weaker. Keep the full signs separate in
decipherment trials. No vowel or syllable assignments follow from this.

#### Same base on both faces

Use the reviewed export. For every classified adjacent pair in a physical
line, record the first base, its mark and the second base. Include
`none` as a mark. Retain first bases with at least two observed marks.
Compare each recto occurrence with every verso occurrence having the
same two bases in order. Count how often the first marks agree. As a
control, shuffle the first marks within each first base and face among
eligible occurrences. This preserves both base streams, the gaps and
the mark counts. Repeat in the other direction.

| Neighbour | Equal marks / comparisons | Mean in 9,999 shuffles | Shuffles at least as high |
| --- | ---: | ---: | ---: |
| Following | 106/249 | 68.277 | 0 |
| Preceding | 97/303 | 80.273 | 199 |

The first row includes twelve comparisons of a looped bar followed by
a zigzag. Six recto occurrences and two verso occurrences all have high
ticks on the looped bar. To limit the influence of repeated phrases,
give each ordered base pair total weight one, using the fraction of
its comparisons that agree. For following neighbours the sum is
29.440 across 72 pairs, against 21.026 on average (6 shuffles as high).
For preceding neighbours it is 26.995 across 71 pairs against 21.417
(202 as high). In either direction, restricting to comparisons with
*different* full neighbour signs leaves 32 agreements in 117 comparisons.
The two directions reuse the same manuscript and are dependent.

#### Does this extend across bases?

For each face and focal base, tabulate marks against neighbouring bases.
Subtract each cell's expected count under independence, the product
of its margins divided by the table total. Sum products of recto and
verso residuals for the same mark and neighbour but **different** focal
bases. A positive score means similar departures from expectation.
Shuffle the mark names within each base, applying the same renaming
on both faces. This preserves the entire same-base result above.

| Neighbour and selection | Score | Shuffles at least as high / 9,999 |
| --- | ---: | ---: |
| Following, all | 19.267 | 354 |
| Following, omit unmarked focal signs | 12.491 | 452 |
| Following, omit left-open bracket as focal base | 12.091 | 930 |
| Following, omit right-terminal bar as focal base | 10.591 | 1,267 |
| Preceding, all | −7.309 | 7,697 |

The two omitted shapes were selected after exploring individual bases.
These are sensitivity checks. The first statistic can also arise if
different marks simply distinguish unrelated full signs in repeated
words. Neither test proves a common mark key.

With all four provisional assignments the following-neighbour result
is 107/250, and the different-base score is 20.225 (304 shuffles as high).
Run from this directory with NumPy. The second command uses the optional
combined export from the preceding section.

~~~sh
python mark_context.py
python mark_context.py --trial /tmp/733-four.tsv
~~~

### Distinguishing two correspondents using cipher in May 1522

The [dispatch index](dispatch_pairs.tsv) adds four earlier May comparisons
from Rome to the six already listed. In *Otto di Pratica, Responsive*,
filza 25, Galeotto's dispatches of **7, 8, 10 and 12 May** have filed
decipherments at cc. **48, 42, 60 and 63**, respectively. The 8 May
dispatch comes before 7 May in this file. See the
[2025 inventory, pp. 397–398, notes 6, 7, 9 and 10](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=455).

A second correspondent used cipher during the same period. The following
three partly enciphered dispatches from Zürich have filed decipherments.
In the first entry the inventory gives the name as Bernardino Castellario
(Castellari). The later entries use Castellari.

| Date | Filza and item | Dispatch | Decipherment | Inventory |
| --- | --- | --- | --- | --- |
| 15 April | 22, 182 | 413–414 | 415 | [p. 373, n. 63](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=431) |
| 15 May | 25, 57 | 137–138 | 139–140 | [p. 400, n. 25](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=458) |
| 31 May | 25, 83 | 199–200 | 201–202 | [p. 401, n. 35](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=459) |

In particular, **15 May** supplies three comparisons. The two Roman
dispatches have their decipherments at 102 and 94, while the Zürich
dispatch has its own at 139–140. Test each of the two key sheets dated
1522 against both correspondents before attributing it. A useful test
would reconstruct values from item 46, check item 45 independently,
and compare the result with item 57. A match to both correspondents
could indicate reuse. The inventory supplies no sign values and these
pairings do not establish that either key belongs to 733.

The three index views on [Ilardi reel 58](https://doi.org/10.60600/YU/XKVOWE)
show a title and early alphabetical entries. They do not give a heading
for Galeotto's key. The [public preview of R5899](https://de-crypt.org/decrypt-web/RecordsView/5899)
and [that of R5900](https://de-crypt.org/decrypt-web/RecordsView/5900)
remain insufficient for a reliable transcription.

The script checks the PDF hash and joins entries to their own footnotes
on six selected pages using Poppler's raw text order. It covers these
13 comparisons only. The April Roman additions and less certain
associations described earlier have different wording.

~~~sh
curl -fsSL https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf -o /tmp/responsive-iii.pdf
python dispatch_index.py /tmp/responsive-iii.pdf | diff -u dispatch_pairs.tsv -
~~~

### Spacing inside the same pair on both faces

Run `python -B spacing.py` in this directory. The earlier
[seven repeat comparisons](BASE-PASSAGES.md#leading-and-trailing-gaps-at-the-other-exact-repeats)
look at the ends of repeats. Here the distance measured is **inside**
an ordered pair. Holding the pair fixed helps control for sign widths.

On [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
compare r6.25–26 (x 1112 and 1140, y 521) with r11.4–5 (221 and
253, y 831). On [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)
see v2.20–21 (865 and 890, y 257) and v4.19–20 (800 and 837, y 393).
All four have a bracket with an upper curl followed by a squared loop
with a slant. The bracket follows the same right arm with curl at
r6.24 and v2.19. Their gaps of 28 and 25 pixels fall 12 and 12.5
pixels below their respective line medians. At r11.4 and v4.19
the preceding signs differ from that arm and the gaps fall only
2 and 1.5 pixels below the medians.

Use the reviewed 886 assignments. For each pair type compare every
recto occurrence with every verso occurrence. Require a classified
third sign on the specified side on the same line. Retain pair types
with both matching and differing third signs. Within each type take
the mean absolute gap difference for each group, then give each type
equal weight. Subtract the line median before comparing, including
all foreground gaps on the line when estimating that median.

| Classification | Third sign | Pair types | Comparisons same / different | Mean pixels same / different | Shuffles reaching the observed reduction |
| --- | --- | ---: | ---: | ---: | ---: |
| Family | preceding | 7 | 10 / 22 | 3.071 / 6.447 | 124 |
| Family | following | 9 | 11 / 17 | 2.889 / 5.167 | 526 |
| Base only | preceding | 26 | 42 / 118 | 3.978 / 6.622 | 13 |
| Base only | following | 24 | 28 / 104 | 4.281 / 6.231 | 135 |

Each run shuffles the gap measurements among occurrences of the
same pair on the same face 10,000 times. The script prints raw pixels
(1), line-adjusted pixels (2), then a check excluding the measured gap
and its immediate neighbors from the median (4). For families with
a preceding sign the corresponding means are 3.286 / 6.912,
3.071 / 6.447 and 3.036 / 7.060. Removing any one pair type leaves
at least 2.522 pixels of reduction in the main comparison. Results
are weaker with the following sign. For base shapes alone the raw
following comparison is almost flat at 5.646 / 5.776.

This exploratory check followed inspection of the repeated passages.
Longer repeats contribute overlapping pairs and shuffling does not
preserve local changes in pen spacing. A matching third sign can
also affect how the pen approaches the pair. The observations support
checking internal spacing when comparing repeated groups. They do
not identify word boundaries or supply a plaintext value.

### Two crosses with a rising curl and a low bar

I propose comparing **r15.24 and r21.20** as one new family in a
separate trial. On [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
look for the rising S above the horizontal and a second horizontal
with a short upright below. On [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)
**v2.12** has a similar lower structure but two dots above. Keep
the dotted form separate. No letter value follows.

Compare all 23,653 pairs of the 218 unclassified positions using the
[earlier image comparison](crossing_controls.py). Average correlations
for (height, reverse fraction) of (52, .4), (66, .62) and (44, 0).
Subtract the better of the two signs' best scores against the 886
classified positions. Nine pairs have a positive margin. Two include
v2.12, which is the closest image for both recto signs.

| Pair with v2.12 | Mean correlation | Margin | Rank by margin |
| --- | ---: | ---: | ---: |
| r21.20 | .7008 | .0739 | 1 |
| r15.24 | .6208 | .0008 | 9 |

The second margin is tiny. The two recto forms themselves score only
.5425. The proposed link relies on the upper curl and the lower bar
seen on inspection. Among 142 pairs of classified signs that are each
other's closest image in the full set, 132 share a base and only 120
share the whole family. The unknown signs were harder to classify in
the first place, so those rates cannot be assumed for the new pairs.

#### Which line owns the low bar?

The ledger raises this doubt explicitly for r15.24. The next line has
its own angular seven at r16.27. At r21.20 the next line has dots at
r22.22 and a curl at r22.23. The low bar appears above those marks.
The aligned reverse at r15.24 contributes a triangle to the middle of
the cross. At r21.20 a long reverse stroke runs through the stem.
The continuity of the stem remains uncertain.

Count columns with ink in the best four consecutive rows within
25 pixels of width centered on each sign. Use rows −7 through +6
for the middle and +17 through +30 for the foot. Require grayscale
below 130 and more than ten levels darker than the aligned reverse.
Take the minimum separately for each band across all 25 translations
of the reverse by up to two pixels on both axes.

| Position | Middle | Foot |
| --- | ---: | ---: |
| r15.24 | 11 | 25 |
| r21.20 | 17 | 20 |
| v2.12 | 18 | 24 |
| r17.4 | 6 | 0 |
| v4.13 | 10 | 0 |

Nine of ten existing cross examples have at most three columns in
the lower band by this measure. The exception **v10.21** scores 22.
Its ledger centre sits near the overbar. Moving the centre down
16 pixels to the cross changes 22 to zero. Applying the same shift
at **v10.20** gives 25 and 24, but there the upper stem appears to
end on the middle bar and the lower stroke lies near the next row.
Leave it open. This exploratory screen measures ink, and ownership
still requires judgement.

Using the checked scans, Python, Pillow, NumPy and OpenCV, run here
with SCANS set to their directory. The trial uses the headerless
format of family_controls.py and gives 888 classified positions in
99 families. It changes only the two recto rows relative to the
main export and does not include earlier trial assignments.

~~~sh
d=$(mktemp -d)
python -B footed_cross.py "$SCANS" --trial "$d/trial.tsv"
python -B inspect_signs.py "$SCANS" "$d/cross.jpg" --context r15.24 r21.20 v2.12 v10.20 v10.21 r17.4 v4.13
~~~

### Two dotted terminals to reconsider on folio 741

I now favor **r17.6** as a trial reading of the shape at **v7.19**
(previously open) and **r12.32** (previously plain r18.14). These
changes are separable. The first rests on a nearby example and
front/back contrast. The second depends more on which line owns
two high spots. Both remain outside the main transcription.

#### Three spots on the verso

On [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)
the [earlier comparison](#two-dots-over-the-terminal-at-v719)
left the two spots in doubt because they also show on the recto.
There are three nearby spots. At grayscale cutoff 106, compare
the two vertical pairs and the extra spot at left. Positive values
mean higher local contrast on the verso. Measurements use the
original grayscale pixels on both sides without resampling.

| Site | Pixel centres | Difference, top then bottom |
| --- | --- | --- |
| v7.19 | (785,556) (782,567) | +37.56, +20.39 |
| v7.23 | (919,557) (917,568) | +58.42, +21.49 |
| Extra | (770,566) | −26.71 |

Both pairs descend eleven pixels and move slightly left. Both
follow a squared loop with a slant, the form that [predicts a
right-terminal bar](successor_bases.py). The next signs v7.20
and v7.24 differ. The dark extension below the upright at v7.19
overlaps the recto loop at r7.12. The dot evidence does not settle
the length of that upright or warrant deleting r7.13.

#### The plain bar at the end of line 12

On [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185)
the spots at (1179,862) and (1176,872) give **+32.60 and +25.99**
on the recto. Their midpoint is 27 pixels above r12.32 and 36
below r11.32. The latter sign is currently classified without dots.
Compare the [earlier plain assignment](BASE-PASSAGES.md) and
[original uncertainty](LAST-LINE.md).

All four examples of r17.6 with classified predecessors on the
recto follow the crossed seven r17.5. The fifth has an unknown
predecessor. Among the twelve recto plain terminals, only r12.32
follows that seven. This makes the dots worth retaining in a trial.
The match is retrospective and the preceding seven can also occur
before other families. The shorter vertical distance to the lower
line is suggestive but its centre is estimated.

#### Controls and replay

Search 47 columns centred on each x from y−40 through y−3.
Take eight-connected components below the cutoff that avoid the
box edges and span 3–7 pixels on each axis with area 8–32 pixels.
Require centres within 15 pixels horizontally of x, differing by
at most 5 horizontally and 8–17 vertically. For each spot compare
the mean of the 18 brightest pixels minus that of the 8 darkest
in an 11 by 11 box with the same measure at the rounded reverse
position from inspect_signs.py. Require both differences positive
with 4, 8 and 12 dark pixels and every reverse shift within two
pixels on both axes. All three terminal pairs pass at cutoffs 96,
106 and 116. The extra spot favors the recto throughout the shift
and dark-pixel checks.

At 106 the detector finds pairs at 15 of 31 upper-dot positions
and retains 13. It also retains four pairs at classified positions
with other marks. Three have competing claims in the preceding
line, r13.17 under r12.21, r16.11 under r15.11 and r23.12 under
r22.12. Each upper sign already carries lower dots. The fourth
is r12.32. There is also a preceding lower-dot label over r20.20,
itself classified with upper dots. Vertical alignment alone cannot
decide which line a pair belongs to. The four retained open sites
are r18.30, r21.12, v2.12 and v7.19. These settings were chosen
after viewing v7.19. Contrast can identify the more likely face
even when it cannot identify the sign.

Run here with the checked scans, Python, NumPy, Pillow and OpenCV.
The optional headerless export changes two labels for a net gain
of one, giving 887 classified positions in 98 families. It starts
from the main export independently of the footed-cross trial.

~~~sh
d=$(mktemp -d)
python -B upper_dots.py "$SCANS" --trial "$d/trial.tsv"
python -B inspect_signs.py "$SCANS" "$d/dots.png" --context v7.19 v7.23 r12.32 r22.26 r18.12 r11.32
python -B inspect_signs.py "$SCANS" "$d/controls.png" --context r13.17 r16.11 r23.12 r20.20
~~~

### Lower dots at two crowded brackets

On [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)
I now favor **r7.33 at v10.25** in a separate trial. Keep **v9.13**
open. The [earlier review](FOLIO-CHECK.md) identifies the reverse
loop and upright that make the two junctions uncertain. There are two
checks, the side bearing the dots and the extent of the upright on
each side of the bracket.

Use [the upper-dot contrast test](upper_dots.py) with the same sizes,
cutoffs and shifts. Move the search box down by 42, 48 and 54 pixels
from the earlier placement and deduplicate identical pairs per sign.
At cutoff 106 the contrast differences at v10.25 are +24.47 and
+16.83 at (1042,795) and (1040,804), with minima +18.67 and +8.81.
At v9.13 they are +14.71 and −2.18 at (607,735) and (606,749).
The second difference ranges from −9.75 to +1.75. It also lies
just above v10.13. Neither its face nor its line is secure.

Center a 31-column box on the top dot. Require grayscale below
130 and more than ten levels darker than the aligned reverse.
Find the three-row bands with most occupied columns starting at
vertical offsets −34 to −22 and −18 to −10, breaking ties toward
the lower band. From the last row of the first band up to but
excluding the second band, find the largest fraction of rows
with ink in a four-column strip starting at horizontal offsets
−13 through −4 on the left and +1 through +9 on the right.

| Position | Occupied columns, upper / lower | Left / right fractions |
| --- | --- | --- |
| r7.33 | 19 / 20 | .083 / 1 |
| r4.20, opposite orientation | 16 / 27 | 1 / .111 |
| v10.25 | 23 / 21 | .500 / 1 |
| v9.13 | 18 / 18 | 0 / .333 |
| r8.7 | 17 / 18 | .267 / .867 |

Require positive dot evidence throughout, at least twelve columns
in both bands, right fraction at least .8 and right minus left
at least .25. At cutoff 106 this selects four of thirteen existing
r7.33 positions and no other classified example. Of the open cases
v10.25 passes in 25 of 25 shifts of the reverse within two pixels,
r8.7 in 19. At a stricter contrast margin of 20 with no shift
r8.7 loses the lower arm and right edge by these criteria. The
trial retains v10.25 alone, which also passes at margins 0 and 20.
It adds no exact repeated pair, so there is no corroboration from
a repeated sequence.

These settings followed image inspection. False matches occur at
the other dot cutoffs. At 96 r11.32 can claim the same two spots
proposed above r12.32. At 116 the rounded arch v8.30 passes in
24 shifts. The screen measures occupied pixels, not connected
pen strokes. Both orientations and the reverse should be reviewed.

### All five image trials together

[joint_shapes.py](joint_shapes.py) checks the five headerless exports
against the main transcription. There are nine changes, eight new
assignments and one relabelling, giving **894 of 1,104 positions in
99 recurring families**. The main file stays at 886 in 98 families.
No plaintext is assigned.

Using the [same repeat count](combined_trial.py) as the earlier
four-position trial, the changes add 13 full-sign pairs of length
two, four of length three and one of length four. They also **lose
two matches**. Both use the line break at r12.32–r13.1, which in
the main export matches r7.10–11 and v9.21–22. This is a reason
to keep the proposed dots at r12.32 provisional.

Ignoring marks adds 30 pairs of length two, 13 of length three
and three of length four with no losses. Two new four-base matches
place v7.16–19 alongside r6.24–27 and v2.19–22. The latter two
have the same full signs. At v7.16–19 only the middle two agree
in full. Dots above replace a curl at the start and a seven at
the end. The comparisons overlap and include shorter parts of
longer matches.

Run here with the hash-checked scans, Python 3.10+, NumPy, OpenCV
and Pillow. Outputs are local and start from the same main export.

~~~sh
d=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1
for f in crossing_controls family_controls footed_cross upper_dots lower_brackets
do
    python -B "$f.py" "$SCANS" --trial "$d/$f.tsv" > "$d/$f.log"
done
python -B joint_shapes.py "$d" --output "$d/all.tsv"
python -B inspect_signs.py "$SCANS" "$d/arms.png" --context v10.25 v9.13 r8.7 r7.33 r4.20 v4.6
python -B inspect_signs.py "$SCANS" "$d/repeats.png" --context r12.32 r13.1 v9.21 v9.22 r7.10 r7.11
~~~

### A faint arm at the end of recto line 18

The ledger describes r18.30 as a rightward arm under two dots. I tested
the r10.17 family in a [separate trial](right_arm.py). At cutoff 106
the spots centre on (1213,1248) and (1213,1260). Both have higher local
contrast on the recto throughout the [upper-dot test](upper_dots.py).
They sit 15 pixels right of the measured upright. Compare the offsets
of the lower spot at r7.22, r8.2 and v4.8, respectively 13, 13 and 9.
The faint r17.33 in the preceding line remains a competing attachment.

I counted pixels below 125 grayscale and more than five levels darker
than the aligned reverse. Within 14 columns either side of the ledger
centre, choose the three-column strip covering the most rows out of
23. From its centre count consecutive occupied columns to each side,
up to 20, in the best three-row band within seven rows of the ledger
height. Choose the band separately for each direction. This measures
reach even when a stroke is faint. Nearby ink can also extend the count.

At r18.30 the strip at x1198 covers all 23 rows. The reach is six
columns left and at least twenty right. Require sixteen rows, at most
six left and at least eighteen right. These thresholds followed
inspection. At dot cutoff 106, three of the four r10.17 examples with
clear dot pairs pass, as do zero of thirteen other classified examples
with pairs. Eleven other r10.17 signs have no qualifying pair. Only
r18.30 passes among the four open positions with pairs. It also passes
at dot cutoffs 96 and 116. At 116 another candidate passes, v4.14,
where the [reverse interferes with both legs of a possible arch](FOLIO-CHECK.md).
I left v4.14 open.

Shifting the reverse by up to two pixels each way gives 18, 16, 11 and
3 passes out of 25 at margins 0, 5, 10 and 15. The dependence on contrast
and lack of a new exact repeated pair keep r18.30 tentative. Ignoring
marks gives four new matches of length two, two across the line end.

Run after the five trials above in the same temporary directory.

~~~sh
python -B right_arm.py "$SCANS" --trial "$d/right_arm.tsv"
python -B joint_shapes.py "$d" --right-arm --output "$d/six.tsv"
python -B inspect_signs.py "$SCANS" "$d/arm-check.png" --context r18.30 r7.22 r8.2 v4.8 v4.14
~~~

The optional sixth trial brings the combined alternative to **895 of
1,104 positions in 99 families**. Only row 542 changes from the
five-trial export. The main transcription remains at 886.

### A triangle under the reflected bracket at r2.6

The [opposite-face comparison](mutual_shapes.py) picks **r2.6 and
v5.18** across five patch heights and three reverse weights.
Both show a sloping left side and a nearly vertical right side on
a projecting baseline. The apparent extra bend above r2.6 coincides
with the bracket at **v2.20**. In the reflected image that bracket
opens to the right. It accounts for the upper and middle horizontal
strokes. Compare the [earlier inspection](FOLIO-CHECK.md) of the
triangle against the barred cup at r11.1.

For each of the 1,104 positions find the best matching position
on the opposite face, including all 218 unclassified positions in
the search. Require a unique first choice in both directions. Count
each pair once. No family labels enter the matching. The table gives
the pairs that persist across reverse weights .25, .50 and .75
at each height. Width is 32 pixels throughout.

| Height | Pairs | Both classified | Same family | Same base |
|---:|---:|---:|---:|---:|
| 32 | 24 | 20 | 14 | 19 |
| 40 | 38 | 33 | 24 | 29 |
| 52 | 44 | 38 | 31 | 35 |
| 64 | 47 | 38 | 33 | 35 |
| 76 | 44 | 38 | 33 | 35 |
| All five | 5 | 4 | 4 | 4 |

The fifth surviving pair is r2.6 and v5.18. The height comparison
followed inspection of the 52-pixel results. Four classified pairs
give little calibration. Requiring weights 0 and 1 as well at height
52 drops this triangle and retains just one pair involving an open
position, r20.19 with v2.16. The reverse loop at r20.19 and the
change of match at height 32 still give reason to leave that one open.

**Stroke ownership.** Use recto coordinates in the original scan.
Count a pixel for the indicated face when it is more than ten grayscale
levels darker than its counterpart. Shift the registered reverse by up
to two pixels in each direction. The boxes were chosen on the image.

| Trace | Top left, width × height | Face | Aligned | Range in 25 alignments |
|---|---|---|---:|---:|
| Upper horizontal | 361,250 · 15 × 3 | verso | 45/45 | 5–45 |
| Bend | 362,254 · 3 × 6 | verso | 18/18 | 6–18 |
| Middle horizontal | 372,265 · 8 × 3 | verso | 24/24 | 6–24 |
| Baseline | 354,276 · 22 × 3 | recto | 61/66 | 53–63 |
| Right leg | 368,268 · 2 × 7 | recto | 14/14 | 9–14 |

The baseline and leg remain darker on the recto at a majority of
pixels throughout. Ownership of the upper strokes is less robust.
The v5.18 ledger also mentions two dots below right. This test uses
its existing unmarked classification without deciding those dots.

The optional trial assigns r2.6 to r13.11, the triangle family
containing v5.18. Applied alone it classifies 887 positions and adds
no repeated pair even at base level. The working transcription stays
at 886. No plaintext value follows.

~~~sh
d=$(mktemp -d)
OPENBLAS_NUM_THREADS=1 python mutual_shapes.py "$SCANS" --trial "$d/triangle.tsv"
python inspect_signs.py "$SCANS" "$d/triangles.png" --context r2.6 v2.20 v5.18 r13.11 r20.19 v2.16
~~~

### A possible sixth sign on verso line 8

The five signs at **v8.13–17** match **r9.24–28**. The next recto sign
is a crossed bar with an upturned hook, family r15.22. At **v8.18**
the slant across the horizontal is visible but the end overlaps the
reflected ink of recto line 8. The match in context alone has little
predictive power. Applying the five-sign left context test to the
classified positions gives six correct predictions and eight wrong
ones. Both directions of a matching pair can contribute.

I tested whether the image at v8.18 would still resemble that family
after excluding the two related recto passages from the candidates.
[hook_extension.py](hook_extension.py) uses the registered scans and
the same patch comparison as [crossing_controls.py](crossing_controls.py).
It excludes r9.18–33 and r19.1–17, all open signs and the query itself.
All three closest remaining images must belong to r15.22. At height
52 and weight 0.5 they are r16.1, r6.11 and v9.1.

| Reverse weight | Known hooks recovered out of 17 at heights 40, 52, 64 | v8.18 |
|---|---|---|
| 0 | 14, 14, 13 | all three heights |
| 0.25 | 16, 16, 15 | all three |
| 0.5 | 13, 14, 14 | all three |
| 0.75 | 10, 9, 9 | none |
| 1 | 5, 5, 5 | none |

None of the other 869 classified signs passes at any setting.
The unknown v14.15 passes through weight 0.75, but two spots below
overlap the reflected ring and dots of r15.11. Leave it open.
The comparison rule was chosen after looking at nearby matches.
These labels come from the same scans, and increasing the weight
also loses many known hooks. The test cannot separate the terminal
stroke securely from the reverse.

The optional export changes only v8.18. It extends the match to
**r9.24–29 and v8.13–18**, adding one pair at each length from two
through six at both family and base level. All five pairs are suffixes
of the same proposed repeat. The following v8.19 remains open.
The working export stays at 886 classified positions. No plaintext
value is implied.

~~~sh
d=$(mktemp -d)
OPENBLAS_NUM_THREADS=1 python hook_extension.py SCANS --trial "$d/hook.tsv"
python inspect_signs.py SCANS "$d/compare.png" v8.18 r9.29 r19.13 r16.1 r6.11 v9.1 v14.15 r15.11
~~~
