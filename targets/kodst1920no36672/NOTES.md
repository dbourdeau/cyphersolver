# kodst1920no36672: Polish General Staff (NDWP Division II) to Military Attaché in Brussels, 19 August 1920: Kod St I cipher telegram 36672 (Sz. No. 36672/II) warning of Bolshevik agents from Berlin attempting to block munitions ships for Poland (CAW-WBH I.301.8.640/6 p. 26, catalogue 6552)

Status: read in part (`25 / 49 = 51.02%` exact cipher words deducting all open-code and Grade-C holes; `25 / 29 = 86.2%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.14` key-permutation and `z = 6.01` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 26 (Sz. No. 36672/II, disp. 36672)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=26
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Brussels, 1920-08-19)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted directly in 4-digit rzymdwa groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 4965): 0-9 -> 7241593680 (fit score 61.16, margin 100.67)
- **Measured length:** `71` four-digit groups (`70` distinct), `70` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> 17 [...] [przybył]o do [...]u z [Berl]a [...] bolszewików z [...]polfem Brond[tem] [...] [...]n[...]tein na cz[...]e. [...] [...] [...] za[...] [...]ić okręt [...] [...] [...] z [...]ą dla Polski [...] uniemożliw[...] [...] transportowy do Polsk[i]. Poczynić natychmiast odpowiednie kroki.

### English Translation (`translation.md`)

> On 17 [August] [...] Bolsheviks [arrived] at [...] from [Berlin], headed by [...]polf, Brond[t], [and] [...]n[...]tein. [They intend] to [...] a ship [...] with [arms/cargo] for Poland [and] prevent transport [...] to Poland. Take appropriate steps immediately.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 36672 (Sz. No. 36672/II) to the Polish Military Attaché in Brussels reporting that on 17 August a group of Bolsheviks arrived from Berlin with the aim of halting or sabotaging ships carrying war material to Poland, and ordering immediate countermeasures.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no36672`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no36672 --check`: `25/29` valued words exact (`86.2%`), `24` total holes (including `20` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no36672`: evaluated on Polish reading with English translation
- `targets/kodst1920no36672/control.py`: 5,000 random 10-digit keys (`z = 6.14`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.01`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L1 end: two overstruck/X-ed out characters follow 5717 (looks like a cancelled 2-digit error/group), omitted from cipher groups — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 24 bracketed or open hole(s) (20 unvalued/Grade-C Kod St I code spans [...] and 4 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 36672/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 36672`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `20` unvalued code units.
