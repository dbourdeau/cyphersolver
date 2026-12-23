# kodst1920no50287: Chief of General Staff Rozwadowski to Polish Military Mission in Budapest, 7 November 1920: Kod St I cipher telegram 50287 (Sz. No. 51286/II) announcing the halt of recruitment to foreign detachments in Poland after the armistice (CAW-WBH I.301.8.640/1 p. 37, catalogue 6259)

Status: read in part (`19 / 32 = 59.38%` exact cipher words deducting all open-code and Grade-C holes; `19 / 25 = 76.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 4.72` key-permutation and `z = 5.17` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 37 (Sz. No. 51286/II, disp. 50287)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=37
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> Budapest, 7 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (55637): 0-9 -> 9814023675 (fit score 110.7, margin 46.62)
- **Measured length:** `43` five-digit groups (`43` distinct), `52` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na nr 2 [...] t 1920 zawiadam[ia] się [iż] z [dniem] 27 [...]a [...] 20 został w Polsc[e] wstrzym[any] [...]unk do oddziałów [...]ych. Z tego [...]u przyjazd eksa [...] go jest niemoż[liwy].

### English Translation (`translation.md`)

> In reply to no. 2[...] t of 1920, notice is [given] [that] effective [day] 27 [...] [19]20 [...]ment to [...] detachments in Pol[and] was halt[ed]. For this [reason] the arrival of ex[...] is imposs[ible].

## 3. Cryptanalytic & Historical Notes

Kod St I notice from Warsaw to Budapest advising that effective 27 [October] 1920 recruitment/enlistment into allied/foreign detachments in Poland has been suspended, rendering the arrival of the named person impossible.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no50287`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no50287 --check`: `19/25` valued words exact (`76.0%`), `13` total holes (including `7` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no50287`: evaluated on Polish reading with English translation
- `targets/kodst1920no50287/control.py`: 5,000 random 10-digit keys (`z = 4.72`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.17`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6259`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 13 bracketed or open hole(s) (7 unvalued/damaged Kod St I code spans [...] and 6 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
