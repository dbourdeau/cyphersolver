# kodst1920no53270: Deputy Chief of General Staff Kuliński circular to five Polish overseas military posts, 30 November 1920: Kod St I cipher telegram 53270 (Sz. No. 55141/II) ordering verification of reports in American sources on Soviet affairs (CAW-WBH I.301.8.640/1 pp. 55-56, catalogue 6269)

Status: read in part (`10 / 14 = 71.43%` exact cipher words deducting all open-code and Grade-C holes; `10 / 12 = 83.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.75` key-permutation and `z = 6.68` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF pp. 55-56 (Sz. No. 55141/II, disp. 53270)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=55
- **Sender & route:** Gen. Stanisław Kuliński (Deputy Chief of General Staff, NDWP) (Warsaw -> Tokyo, Helsingfors, Riga, Washington, and London, 30 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (50266): 0-9 -> 8312569074 (fit score 70.43, margin 28.77)
- **Measured length:** `27` five-digit groups (`27` distinct), `32` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Sprawdzić podawan[e] w [...] [amerykańsk]ich wiadomości [...] [o] [sowiec]sk[...]. Podać do wiadomości Oddziałowi 2 Naczdow.

### English Translation (`translation.md`)

> Verify the reports giv[en] in [Americ]an [...] [concerning] [Soviet] [...]. Report to Division 2 of Supreme Command.

## 3. Cryptanalytic & Historical Notes

Circular Kod St I instruction transmitted by radio to Tokyo, Helsingfors, and Riga and by Hughes telegraph to Washington and London (with Riga's December repeat request on p. 56), ordering verification of reports published in American sources concerning Soviet affairs for Division II of Supreme Command.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no53270`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no53270 --check`: `10/12` valued words exact (`83.3%`), `4` total holes (including `2` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no53270`: evaluated on Polish reading with English translation
- `targets/kodst1920no53270/control.py`: 5,000 random 10-digit keys (`z = 6.75`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.68`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6269`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 4 bracketed or open hole(s) (2 unvalued/damaged Kod St I code spans [...] and 2 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
