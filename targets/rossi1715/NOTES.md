# Chevalier Rossi to the marquis de Torcy, Brussels, 30 April 1715

**Read from existing decipherment.** The signed original carries the French decipherment above both cipher passages. Catalogue 7133 is a Dutch copy of that letter. The copy repeats an argument about the Emperor and omits a clause that qualifies Rossi’s advice. The [French text](reading.md) and [translation](translation.md) follow the original.

Rossi reports that two officials in Flanders hoped closer ties between France and the Emperor might lead to an exchange of territories. Rossi had urged Konigseck to cultivate France because of local hostility to the maritime powers. He thought that advice could only help the King, whatever the Emperor decided. The subsidy voted for imperial troops appears in clear. The Dutch copy ends after the report on d’Oignies. Rossi’s original continues with a hunt, a journey to Antwerp, a request for an introduction and three enclosures.

## Witnesses

- Nationaal Archief, The Hague, Legatie in Turkije, NL-HaNA 1.02.20, inv. 17, [0100 right](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/%4017/file/NL-HaNA_1.02.20_17_0100) and [0101 left](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/%4017/file/NL-HaNA_1.02.20_17_0101). Six extra detail views earlier in the viewer account for positions 106R and 107L. The copy says 1713. It has 366 groups in two uninterrupted runs, A and B. A page turn divides A.
- Archives du ministère des Affaires étrangères, France, La Courneuve, Correspondance politique, Pays-Bas espagnols et autrichiens, [97CP/73 f. 80r](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/8fpg0qw2lsdr/0b8e20e6-c9a6-466f-9fce-665efeeebc48) to [82r](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/8fpg0qw2lsdr/4abb3e09-c741-458f-b77c-53d421ebb4df). The docket records receipt on 4 May. The signature and date at the foot of f. 82r settle the year as 1715. Torcy’s [9 May reply](https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/21bkl9cvxs0h/e72185ae-41a9-42d0-8012-ac11f13ef603) acknowledges receipt. The opening about a triple alliance, the sequence 160 345 60 340 490 249 807, and the subsequent passages agree. See [PRIOR_ART.md](PRIOR_ART.md) for each folio and [links.tsv](links.tsv) for the earlier pairs.

The [Paris transcription with interlines](paris_april30.txt) gives 365 visible groups and the French above each row. The gloss can run ahead of the figures. In both transcripts a colon introduces clear text, a slash starts a cipher run, and a question mark signals a doubtful figure. Square brackets expand abbreviated or clipped writing or describe a cancellation. The [Dutch transcript](april30.txt) retains its defects. The [cipher transcript](paris_cipher.txt) separates the original from the gloss. The two decryption files apply the partial key without repair. The equals lines keep group boundaries and show […] at open codes.

## What differs in the copy

[Collation](collation.tsv) pairs every position, numbered from one within each run. Of the Dutch groups, 339 match the Paris figures without qualification. Underlined 538, 105 and 334 stand in the same passages. The copy and original transmit one letter and count once.

| Dutch positions | Evidence |
|---|---|
| A9–10, A24 | The copy lacks 764 in *attachez*. Its 88 at A24, *à*, would fall inside the Paris binding after 525. |
| A103–118, A119–134 | After 367 432 368 (*convient*) the copy repeats sixteen groups, changing 16 to 26 on the repeat. Paris gives the clause once with 16. Aligning at the two occurrences of *convient* keeps the first clause intact. A longest-match algorithm can instead skip A106–121. |
| A175, A200, after A234 | The copy has 299 and 229 for Paris 199 (*de*) and 129 (*toujours*). It omits 32 (*que*). |
| After A292 | Paris has 22 **718 376 35 93 147 245 21 36 24 404 389 251 22** 128. The Dutch 22 128 looks like *pourra*. The original says *pourroit avoir sur ces provinces par la suite des tems, ne pourra*. The missing thirteen groups remove both a condition about future intentions and the negation. A skip from one 22 to the next explains the join. The surviving 22 cannot securely be assigned to both verbs. |
| A297, B33–34 | Dutch 27? is blotted. Paris has 27 in *produire*. The copy lacks 151 at the end of *plusieurs* before 584. |

## Partial nomenclator and prediction

