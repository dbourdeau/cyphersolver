# kodst1920no50518: Chief of General Staff Rozwadowski to Polish Military Attaché in Bucharest, 7 November 1920: Kod St I cipher telegram 50518 (Sz. No. 51285/II) on courier dispatch and reporting situation, strength, and preparation time via Bucharest to Supreme Command (CAW-WBH I.301.8.640/1 p. 127, catalogue 6321)

Status: read in part (`21 / 34 = 61.76%` exact cipher words deducting all open-code and Grade-C holes; `21 / 28 = 75.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.60` key-permutation and `z = 7.81` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 127 (Sz. No. 51285/II, disp. 50518)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=127
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> Bucharest, 7 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (56738): 0-9 -> 6173509248 (fit score 121.86, margin 57.43)
- **Measured length:** `44` five-digit groups (`44` distinct), `53` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [Zawiadomić] [...]ski że 2 listopada wyjeżdża do [...] z [...]ę[...]mi i pocztą. [...] [musi] podać przez Bukareszt do Naczdow sytuac[j]ę i [liczebność] Rumunem [...]owa oraz jak[i] [czas] potrzebny do przygotowan[ia] akcji.

### English Translation (`translation.md`)

> [Notify] [...]ski that on 2 November [a courier] leaves for [...] with [...] and post. [...] [must] report via Bucharest to Supreme Command the situat[i]on and [strength] [...] as well as wha[t] [time] is needed for prepar[ing] the action.

## 3. Cryptanalytic & Historical Notes

Kod St I instruction from General Staff Chief Rozwadowski to Bucharest ordering notification to [...]ski of a 2 November dispatch carrying mail and requiring a report via Bucharest to Supreme Command on the situation, troop strength, and time required to prepare the operation.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no50518`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no50518 --check`: `21/28` valued words exact (`75.0%`), `13` total holes (including `6` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no50518`: evaluated on Polish reading with English translation
- `targets/kodst1920no50518/control.py`: 5,000 random 10-digit keys (`z = 7.60`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.81`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6321`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 13 bracketed or open hole(s) (6 unvalued/damaged Kod St I code spans [...] and 7 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
