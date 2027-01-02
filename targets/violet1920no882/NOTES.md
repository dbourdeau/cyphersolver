# VIOLET radiogram 882, Berlin–Moscow, 30 December 1920

**Status: in progress**

The tentative 25-column fit gives connected instructions for the cipher department. The counted edition has 23 exact occurrences, 42 restored words and three conjectural words across 68 proposed lexical spans. Counting each of the three additional unresolved stretches as at least one hole gives 23 of an estimated 71, with 48 holes. This is a count on a fitted reconstruction with editorial word divisions. Three protocol words and four possible delimiters are accounted for in the ledger separately. [Article](WRITEUP.md) · [Reading count](reading-count.txt) · [Alignment](alignment.tsv)

## Source and text

Central Military Archive, Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660, part 7. The upper typescript on PDF p. 5, f. 845, gives dispatch 882 of 30 December 1920, Kopp to Chicherin, a Nauen heading dated 1 January at 09:40, the spoken indicator, the closing digits `79494`, and Kopp's name. The next relay, 410, is a separate dispatch. The nine ciphertext lines start `DOSKO VELIO RO SO`. [Typescript scan](https://wbh-wyszukiwarka.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=5) · [Source ledger](sources.tsv)

The rechecked transcription has 98 typed groups, 482 positions and two unclear positions marked `?`. The earlier screen also masked the opening of `EAEK`; the scan control rereads it as E. The optional slot in `RO?SO` gives 483 positions. Neither of these streams is the fitted 494-position input. The archive's indicator provides the length hypothesis. [Typed lines](transcription.txt) · [Group and line ledger](transcription.tsv) · [Earlier transcript](evidence/first-transcription.txt) · [Anchored stream](anchored.txt)

## Fitting changes and failures

- The initial literal screen reached 0.5639 against a stronger shuffled maximum of 0.5990. At 21 columns it reached 0.2866 against 0.3276 on the external shuffle. The plan's margin and connected-text conditions both missed. [First-screen output](evidence/first-screen.txt)
- The fixed 18-column VIOLET order published for a separate telegram, 6714, failed on both 882 source streams. The recorded empirical tails were 0.813 for the observed stream and 0.492 for the anchored stream against 999 random orders. The saved order and the literal transfers are included. [Prior order credit](https://cyphersolver.com/violet1920.html) · [Recorded transfer results](evidence/transfer-results.tsv) · [Observed transfer](evidence/observed-w18.txt) · [Anchored transfer](evidence/anchored-w18.txt)
- The tentative 25-column fit drops the visible **S** in `CASCHO` and **V** in `VHIMAE`, adds a conjectural position each before the opening E of `EAEK`, the O of `AOPR` and the C of `ICIE`, and inserts two fully masked five-position groups after cells 220 and 315 of the adjusted 484-position grid. All changes beyond the possible `RO?SO` slot are choices from the fit. The sixteen fitted masks include two unread typed positions, one image-anchored slot and thirteen further fitted positions. [Edit ledger](cipher-edits.tsv) · [Source-to-fit map](positions.tsv)
- At width 25 the real-row score was 0.84349 and the largest of nine equally budgeted shuffled refits was 0.0780424. The width had already been selected, so this comparison is diagnostic. The lower scores from width 19 and 26 are retained. The dossier's fixed replay reproduces the selected row and the decoded observed and anchored streams. The score rows are records of the numerical search. [Shuffled refits](evidence/shuffled-refits.tsv) · [Other widths](evidence/other-widths.tsv) · [Observed at width 25](observed-w25.txt) · [Anchored at width 25](anchored-w25.txt)

The archive reinspection and independent reading were conducted by Sol at high effort on 12 December 2026. The first reading was frozen before the image controls were consulted. The included first-reading files preserve the original text and transcription-based interpretation, with the project paths in the note identifying their original locations. The dossier uses its own fixed replay and the earlier reading ledger. [Frozen first reading](first-reading.md) · [Supplied first-fit text](evidence/selected-fit.txt) · [Replay](replay.py) · [Prior work](PRIOR_ART.md)

## Transcription doubts

- `RO SO`, body line 1. A faint trace and single-character pitch motivate an extra slot. The received transcription preserves the space, and the 483-position trial marks the slot as unknown.
- `FVKR?` and `TOY?A`, body lines 7 and 9. The obscured letters remain unknown. The literal body preserves the distinction between written letters and a candidate missing position.
- `CASCHO` and `VHIMAE`, body lines 4 and 8, have six visible letters each. The fit omits one letter from each. The observed transcription preserves both and the edit ledger gives the exact sites.
- `EAEK`, `AOPR` and `ICIE` are visibly short groups. Their fit-selected insertion sites are specified in the ledger. The scan does not establish those sites or the two full absent groups.
- In the Russian, “данная”, the form of “repeated” and the final request formula remain conjectural. `XDJIMOMX` is literal. The parallel fitted phrase has `TUIOLETX`, with one repaired letter in `UIOLET` and a possible opening delimiter. [Alternative readings](alternative-results.tsv)

## Remaining gaps

- **Workable** — The physical basis of the 494-position reconstruction remains uncertain, particularly the five fitted local edits and two wholly masked groups.
- **Workable** — Fit positions 117–120 (`?TTP`), 264–273 (`ASZACHVIDU`) and 296 (`Q`) remain unresolved in the counted word partition. Other uncertain words and markers appear in the fit alignment.
- **Needs physical access** — A second reception, Soviet clear copy or contemporary decipherment has yet to be identified for this serial. Related serials and the same-date forwarding note provide context.

## Escalation

- [x] Read the specific archive image, collate the earlier transcript and retain all doubtful groups.
- [x] Compare earlier fixed keys and record failed transfers.
- [x] Freeze and independently read the fitted letters, and record local alternatives, masks and exclusions.
- [ ] Test the key and loss placement against an independent witness. Compare unworked receptions or archival decrypts if identified.

Run `python3 -I replay.py` from the dossier folder. It reproduces 16 stored outputs byte for byte, checks the insertion and exclusion map, reconstructs the 494-position fit, and verifies the estimated 23/71 count against the profile. [Rerun the search and shuffled refits](search/REPLAY.md). With `--output DIR` it writes fresh copies of the derived files. [Alphabetic output](literal-latin.txt) · [Literal Cyrillic](literal-ru.txt) · [Edited Russian](reading-ru.md) · [English](translation-en.md)

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 30 December 1920](https://www.ww1ciphers.com/m/2760). 32% of the words of his text stand without brackets. Our own key on our own transcription gives 32% letter for letter. State kept.
