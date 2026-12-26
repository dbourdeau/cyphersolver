# Dispatch 367 to Litvinov, Moscow to Copenhagen, 20 February 1920 (ROSSIA 22910, catalogue 12227): column order recovered from the ciphertext alone, read in part (scan-collated)

Status: in progress (read in part: 72 of 148 words sure = 48.6% on the raw scan-collated decryption, 80 of 148 = 54.1% after aligning the 11 remaining scan-defective groups, 123 of 148 = 83.1% read as sense, 0 unresolved; upgraded from 57 of 147 sure = 38.8% and 10 unresolved after collation against the archival scan).

**Column order recovered from the ciphertext alone and tested once by Brice Dudout (24 December 2026), under a protocol
hashed before any computation on this dispatch. Scan collation against CAW-WBH I.301.8.653 part 3, PDF p. 10 (26 December
2026, performed by an AI model with the decryption and reading in view — not a blind collation) corrected 26 groups,
raised sure words from 57/147 (38.8%) to 72/148 (48.6%; 80/148 = 54.1% with the 11 remaining scan-defective groups
aligned), and all 10 formerly unresolved words are now given a probable or restored reading (0 remaining).** No earlier
reading was found in this repository, its issues and pull requests. The Soviet and British papers named under Escalation
were not searched.

Original solution contributed by Brice Dudout, with Claude agents; scan collation and updated reading/replay by
Feng-Yi (Hamilton) Wang (`agp1p7`), with Gemini. **No person has checked the transcription against the scan or the
reading against the Russian** (the scan collation was performed by an AI model on 300/400 DPI crops with the decryption
and reading in view, with no human check yet). All original files of Dudout's pre-registered test and `check.py` are
preserved verbatim. The order is new; the method and conventions follow the `rossia1920` family.

[Collated reading](collated_reading.md) · [Original reading](reading.md) · [Collated word table](collated_reading.tsv) · [Collation log](collation.tsv) · [Collated English](collated_translation.md) · [Original English](translation.md) ·
[Collated decryption](collated_decryption.txt) · [Collated aligned decryption](collated_aligned_decryption.txt) ·
[Collated transcription](collated_transcription.txt) · [Column order](key.json) · [Replay](replay.py) ·
[Original decryption](decryption.txt) · [Original transcription](transcription.txt) · [Protocol (French)](verification/PROTOCOLE.md)

## The document

- CAW-WBH (Warsaw), NDWP Division II, I.301.8.653 part 3, PDF p. 10:
  https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=10 .
  No image is copied here.
- Kraków station, received 23 February 1920 at 02:48, "oxe de msk"; heading "Nr 1420 w 215 le 22/2"; to Litvinov at
  Copenhagen, extremely urgent, series 251; ROSSIA indicator 22910 at both ends; closes "february twenty 1920 nr 367".
  Sender not named (Chicherin inferred from the series, catalogue entry 12227).
- Indicator 22910 read as key 22 and 910 cells, as agp1p7 read 43975 and 9986 in #3351. The cleaned ciphertext has
  exactly 910 letters.

## Transcription and scan collation

- **Original (`transcription.txt`, preserved verbatim)**: the `wbh_x1` lane's transcription
  (`research/hunt_2026-12-23/wbh_x1/transcriptions.py`, `'367'`), unchanged: 182 groups, six of 6 letters and eight of 4.
  Frozen cleaning (in the protocol): the 6th letter of each 6-letter group is dropped and the `.` of each short group
  stays as a joker. Result `verification/ct367.txt`, 910 letters, SHA-256
  `863e14c090db748e537a5db89aa9f392c00535596ad9fda5a9ea98e3396265d3`.
