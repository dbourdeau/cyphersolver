# kodst1920no29983: Polish General Staff (NDWP Division II) to Military Attaché in Riga, 28 August 1920: 5-digit-packed Kod St I cipher telegram 29983 (Sz. No. 38268/II) on prisoner-of-war transports from Russia via Riga and Reval (CAW-WBH I.301.8.640/6 p. 73, catalogue 6565)

Status: read in part (`34 / 66 = 51.52%` exact cipher words deducting all open-code and Grade-C holes; `34 / 42 = 81.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.01` key-permutation and `z = 4.95` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 73 (Sz. No. 38268/II, disp. 29983)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=73
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-08-28)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 61839): 0-9 -> 3784926015 (fit score 137.70, margin 177.22)
- **Measured length:** `73` five-digit groups (`73` distinct), `90` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Obecnie odbywa się [...]a jeńców [...] [...][ami] a Ro[s]ją i Łotwą w [...] [...] zawartych w [...] [...]. Transporty z Rosj [...] przez [Ryga] i Rewl. [...][ć] [telegraficznie] o [...][m] transport[...]cie [...]ów [...] ich poda[...] sił i stan ich u[...]owania oraz [...] [...] [port]ów, na[...] [...] rząd [tam]tej[szy] by [...]ł [...] [port]y [...] [...] [...].

### English Translation (`translation.md`)

> An [exchange] of prisoners is currently taking place between [...] and Russia and Latvia under [agreements] concluded in [...]. Transports from Russia [pass] through [Riga] and Reval. [Report] [by telegraph] on [each] transport of [...], giving their numbers and state of [equipment], as well as [...] of the [trans]ports, [urging] the [local] government to [facilitate] the [trans]ports [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 29983 (Sz. No. 38268/II, packed in 5-digit groups) to the Polish Military Attaché in Riga noting ongoing prisoner-of-war exchanges with transports from Russia passing through Riga and Reval (Tallinn), ordering telegraphic reports on each transport's strength and condition, and instructing him to urge the local government to facilitate.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no29983`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no29983 --check`: `34/42` valued words exact (`81.0%`), `32` total holes (including `24` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no29983`: evaluated on Polish reading with English translation
- `targets/kodst1920no29983/control.py`: 5,000 random 10-digit keys (`z = 5.01`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 4.95`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 6 group 4 (0984?): 5th digit is overstruck — looks like typewriter 'l' (1) or 'b' struck over 'o' (0) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 32 bracketed or open hole(s) (24 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38268/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 29983`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `24` unvalued code units.
