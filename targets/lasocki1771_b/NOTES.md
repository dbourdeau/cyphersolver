# Roch Lasocki to Teodor Wessel, Pera 1771 · System B

Allen Matheson (GitHub akmathes)

Status: in progress

Nos. 19 and 23 are proposed as read in part. The strict explicit-mark count gives 155/230 cipher words for No. 19 and 420/672 for No. 23. Sized gaps are minimum word estimates, and gaps of unknown extent count as one word under ledger rules. Both contain connected Polish alongside unresolved passages. The sentence checker flags both editions. The reading replay reports zero unmarked word or cipher-group differences, and all 357 lines in the four mechanical decryptions reproduce from the frozen key. The measured word shares are below the ledger's 80% threshold for a finished partial write-up with workable gaps. The ledger's A/B reading review is pending.

Anthropic Claude and OpenAI ChatGPT/Codex assisted with manuscript transcription, alignment, cryptanalysis, controls, skeptical and blind checks, editorial reading and translation under Allen Matheson's direction. The image checks were model-assisted. The record contains no human audit of the complete cipher transcription or reading.

## Source and scope

Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, Teki Wessla, 39/592/0/1.4/138. Lasocki reported from Pera, near Constantinople, to Crown Treasurer Teodor Wessel during the Bar Confederation and the Russo-Ottoman War. The original scans are publicly viewable. Reuse terms were not established and no separate reproduction order is documented. Frame numbers refer to the gallery. [Archive unit 6537284](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537284) · [Direct image URLs](witnesses/frames.tsv)

| Dispatch | Role and cipher frames | Transcription and frozen replay | Reading or contemporary witness |
| --- | --- | --- | --- |
| No. 19, 3 October | Catalogue 4690, s98–s99. Opening s96 and signed close s100 in clear. | [Cipher](transcription_19.txt) · [Key output](decryption_19.txt) | [Polish](reading_19.md) · [English](translation_19.md) |
| No. 20, 17 October | Key source, s101–s102 and s106 | [Cipher](transcription_20.txt) · [Key output](decryption_20.txt) | [Two contemporary copies, s103–s104 and s105](clear_20.txt) |
| No. 21, 24 October | Key source, s108–s112 and postscript s117 | [Cipher](transcription_21.txt) · [Key output](decryption_21.txt) | [Contemporary copy, s113–s116](clear_21.txt) |
| No. 23, 18 November | Catalogue 4691, s126–s130. Dated opening s123 and signed close s130 in clear. | [Cipher](transcription_23.txt) · [Key output](decryption_23.txt) | [Polish](reading_23.md) · [English](translation_23.md) |

The transcriptions cover the full cipher insertions. Clear prose around them is described in the [frame and context notes](witnesses/README.md). The October diplomatic transcriptions retain the contemporary witnesses' lineation, abbreviations, manuscript corrections and marginalia as read. The last six cipher lines on s117 extend beyond the surviving parallel.

No. 19 gives Vienna's reply, Kaunitz, the Muscovite envoy and the attitude of the French envoy. Several clauses about the proposals and the actors' actions remain uncertain. No. 23 discusses Prussia, mediation and Russian peace proposals. It asks Wessel to bring the matter before the Generalność and complains that nothing is said about Poland in the negotiations. Its reference to peace in winter is a contemporary expectation.

Brice Dudout's PR #1536 distinguished Systems A and B and inventoried their frames. The System A work was cherry-picked through #1540 and is already in `targets/lasocki1771/`, whose own scope expressly sets aside 4690 and 4691. This folder gives the two Polish System B catalogue entries their own profile, text editions and key, following the ledger's one-folder-per-target convention. The ledger's Wessel follow-up sweep located and catalogued both targets, identified their boundaries and pointed to the October comparators. It found no matching printed reading in its checks of Pułaski and related records. [System A PR](https://github.com/dbourdeau/cyphersolver/pull/1536) · [System A target](https://github.com/dbourdeau/cyphersolver/tree/main/targets/lasocki1771) · [Wessel follow-up sweep](https://github.com/dbourdeau/cyphersolver/tree/main/research/sweep_2026-12-07_500_wessel_followup) · [4690](https://cyphersolver.com/solve/4690.html) · [4691](https://cyphersolver.com/solve/4691.html)

## Method and freeze

The line-by-line matches between the October originals and clear copies recover a Polish nomenclator. One group represents a letter (88 *m*, 287 *p*), a syllable (188 *prze*, 351 *rze*) or a lexical entry (81 *Krasiński*, 106 *pokój*, 194 *Generalność*). The figures run in manuscript order and homophones occur, including 83 and 711 for *c*. High groups remain unclassified. No null values are assigned.

No. 20 starts with the Vienna court urging the Porte to set a congress for peace negotiations. Its numbered proposals anchor *pierwszy* (758), *drugi* (13), and *trzeci* (453 351 711 326). No. 21 anchors the common letter and syllable values independently, including *do pokazania* (37 762 272 710 485 552) and the instructions for milk writing. The two No. 20 witnesses vary in wording and expansion, so the alignment records representative spans and lets the local figure and clear contexts govern the value. [October alignment notes](witnesses/october_alignment.md) · [Cipher-line alignments](witnesses/alignment.tsv)

