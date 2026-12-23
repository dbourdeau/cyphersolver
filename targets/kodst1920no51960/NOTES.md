# kodst1920no51960: Deputy Chief of General Staff Kuliński to Lt. Col. Matuszewski in Riga, 15 November 1920: Kod St I cipher telegram 51960 (Sz. No. 51960/II) reporting the Ukrainian Army offensive, retreat toward the Zbrucz for lack of ammunition, and Gen. Wrangel's critical situation (CAW-WBH I.301.8.640/1 p. 74, catalogue 6294)

Status: read in part (`47 / 80 = 58.75%` exact cipher words deducting all open-code and Grade-C holes; `47 / 58 = 81.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.19` key-permutation and `z = 8.86` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 74 (Sz. No. 51960/II, disp. 51960)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=74
- **Sender & route:** Gen. Stanisław Kuliński (Deputy Chief of General Staff, NDWP) (Warsaw -> Riga, 15 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (61429): 0-9 -> 0354619278 (fit score 287.56, margin 162.29)
- **Measured length:** `108` five-digit groups (`108` distinct), `133` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] listopada armja ukraiń[ska] rozpoczęła ofensywę na cał[y] front [...]ając na silną [...] bolszewicką. [...]e siły [armji] [bolszewickiej] oraz [brak] amunicji [...]mi ukraiń[skie] [...]e frontu w kierunku na Jeł[...]kow-Stara[...]. Bolszewik[...] kawalerja [...]ła się na [...] zagra[...]jąc [...]. [...]mi [...] w odwro[cie]. [...]an jest [...] takow[ej] na Zbrucz, o ciężkiej [...] sytuac[j]i generała Wrangla [...] [jszych] da[nych] jednak [...] ma się [...] że i [tam] bolszewicy odnie[...].

### English Translation (`translation.md`)

> On [...] November the Ukrain[ian] Army began an offensive along the who[le] front, [encounter]ing strong Bolshevik [...]. [Superior] forces of the [Bolshevik] [army] as well as [lack] of ammunition [forced] the Ukrain[ian] [...] of the front toward Jeł[...]kow-Stara[...]. Bolshevik cavalry [broke through] on [...] threat[en]ing [...]. [...] in retre[at] [...] toward the Zbrucz. Of the severe [...] situat[i]on of General Wrangel [...] exact da[ta], however [...] it appears that [there] too the Bolsheviks gai[ned] [...].

## 3. Cryptanalytic & Historical Notes

Kod St I front report to Matuszewski in Riga describing the November 1920 Ukrainian Army offensive, Bolshevik counter-pressure and ammunition shortages forcing a Ukrainian retreat toward the Zbrucz River, and the critical military situation of General Wrangel in Crimea.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no51960`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no51960 --check`: `47/58` valued words exact (`81.0%`), `33` total holes (including `22` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no51960`: evaluated on Polish reading with English translation
- `targets/kodst1920no51960/control.py`: 5,000 random 10-digit keys (`z = 9.19`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.86`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6294`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 33 bracketed or open hole(s) (22 unvalued/damaged Kod St I code spans [...] and 11 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