The system uses letters, syllables, words and phrases. For example, 367 432 368 yields *con-vi-ent*, 60 and 395 both give *et*, and 538 gives *Sa Majesté*. No original key sheet has been located. The French interlines provide the reading even when the individual signs cannot be assigned.

The Dutch figures and clear context were transcribed before fitting. Only earlier letters supplied proposed values. Most pairs use Paris figures and interlines, with Dutch numbers against a clear draft for 11 April. Its corresponding cipher in 97CP/73 was found later. The [concordance](concordance.tsv) includes the ten earlier copies as supporting material. No separate reading is claimed for those letters.

The initial 445 proposals are in [frozen/key.txt](frozen/key.txt). A value had to occur in a contiguous match of at least two complete groups and five letters against the training text. This left [402 assignments](key.tsv), 266 supported on multiple document labels. [Support by occurrence](frozen/support.tsv) records the evidence. C indicates recurring known-plaintext support, M a single source or a conflicting application. The matches cannot establish each internal boundary. For example, 372 gave *commandant* from an expanded abbreviation but the original gives *Conseil*. Code 127 gives *ils* where the interline has *qu’il*.

The [prediction](frozen/prediction.txt) was saved locally before the 30 April original was located. A trailing question mark indicates one training document, brackets enclose unsupported proposals, and an ellipsis marks no proposal. The order rests on the contributor’s record. There was no public freeze or registered held-out measurement.

The unchanged prediction mapped 326 of 366 groups. Against the first interline transcript, 260 groups fall wholly in exact stretches under the same two-group, five-letter rule. After the correction *effect* to *effet*, 312 at A302 brings that figure to 261. This comparison was devised after prediction. In two sets of 999 shuffles of observed assignments within equal output lengths the maxima against the first transcript were 14 and 15. The test compares a fixed table to wrong assignments. It cannot verify every value.

## Word counts and replay

- The contemporary decipherment supplies 212 + 36 = **248/248** active cipher words. Count by spaces, join *bien-seance* across the line turn and retain elisions. The site tokenizer splits elisions and finds 265/265. Clear words and the cancelled gloss over 223 105 are excluded. The reading shows the proposed restoration ⟨ce que⟩ separately. No missing figure was filled to count a word.
- The frozen Dutch prediction alone gives **153/248** exact normalized words with support on at least two documents for every contributing group. This retrospective comparison uses the word boundaries of the interline. It gives no credit for inferred endings. [words.tsv](words.tsv) also gives a stricter **147/248** requiring the entire expansion to agree after abbreviation expansion and removal of punctuation, accents and case. The six additional words are A41 *Bauuens* (u/v), A52 *ay* and A66 and A125 *cy* (i/y), and A140–141 *de Konigseck*. Code 2 predicts *le comte de Konigseck* where the interline says *Monsieur de Konigseck*. Only the two matching words count under the normalized rule. The title fails. Numbers here identify words, not groups.
- [boundaries.txt](boundaries.txt) records editorial segmentation by Paris position. Zero in a Dutch position means a missing group. The thirteen-group loss is aligned after the first 22. Neither incomplete verb earns a strict match. In [comparison.txt](comparison.txt), labels give the run and last Paris group of each segment. The suffix .extra identifies a word with no separate visible group and .repeat identifies the Dutch repetition. Brackets mark departures from the stronger whole-expansion rule, including single-source words, the repeated clause and the cancelled gloss. Unallocated groups carry […]. The repository replay counts mechanical matches without the support requirement and includes the copy’s repetition. Its percentage does not measure the archival reading.
- The whole Dutch copy and every applicable value entered the French four-letter test, including repeated groups and all forty unknown positions as gaps. The score was −1.977, above the best random assignment (−2.379) but below the best shuffled refit (−1.850). The result is **underdetermined**. The automatic key verdict compares 326/366 assigned Dutch positions with a profile measuring Paris words. The case for the reading rests on the manuscript.

From the repository root, run the following commands. The target replay verifies the original support and prediction, rebuilds the tables in memory and checks them against disk. The optional controls use seeds 17150430 and 20261213.

```
python targets/rossi1715/replay.py --controls
python docs/_replay.py rossi1715 --check
python docs/_validate.py rossi1715
python docs/_check_reading.py rossi1715
```

## Transcription doubts

