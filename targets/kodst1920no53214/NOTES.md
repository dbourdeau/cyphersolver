# kodst1920no53214: Deputy Chief of General Staff Kuliński to Lt. Col. Matuszewski in Riga, 19 November 1920: Kod St I cipher telegram 53214 (Sz. No. 53387/II) promising immediate action upon reply to the 16 October dispatch and noting the Soviet delegation's silence on an incident (CAW-WBH I.301.8.640/1 p. 70, catalogue 6292)

Status: read in part (`20 / 32 = 62.5%` exact cipher words deducting all open-code and Grade-C holes; `20 / 23 = 87.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.63` key-permutation and `z = 7.70` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 70 (Sz. No. 53387/II, disp. 53214)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=70
- **Sender & route:** Gen. Stanisław Kuliński (Deputy Chief of General Staff, NDWP) (Warsaw -> Riga, 19 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (69785): 0-9 -> 1489573602 (fit score 126.11, margin 63.17)
- **Measured length:** `49` five-digit groups (`49` distinct), `60` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] tylko otrzymam odpowiedź o szczegółach zakomunikowany[ch] mi depeszą z dnia [16]/[10] 1 [...] ro[...]ę niezwłocznie. [...] pułkownik[...]u [...]y [delegac]i. Delegacja sowiec[ka] [...] o tym zajściu nie [...]ła [...].

### English Translation (`translation.md`)

> [As soon as] I receive a reply concerning the details communicat[ed] to me by telegram of [16]/[10] [...] I will [...] without delay. [...] Colonel [...] [delegat]es. The Sovi[et] delegation did not [...] about this incident [...].

## 3. Cryptanalytic & Historical Notes

Kod St I dispatch to Lt. Col. Matuszewski in Riga promising immediate action once a reply arrives on details communicated by telegram of [16]/[10], and reporting that the Soviet delegation made no mention of the incident.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no53214`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no53214 --check`: `20/23` valued words exact (`87.0%`), `12` total holes (including `9` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no53214`: evaluated on Polish reading with English translation
- `targets/kodst1920no53214/control.py`: 5,000 random 10-digit keys (`z = 7.63`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.70`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6292`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 12 bracketed or open hole(s) (9 unvalued/damaged Kod St I code spans [...] and 3 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