- **Scan-collated (`collated_transcription.txt`, logged in `collation.tsv`)**: on 26 December 2026 all 182 groups were
  collated by an AI model (Gemini) against high-resolution (300/400 DPI) crops of PDF p. 10, **with the decryption and
  reading in view** (not a blind collation; no person has checked the transcription against the scan yet). The Polish
  operator placed a breve (`ŭ`) over every `u` and wrote closed-loop `e` against open `c`, which settled 26 groups:
  - 4 of the 6 formerly 6-letter groups are actually 5-letter groups on the scan: `ponmo` (g2), `idnga` (g90, `n`
    crossed out on the sheet), `posuf` (g123, ink blot over a struck letter), and `emxht` (g163, split across a line
    break as `em-` / `xht`).
  - `iooau` (g14) has only 4 letters (`iooŭ`) on the scan, recorded as `ioou.`.
  - 21 letter misreadings were corrected from the handwriting (`c`/`e`, `u`/`n` by breve check, `m`/`n`, `v`/`w`, `g`/`q`).
  - 11 groups remain genuinely defective on the scan (2 of 6 letters: `elximt`, `tmonit`; 9 of 4 letters, two of which
    carry the operator's own `?` mark: `lami ?` and `xpoi ?`).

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

`collated_reading.md` (Latin and Cyrillic), word by word in `collated_reading.tsv`, English in `collated_translation.md`. Dudout's
original `reading.md`, `translation.md`, `SHA256SUMS.txt`, `check.py`, `fit.py`, `fit_choice.json`, `fitted_decryption.txt`, and `reading.tsv` remain untouched and pass
unchanged. `replay.py` verifies `collation.tsv` (`transcription.txt` -> `collated_transcription.txt`), reproduces
`collated_decryption.txt` and `collated_aligned_decryption.txt` from `key.json`, verifies `collated_reading.tsv`, and
exposes the standard `docs/_replay.py` interface (0% unmarked).

Content: recognition of Kopp as plenipotentiary for prisoner-of-war affairs; Müller asked for confirmation of the
telegram, so Chicherin confined himself to confirming receipt and asks whether there is an agreement between Müller and
Kopp requiring an answer in that exact form; Kopp to be declared plenipotentiary for all matters, with the right to use
cipher; agreement to admit a Frankfurter Zeitung correspondent to Moscow and a Soviet one to Germany, on condition of
the use of radio; acceptance of Litvinov's proposal to unify the philanthropic missions ("Inform them. Stop."); one
cannot refuse those bringing medicines and milk, but many visitors cannot be looked after, the houses are in a terrible
state, the guests go hungry, Sukharevka is too dear, and hundreds of thousands a day would have to be spent even with
a few guests. "To be continued." The identifications (Viktor Kopp, Hermann Müller) are analysis and were not checked
in print.

## Remaining gaps

- 76 non-sure words (51 probable, 25 restored; 0 unresolved) on the raw scan-collated decryption (`collated_reading.tsv`).
  Blocker: illegible (single reception; the remaining slips and 11 defective groups are present on the manuscript sheet
  itself).
- Widths 27 to 29 and shuffles 4 to 7 not run. Workable; it does not change the order found.

## Escalation

- Dokumenty vneshnei politiki SSSR II (1958) and the British decrypts (TNA HW 12) were not searched for this
  dispatch or its continuation (dispatch 368 or the next number of series 251).
- The continuation ("prodoljenie sleduet") was not looked for among the uncatalogued pages of I.301.8.653.

## Credits

- Brice Dudout (Claude agents): protocol, test, column order, controls, initial reading and translation.
- Feng-Yi (Hamilton) Wang (`agp1p7`, Gemini): scan collation against CAW-WBH I.301.8.653 part 3 PDF p. 10 (with
  decryption and reading in view, not blind), probable/restored readings for all 10 formerly unresolved words, replay
  integration; earlier reading of ROSSIA indicators as key number and cell count (#3351) and ciphertext-only columnar
  breaks of the family (#3351, #3334).
- The wbh_x1 lane (Claude Opus 5.6 swarm, project): initial transcription and vetting of catalogue entry 12227.
- Daniel Bourdeau: the CAW-WBH series and the catalogue.
- Craig Vander Galien (CraigVG): targets/rossia1920, whose published orders of 6608 and 9497 served as positive
  controls, and its key convention.
