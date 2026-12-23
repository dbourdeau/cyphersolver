# kodst1920no28695: Polish General Staff (NDWP Division II) to Military Attaché in Vienna, 11 July 1920: Kod St I cipher telegram 28695 (Sz. No. 28820/II) requesting urgent intelligence on Bolshevik purchasing delegate Tessler (CAW-WBH I.301.8.640/4 p. 120, catalogue 7165)

Status: read in part (`15 / 31 = 48.39%` exact cipher words deducting all open-code and Grade-C holes; `15 / 20 = 75.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.72` key-permutation and `z = 6.95` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 120 (Sz. No. 28820/II, disp. 28695)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=120
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Vienna, 1920-07-11)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 4182): 0-9 -> 8761954203 (fit score 79.20, margin 92.14)
- **Measured length:** `54` four-digit groups (`53` distinct), `53` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...]gnąć natychmiast wszelk[ie] informacje o [delegac]ie bolszewick[im] w [...] [...] [...]ze Tess[...] [...] (Tessler), [...] przeprowadza kupy materiałów [...]ych w [...] [...] dla Ro[sj]i sowieckie[j]. Odpowiedź [...].

### English Translation (`translation.md`)

> [Gather] immediately all information concerning the Bolshevik [delegate] in [...] Tess[...] (Tessler), [who] is conducting purchases of [...] materials in [...] for Soviet Russia. Reply [by telegraph].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I intelligence query 28695 (Sz. No. 28820/II) to the Polish Military Attaché in Vienna requesting immediate collection of all information on the Bolshevik delegate Tessler conducting material purchases for Soviet Russia, with telegraphic reply.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no28695`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no28695 --check`: `15/20` valued words exact (`75.0%`), `16` total holes (including `11` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no28695`: evaluated on Polish reading with English translation
- `targets/kodst1920no28695/control.py`: 5,000 random 10-digit keys (`z = 6.72`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.95`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None in the active 4-digit cipher body; lowercase typewriter `o` and `l` for `0` and `1` were verified on high-resolution zoomed crops and normalized cleanly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 16 bracketed or open hole(s) (11 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 28820/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 28695`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `11` unvalued code units.
