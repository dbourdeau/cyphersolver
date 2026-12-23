# kodst1920no52809: Deputy Chief of General Staff Kuliński to Polish Military Attaché in Stockholm, 16 November 1920: Kod St I cipher telegram 52809 (Sz. No. 53357/II) requesting further intelligence on Russian military representative Colonel [...]dawa (CAW-WBH I.301.8.640/1 p. 33, catalogue 6257)

Status: read in part (`7 / 13 = 53.85%` exact cipher words deducting all open-code and Grade-C holes; `7 / 9 = 77.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.08` key-permutation and `z = 7.09` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 33 (Sz. No. 53357/II, disp. 52809)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=33
- **Sender & route:** Gen. Stanisław Kuliński (Deputy Chief of General Staff, NDWP) (Warsaw -> Stockholm, 16 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (60422): 0-9 -> 1246937850 (fit score 50.54, margin 14.72)
- **Measured length:** `19` five-digit groups (`19` distinct), `22` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] dal[sze] wiadomości o [...] rosyjskiego przedstawiciela wojskow[ego] pułkownika [...] da[...]wa.

### English Translation (`translation.md`)

> [Send] fur[ther] information about the [...] of the Russian milit[ary] representative, Colonel [...]da[...]wa.

## 3. Cryptanalytic & Historical Notes

Kod St I dispatch from Warsaw to the Polish military post in Stockholm requesting further intelligence regarding the Russian military representative, Colonel [...]da[...]wa.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no52809`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no52809 --check`: `7/9` valued words exact (`77.8%`), `6` total holes (including `4` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no52809`: evaluated on Polish reading with English translation
- `targets/kodst1920no52809/control.py`: 5,000 random 10-digit keys (`z = 7.08`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.09`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6257`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 6 bracketed or open hole(s) (4 unvalued/damaged Kod St I code spans [...] and 2 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
