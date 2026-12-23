# kodst1920no53696: Chief of General Staff Rozwadowski to Lt. Col. Matuszewski at the Riga Peace Delegation, 24 November 1920: Kod St I cipher telegram 53696 (Sz. Nr. 53968/II) detailing 6th and 4th Army armistice withdrawal schedules to 15 km west of the frontier on 3 December (CAW-WBH I.301.8.640/1 p. 63, catalogue 6288)

Status: read in part (`41 / 59 = 69.49%` exact cipher words deducting all open-code and Grade-C holes; `41 / 46 = 89.1%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.33` key-permutation and `z = 9.67` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 63 (Sz. Nr. 53968/II, disp. 53696)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=63
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> Riga, 24 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (69874): 0-9 -> 5647138029 (fit score 244.83, margin 121.42)
- **Measured length:** `86` five-digit groups (`86` distinct), `106` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...]ie się oddziałów [6]-go armji [...] się zgodnie z [już] podany[m] pla[nem]. Dnia 3 grudnia o godzinie [...] rozpocznie się odmarsz z granicy na linję [...]ą, w 15 kilometrów na zachód. Oddziały [4] armji osiąg[n]ą [...] od Mostwy do Gawrylczyc [...] o [...]. 24, [...] na odcinku Gawrylczyce-[...]owicze [...] o [...] wobec trudności lokalnych i [...]i[m]. [...]a.

### English Translation (`translation.md`)

> The [withdrawal] of detachments of the [6]th Army [...] in accordance with the [already] stat[ed] pla[n]. On 3 December at [...] hours the march back from the border to the [...] line, 15 kilometres to the west, will begin. Detachments of the [4th] Army will rea[ch] [...] from Mostwa to Gawrylczyce [...]. 24, [...] on the sector Gawrylczyce-[...]owicze [...] in view of local difficulties and [...].

## 3. Cryptanalytic & Historical Notes

Operational Kod St I briefing to Lt. Col. Ignacy Matuszewski in Riga reporting that 6th Army detachments are withdrawing according to plan, that on 3 December the march back from the frontier to a line 15 km west begins, and that 4th Army units will reach the Mostwa-Gawrylczyce sector despite local difficulties.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no53696`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no53696 --check`: `41/46` valued words exact (`89.1%`), `18` total holes (including `13` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no53696`: evaluated on Polish reading with English translation
- `targets/kodst1920no53696/control.py`: 5,000 random 10-digit keys (`z = 9.33`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.67`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6288`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 18 bracketed or open hole(s) (13 unvalued/damaged Kod St I code spans [...] and 5 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
