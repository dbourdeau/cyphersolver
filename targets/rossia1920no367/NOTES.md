# Dispatch 367 to Litvinov, Moscow to Copenhagen, 20 February 1920 (ROSSIA 22910, catalogue 12227): column order recovered from the ciphertext alone, read in part

Status: in progress (read in part: 57 of 147 words sure, 38.8%; the doubtful groups still have to be checked against the scan).

**Column order recovered from the ciphertext alone and tested once, under a protocol hashed before any computation
on this dispatch. Read in part: 57 of 147 words sure (38.8%); 49 probable, 31 restored, 10 unresolved. With the
probable words, 106 of 147 (72.1%).** No earlier reading was found in this repository, its issues and pull requests.
The Soviet and British papers named under Escalation were not searched.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcription against the scan or the
reading against the Russian. The order is new; the method and conventions follow the rossia1920 family.

[Reading](reading.md) · [Word table](reading.tsv) · [English](translation.md) · [Decryption](decryption.txt) ·
[Fitted decryption](fitted_decryption.txt) · [Transcription](transcription.txt) · [Column order](key.json) ·
[Protocol (French)](verification/PROTOCOLE.md)

## The document

- CAW-WBH (Warsaw), NDWP Division II, I.301.8.653 part 3, PDF p. 10:
  https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=10 .
  No image is copied here.
- Kraków station, received 23 February 1920 at 02:48, "oxe de msk"; heading "Nr 1420 w 215 le 22/2"; to Litvinov at
  Copenhagen, extremely urgent, series 251; ROSSIA indicator 22910 at both ends; closes "february twenty 1920 nr 367".
  Sender not named (Chicherin inferred from the series, catalogue entry 12227).
- Indicator 22910 read as key 22 and 910 cells, as agp1p7 read 43975 and 9986 in #3351. The cleaned ciphertext has
  exactly 910 letters.

## Transcription

`transcription.txt` is the wbh_x1 lane's transcription (research/hunt_2026-12-23/wbh_x1/transcriptions.py, '367'),
unchanged: 182 groups, six of 6 letters and eight of 4. Frozen cleaning (in the protocol): the 6th letter of each
6-letter group is dropped and the '.' of each short group stays as a joker. Result `verification/ct367.txt`,
910 letters, SHA-256 863e14c090db748e537a5db89aa9f392c00535596ad9fda5a9ea98e3396265d3.

## The system and the key

ROSSIA single columnar transposition, Russian in Latin letters, width 26, 35 rows (26 × 35 = 910, a full grid).
`key.json`: `block_k_is_plain_column` = [11, 19, 14, 9, 16, 22, 24, 0, 1, 13, 17, 3, 15, 23, 20, 8, 10, 21, 5, 18, 4,
6, 12, 2, 7, 25], the convention of `readout_order_zero_based` in `targets/rossia1920/keys.json` (block k of the wire
fills plain column `block_k_is_plain_column[k]`). The order was not among the 172 held orders tried at vetting (catalogue entry 12227).

## The test (24 December 2026)

Protocol `verification/PROTOCOLE.md` (French), SHA-256 ad17dcd59f874b43582e9ecbd3e18dd2f2dad6af7b0e6c355574951177dbf1c8,
written after tuning on 6608, 9497 (published orders of targets/rossia1920) and one artificial text only. Program
`verification/src/tr.c` (SHA-256 5b3cbcdb...; simulated annealing, 4-grams, joker), language model `rulat.bin`
(SHA-256 f6ec0c31...; local Russian corpora transliterated to ROSSIA letters, no ROSSIA or Chicherin dispatch; not
in the repository, see `verification/rulat.info` and `verification/src/build_lm.py`). Widths 21 to 29, four seeds,
25 starts × 2,000,000 steps.

1. **Positive controls, before the target** (`verification/controls/controles.txt`): 6608 (W 25, 100% of
   letters), 9497 (W 29, 100%), synA26 (W 26, 92.0%), synB24 (W 24, irregular grid, 92.6%). All four pass. Only
   synB24 is a blind control: the settings had been tuned on the other three. The program was given none of the
   orders. `verification/RESULTAT.md`, left as written, calls all four blind ("à l'aveugle"); that is too strong.
2. **Target**: best width 26, score −3.307; widths 21 to 25: −4.19 to −4.31. **Shuffled ciphertexts** (nos. 0-3,
   widths 21 to 26): best −4.21. Margin 0.90 against a threshold of 0.30 (`verification/controls/widths.tsv`).