The 217-value table was frozen locally at 19:13:00 UTC on 11 December 2026, before the recorded replays of Nos. 19 and 23. The skeptical rebuild reproduced its hash, all 2,345 cited October figure positions and all 184 target replay lines. The hash and local timestamps precede the saved replays. Git first recorded both table and replays in the same commit. There is no external preregistration and the local evidence cannot establish everything consulted before the freeze. The two corrections in the post-freeze file are outside the reported replays and measurements. [Freeze](keys/FREEZE.md) · [Frozen table](keys/system_B.tsv) · [Post-freeze table](keys/POST-FREEZE.tsv)

## Controls and witnesses

| Dispatch | Frozen group coverage | Mean cross-group 5-gram log score | Shuffle mean / best | Empirical p |
| --- | ---: | ---: | ---: | ---: |
| No. 19 | 552/612 (90.20%) | −0.879 | −1.362 / −1.294 | 0.001 |
| No. 23 | 1,624/1,895 (85.70%) | −0.903 | −1.333 / −1.293 | 0.001 |

The original 999 shuffles preserve frame, code width and the mask of unmapped positions. The skeptic's independent 4-gram and word-hit measures beat all 999 trials in each of four controls, including length-matched random tables and a shuffle that kept the longer values in place. The signal persisted when the 43 October singletons were omitted. The planted Polish passage decoded with its own key also scored strongly, and the same text encrypted through a random table failed under B. Applying B to the ten published System A pages mapped 1,190/3,797 groups and gave much worse Polish scores. That system has French plaintext and lower coverage under B. The tests measure Polish language structure. Group coverage is distinct from the ledger's strict cipher-word read share. [Recorded controls](witnesses/controls.txt) · [Skeptic summary](witnesses/skeptic/summary.md) · [Blind replay-only reading](witnesses/blind_reader.md)

Of 30 October alignments re-derived by the skeptic, 28 agreed, one was conditional and one changed the reading of 595. The blind image sample covered 21 lines, three per target frame. It agreed exactly at 68/72 positions in No. 19 and 169/210 in No. 23. Including compatible doubts gives 71/72 and 182/210. The separate reader saw the target replays and proposed vocabulary, some of it conjectural. The edition retains uncertain details as gaps. [Image sample](witnesses/skeptic/blind_target.txt) · [Audit](witnesses/skeptic/audit.json)

## Transcription doubts

All marked numeric doubts and changes of figure segmentation are indexed in the [doubt register](witnesses/doubts.tsv), with references to the visual passes and the independent sample where one exists. October clear-copy doubts are marked in the diplomatic text itself. Named readings below illustrate the limits of the collation. A mark in the frozen transcription remains open where the evidence is split or the independent sample is unavailable.

- 689/684 (s98.03.13) - read: {689|684}?; checked: image, decode, transcription; the independent image pass allows 684. The frozen replay excludes either choice pending agreement.
- 209/309 (s99.24) - read: 309 in the reconciled transcript; checked: image, decode, transcription; the independent pass gives 209. Neither result makes the connective unequivocal.
- 508/588/500 (s127.22 and s127.28) - read: {508|588}?; checked: image, decode, transcription; the independent pass gives 500. The reading does not adopt any as secure.
- 340/370 and 445/475 (s127.30) - read: 340 and 445 in the reconciled transcript; checked: image, decode, transcription; the independent pass gives 370 and 475 in the compared positions. The grammar suggests an emendation in *względem* and the text marks it.
- 556 (s128.08) - read: 556 in the reconciled transcript; checked: image, decode, transcription; the independent pass splits the ink into two groups. The clause stays open.
- 686 and following figure (s130.06) - read: separate groups in the reconciled transcript; checked: image, decode, transcription; the independent pass joins a disputed sequence as 6864. The clause stays fragmentary.
- 711/771 (s102.07.06 and s102.16.01) - read: 771; checked: image, decode, transcription; reread shows sloping sevens and the clear copy supplies *Konfederacya* or its inflection.
- 714/716 (s112.04.11) - read: {714|716}?; checked: image, decode, transcription; heavily corrected final digit, with a same-reader reread and no independent ruling for this position.

## Remaining gaps

- High-number clusters remain open in both dispatches, especially the close of No. 23. Blocker: workable. Further contemporary parallels could establish their values and whether all belong to the nomenclator.
- The Russian envoy's precise role and several mediation clauses remain uncertain. Blocker: workable. The source figures, bracketed readings and competing interpretations are available by line.
- Late No. 23 has many unresolved clauses and disputed digits. Blocker: workable. Word extent is unknown at the unsized gaps in both editions. The surviving material supports partial passages and does not meet the requirements for a complete reading.
- No. 21's last six postscript lines have no parallel in the supplied clear witness. Blocker: workable. Check the volume and related copies before assigning values from that tail.

## Escalation

The Wessel sweep tried the published Ogiński Polish and French keys on the opening figures without producing continuous Polish. System A fails the reverse key test and its adjacent French clear text belongs to a different cipher. The October clear pages supply the evidence here. The existing print search covered relevant Pułaski passages and identified related correspondence without finding an exact No. 19 or No. 23 witness. Further work can collate the disputed figures from the images, check other same-system dispatches for duplicate clear copies, and test any revised table on untouched material. [Historical checks](witnesses/skeptic/history.md) · [Prior ledger searches](https://github.com/dbourdeau/cyphersolver/tree/main/research/sweep_2026-12-07_500_wessel_followup)
