# kopp1921no327m — catalogue 11217 (Moscow to Kopp in Berlin, SWET wire 327, relay 160, 11 July 1921)

**Status: in progress — attempted, open.** Transcription is complete; no coherent reading was obtained in this pass.
Claim: https://github.com/dbourdeau/cyphersolver/issues/6290. Work 2 January 2027, by **obtim** with OpenCode (DeepSeek V4.1 Flash), CC BY 4.0.

## What the document is

CAW-WBH (Warsaw), I.301.8.660 part 1, PDF p. 107 lower; Polish intercept heading:
`Poz de Msp dnia 11/7 godzina 2340 / de moskau nr 160 w 72 11/7 1152 polpred Kopp Berlin nr 327 swet`.
Four visible lines of five-digit groups, 13 per line (52 groups), ending visibly with counter `00050`; no closing signature. The original embedded JPEG of p. 107 (2715 × 3439) is sharper than a 3× PDF render and was used for transcription.

## The system and key

The heading carries **swet**: the known SWET family (Russian two-digit/dinome substitution table + mixed-column transposition), with clear 25-group counters `00025`, `00050`. Same family as the read project target `targets/chicherin1921no324` (Moscow → Berlin, 10 July 1921; catalogue 9160).

Known external table: `targets/swet1921/key.tsv` (85 pair rows `00`–`84`; values `00` and `61` unassigned), recovered from ciphertext by Craig Vander Galien (project, December 2026); order bank `targets/swet1921/pool.tsv` + `pool_added.tsv`, with later known orders `053a`, `056`, `057`, `057b`; indicator decimal table `targets/swet1921/decimal.txt`.

Indicator check: the third digits of the first ten body groups (groups after the opener) give `1500?` and `27254` → labels `05?` and `054`. Late groups give `686`/`116` or `443`/`686` depending on treatment of the final counter; they do not form the usual matching code + size pair (compare no. 324: `032`/`460` twice). The damaged `4...` and the uncertain/possibly truncated ending are the immediate blockers.

## Transcription

`transcription.txt` (52 group tokens):

```
17935 42188 35546 13019 97002 4... 26283 32763 56243 20561 69400 24431 19035
?1197 20668 98112 97842 29246 77835 78116 81155 52250 26478 91542 43461 00025
?1431 92411 79531 10666 20684 29683 43758 8?521 24501 15302 53331 28519 10434
?05?? 65964 67838 83333 55711 16155 95946 50974 62614 52223 41906 43556 00050
```

`4...` is the damaged group as printed; `?` marks unclear/faint digits. Source link: https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=107 (local copy supplied by obtim: `I_301_8_660_1.pdf`).

## What was tried and ruled out

- Prior art: no published reading of this Moscow radio no. 327 / opening `17935 42188` found. Project `targets/swet1921/PRIOR_ART.md` and catalogue vetting record searches of DVP IV, Moskva–Berlin I, DECODE, Cryptiana, Lasry and the Polish print index with no match; additional web queries 2 Jan 2027 found only project pages and general catalogues. British TNA HW 12, US RG 457 NR 1894 and Soviet AVP RF/RGASPI remain unchecked, so a period reading may exist.
- Same page: no interlinear decipherment, no marginal plaintext, no clear copy. Same-page no. 324 is read in `targets/chicherin1921no324`, but its order does not fit this text.
- Known SWET key applied: all orders in `targets/swet1921/pool.tsv` and `pool_added.tsv` (including 050–059), plus `053a`, `056`, `057`, `057b`; variants skipping/keeping counters, dropping the last two / before-last / no late groups, fills 0–5, and damaged-group length variants 1–8 characters. No coherent Russian reading. The Latin SWET table (`targets/swet1921_latin`) and its order bank were also tested; nothing readable.

## Transcription doubts

- `4...` (line 1, group 6) — read: damaged group printed `4...`; checked: image (original JPEG and 3× render); the hidden character count and third digit are unresolved.
- `?1197` (line 2, group 1) — read: first digit hidden by the stain, visible `1197`; checked: image; first digit remains `?`.
- `?1431` (line 3, group 1) — read: first digit faint, probably `3` but marked `?`; checked: image.
- `8?521` (line 3, group 8) — read: second digit unclear (`0` or `6`); checked: image; kept `?`.
- `?05??` (line 4, group 1) — read: first and last digits faint; checked: image; kept `?`.

## Remaining gaps

- The damaged first-line group `4...` hides a digit needed for the early indicator and payload — blocker: illegible; needs a clearer or second copy.
- Early/late indicators do not agree on order/length (`05?`/`054` vs late labels), and the visible text ends at counter `00050` with no closing signature — blocker: needs-physical-access; check whether the telegram continues beyond p. 107 or whether a different order/length convention applies.
- Known SWET family orders tested without a coherent reading; no original key sheet or printed reading for this dispatch found — blocker: no-key-material; check TNA HW 12, RG 457 NR 1894 and AVP RF/RGASPI.
- Uncertain digits marked `?` on the scan — blocker: illegible; settle on a better scan or second reception.

## Escalation

- [x] siblings: checked same-page no. 324 (`targets/chicherin1921no324`) and all known SWET orders in `targets/swet1921`.
- [x] clear-pages: checked p. 107 lower and adjacent pages 106, 108, 109; no plaintext, worksheet or clear copy.
- [x] known-keys: applied `targets/swet1921/key.tsv` + order bank, plus Latin table, with framing/fill variants.
- [ ] print: prior-art searches of DVP IV, Moskva–Berlin I, DECODE, Cryptiana, Lasry and Polish index done by the project; no match; continuation/period reading may survive in unchecked archives.
- [ ] key-rebuild: no new order recovered; all known orders failed.
- [ ] retry: obtain a second copy/continuation of Moscow radio no. 327 or check TNA HW 12 / RG 457 NR 1894 / AVP RF / RGASPI.

## Files

- `transcription.txt` — line-by-line transcription with `?` marks.
- `WORKLOG.md` — dated step log.
- `check_swet.py` — helper reproducing the indicator labels and testing known orders; prints candidate decodes (no reading asserted).
- `sources.tsv` — links and what was checked.