3. **Held-out portion**: the order searched on rows 1-25 alone (650 letters) is the same, 4 seeds of 4
   (`controls/runs/ho_train_s*.out`). Applied to rows 26-35 (260 letters): −3.343, against −4.713 at best for 200
   random orders (`ho_randorders.out`) and −4.575 at best for 200 shuffled ciphertexts under the same order
   (`ho_shufct.out`).
4. Russian words on more than three rows running. By the protocol: **order recovered ("lu")**.

**Departures from the protocol, stated as they are.** The run was stopped by the coordinator before the end:
widths 27 to 29 were not finished for the target or the shuffles; at width 26 only 2 of the 4 seeds of the target and
1 or 2 of each shuffle finished; shuffles 4 to 7 (planned at width 26) left no output. `verification/RESULTAT.md`
says "nos. 0 to 7"; the outputs hold nos. 0 to 3 only. The script of the held-out test was not kept, only its
outputs. Nothing was adjusted after the result.

**Corrected on 24 December 2026, after a review of the pull request.** `verification/src/lm.h`, which `tr.c`
includes, was missing and is added (SHA-256 75088639...; the protocol hashes `tr.c` but not this file). The frozen
`tr.c` compiles with it (`cc -O2 -o tr tr.c -lm`) and, with `rulat.bin`, gives −3.3065 again for the order in
`key.json`. A full re-run still needs `rulat.bin`, which is not published. Local folder names in `PROTOCOLE.sha256`,
`rulat.info`, `build_lm.py`, `evalr.py`, `prep.py` and `job.sh` were replaced after the measure by a bare file name or
by the placeholder `$WORK`, to be set by hand before a run; nothing else in them changed. The files hashed in the
protocol (`tr.c`, `ct367.txt`) and the protocol itself are untouched.

## Reading

`reading.md` (Latin and Cyrillic), word by word in `reading.tsv`, English in `translation.md`. Made after the test.
`fit.py` is a reading aid made after the test: in the 14 defective groups it tries every position for the extra or
missing letter, with the order fixed, and keeps the best by the same language model (`fit_choice.json`,
`fitted_decryption.txt`; 38 cells change). Words that depend on it are graded probable at best. `check.py` rebuilds
the ciphertext from the transcription, checks it against the frozen file, rebuilds both decryptions, checks that every
letter of `decryption.txt` is in a word or a separator, and counts the grades.

Content: recognition of Kopp as plenipotentiary for prisoner-of-war affairs; Müller asked to confirm the telegram;
Kopp to be declared plenipotentiary for all matters, with the right to use cipher; agreement to admit a Frankfurter
Zeitung correspondent to Moscow and a Soviet one to Germany, on condition of the use of radio; acceptance of
Litvinov's proposal to unify the philanthropic missions; the visitors cannot be looked after, the houses are in a
terrible state, the guests go hungry, Sukharevka is too dear. "To be continued." The identifications (Viktor Kopp,
Hermann Müller) are analysis and were not checked in print.

## Remaining gaps

- 10 unresolved and 31 restored words (`reading.md`, section Unresolved). Blocker: illegible (single reception;
  the slips are those of the copy). Workable in part by a collation of the 14 defective groups and of the doubtful
  letters (u/n, c/e) against the scan.
- Widths 27 to 29 and shuffles 4 to 7 not run. Workable; it does not change the order found.
- The transcription was not collated again against the scan for this target, and no person has read the Russian.

## Escalation

- Dokumenty vneshnei politiki SSSR II (1958) and the British decrypts (TNA HW 12) were not searched for this
  dispatch or its continuation (dispatch 368 or the next number of series 251).
- The continuation ("prodoljenie sleduet") was not looked for among the uncatalogued pages of I.301.8.653.

## Credits

- Brice Dudout (Claude agents): protocol, test, reading and translation.
- The wbh_x1 lane (Claude Opus 5.6 swarm, project): transcription and vetting of catalogue entry 12227.
- Daniel Bourdeau: the CAW-WBH series and the catalogue.
- Craig Vander Galien (CraigVG): targets/rossia1920, whose published orders of 6608 and 9497 served as positive
  controls, and its key convention.
- Feng-Yi (Hamilton) Wang (agp1p7): the reading of ROSSIA indicators as key number and cell count (#3351) and the
  ciphertext-only columnar breaks of the family (#3351, #3334).