- Header (0100 right) - read: 1713 in the copy, 1715 in the original. Checked: image, decode, transcription. Compare the terminal 3 with the day and the dated close and reply.
- Binding (80v, rows 1, 2, 5, 6, 7) - read: no legible group after 525, then 37?, 74?, 23?, 8??. Checked: image, decode, transcription. Dutch 88, 375, 749, 232 and 801 fit these points. The interline gives *à la* across the turn. The scan does not justify counting an extra visible 88.
- Binding (81v, rows 2–4) - read: 40?, 6??, 5??. Checked: image, decode, transcription. A trace of the last digit supports 405. Compare Dutch 405, 683, 584. The Paris 151 before 5?? is distinct.
- Overwriting and underlines (0100–0101) - read: 27? at A297 and underlined 538, 105 and 334 at A153, A259 and B49. Checked: image, decode, transcription. Paris confirms the three underlines and suggests 27. The Dutch close reads *d’etre*.
- Names and endings (80v–82r) - read: Sessandre, Bauuens, *celles*, Kaverson. Checked: image, decode, transcription. Two u-like strokes appear in Bauuens. The final stroke in *celles* could be a flourish. Modern identities are uncertain. The French reads *effet* and *aux Etats* on 81r, against Dutch *des Etats*. Also corrected *courrent*, *jnquiette* and *J’y ay été*.
- Cancellation (81r, row 3) - read: 223 105. Checked: image, decode, transcription. Both witnesses retain the numbers. The French hand struck out the gloss. Both codes have recurring support for *ce que*. Other blots on 80v flank *m’ayant témoigné*.
- Closed 4 in the earlier hand (116R–125R) - read: the 63 listed corrections in [frozen/errata.tsv](frozen/errata.tsv), also F16a 36 as 747. Checked: image, decode, transcription. The short straight stem differs from 9’s curved descender. D’Alonne’s [tally](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/%4017/file/NL-HaNA_1.02.20_17_0098) supports 404, 274, 94 and 141. These are transcription errors. The clearer hand of 11 and 30 April uses an open 4.
- Earlier copies (117L–122R) - read: J31a 4 as 128, F16a 3 and F26a 19 as 65, F16a 39–40 and marginal group as 438 112 366, M08a 20 as 463. Checked: image, decode, transcription. The dash touches 128, which has three tally strokes. The next page after 366 begins 302. The corrected training copy has 1,210 groups. Paris 68 f. 128v has 403 at F16a 21 and f. 170r has 463. The pre-review records in frozen/ remain unchanged.

## Remaining gaps

- Paris binding and Dutch A297 - blocker: illegible. A different view could settle individual strokes. The French words survive.
- Unseen codes, uncertain segmentations and possible nulls - blocker: no-key-material. The partial key leaves 34 literal Dutch forms without assignments. No unused word of the active Paris interlines remains to be deciphered.

## Escalation

- [x] siblings: collated all eleven intercepted excerpts with 97CP/68 and 73, including the 11 April original after using the draft.
- [x] clear-pages: checked the clear joins, endorsements, the other 30 April letter in 68, the reply in 69 and the supplement in 73.
- [x] known-keys: inspected d’Alonne’s tallies and nearby tables. The tallies give frequencies only. Dudout’s ten negative key tests are recorded in issue 1656. Online French inventories do not fully describe the surviving tables.
- [x] print: de Leeuw, Smessaert and the searches in PRIOR_ART.md.
- [x] key-rebuild: screened the assignments against earlier interlines. Kept the wrong expansions visible.
- [x] retry: checked discrepant positions on both witnesses and replayed the unchanged key against both versions of the French transcript.

## Credit and AI disclosure

The French decipherer supplied the 1715 reading. Karl de Leeuw identified the correspondence, the copyist, d’Alonne’s sheets and the Paris volumes. Daniel Bourdeau catalogued the copy. Brice Dudout’s report in [issue 1656, B6](https://github.com/dbourdeau/cyphersolver/issues/1656) supplied the literature pointer, earlier key tests, a phrase and the dating question.

Craig Vander Galien reviewed the reading. OpenAI Codex transcribed, matched the witnesses, reconstructed the partial table and prepared the edition and translation. Google Gemini reviewed the scans, figures and controls internally. Anthropic Claude coordinated the work. All model reviews were internal.
