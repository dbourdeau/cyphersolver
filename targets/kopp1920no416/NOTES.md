# SALAMBO 416, catalogue 6899

Status: in progress

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 7, folio 868, PDF p. 28. The clear header gives Berlin, Moscow, Chicherin, no. 416 and 3 November 1920. Kopp signs the close. The catalogue identifies the Berlin relay as 19 W195. The next leaf opens with the close of another dispatch, then contains radiogram 68 dated 20 November and SALAMBO 513 dated 18 November. [Warsaw archive, PDF p. 29](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=29) [Source reference and checksum](sources.tsv) · [Catalogue record](https://cyphersolver.com/solve/6899.html)

## Transcription doubts

Two separate Sol high image passes were frozen before collation. The [first pass](ink-first.txt) has 417 provisional letter positions and 14 masks. The [adjudicated pass](ink.txt) retains the 417 positions in the same 12 rows and 84 groups, with 10 masks. Both retain the complete near-repeat. The first starts `KNIIN IKVEID`, the later span starts `HNIIN IKVEI`, and `NEOCS` occurs in both. Wavy underlines under individual groups leave the purpose of the repeat open. The cramped ending `RDUMT?` includes a possible E-like loop at the baseline, above a separate low e/k-like stroke. The spoken figures give 01388. After `SOK`, the written fourth figure favors 7, giving 01378. Neither figure sequence securely counts the body. [Group collation](evidence/ink-collation.tsv) · [Service and ink marks](evidence/marks.tsv) · [First-pass physical doubts](evidence/physical-doubts.tsv)

## Recovery and comparison

The unedited 417-position mask-preserving screen of widths 11–32 peaks at width 28 with 0.252303 per cell and supplies no comparable connected Russian. The same numerical screen tested four hypothetical 388-position layouts by changing which near-repeat span was omitted and varying the padding of the initial short group. The selected one takes the first transcription, removes groups 15–20 (32 positions) and the last tentative position of group 67, and adds four unknown positions in `G?CU`, `INS` and `LEUT`. It retains `SOK`. The resulting 388-position grid has 384 manuscript positions and four layout masks. The fit uses the first-pass transcription. The later adjudication is recorded separately. [Layout and column order](key.json)

The search uses ragged columns, simulated annealing and a Russian four-gram language model in Latin script. The model integrates over masks and the controls shuffle only the readable letters. The selected configuration used 21 restarts of 62,000 annealing iterations at width 26, with trial 0 on the historical input and 39 shuffled refits. The saved score is 1.0321 per cell and the strongest shuffled refit is 0.218625. These controls are conditional on a layout and width selected using this message. At the frozen order, either of the other two pad positions changes three or two cells, and retaining the earlier span with end padding changes eight. A separate rank comparison finds that dropping plain column 19 and reranking produces identical relative orders for 416 and 671. The rank of that column differs, and the comparison uses two fitted messages. [Fit job](evidence/refit-job.txt) · [Fit scores and ranks](evidence/refit.tsv) · [Dispatch 671 key snapshot](evidence/no671-key.json) · [Replay and numerical refit](RECOVERY.md)

A Sol high reader froze the segmentation and translation from the unbroken projection alone, then checked the span and mask positions against the first pass and layout. The projected Latin reading, interpretive restorations and manuscript transcription are presented separately. [Mechanical projection](decryption.txt) · [Fitted-grid interpretation](PROVISIONAL.md)

## Remaining gaps

- The exact intended grouping of the repeat, short groups, and right margin is unresolved. An authenticated clear or repeat witness would test the 388-position reconstruction.
- Three open projected spans remain. The internal sender, recipient and travel destination all involve proposed repairs.
- The catalogue survey identified no matching earlier decipherment for this serial in the sources checked.

Daniel Bourdeau identified and vetted the exact intercept. The original Polish radio intercept staff and the Warsaw archive preserved the witness. Craig Vander Galien and collaborators published readings of other SALAMBO wires. The Stomoniakov work by tttzqw with Gemini 4 Carbon supplied the frozen Russian corpus, transliteration and search precedent. Earlier published Soviet radiogram readings contributed training material. Andrew Beling with AI agents contributed the independent image passes, the provisional order and the linguistic analysis of this dispatch. [Related SALAMBO work](https://cyphersolver.com/kopp1920.html) · [Stomoniakov study](https://cyphersolver.com/stomoniakov1921.html)

## Replay

Run `python3 -IB replay.py` from this folder to reproduce the two ink counts, the projection, its inverse and source-position trace, three alternate layouts, the mask ledger and the comparison with dispatch 671. The repository adapter maps the frozen editorial spans to their first-pass ink positions, brackets restorations and marks all open spans. It is a mechanical comparison on the fitted layout. [Recovery and commands](RECOVERY.md) · [Repository key replay](replay.tsv)

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 3 November 1920](https://www.ww1ciphers.com/m/15319). 48% of the words of his text stand without brackets. Our own key on our own transcription gives 41% letter for letter. State kept: too many brackets in his own text to follow it.
