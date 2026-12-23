# kodst1920no53359: Deputy Chief of General Staff Kuliński to Polish Military Representative in Gdańsk, 19 November 1920: Kod St I Hughes cipher telegram 53359 (Sz. No. 53379/II) ordering urgent verification of reported Russian-German activity by Bermondt-Avalov and von der Goltz in Gdańsk (CAW-WBH I.301.8.640/1 p. 88, catalogue 6301)

Status: read in part (`43 / 73 = 58.9%` exact cipher words deducting all open-code and Grade-C holes; `43 / 51 = 84.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.19` key-permutation and `z = 8.41` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 88 (Sz. No. 53379/II, disp. 53359)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=88
- **Sender & route:** Gen. Stanisław Kuliński (Deputy Chief of General Staff, NDWP) (Warsaw -> Gdańsk, 19 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (44277): 0-9 -> 0359762418 (fit score 257.51, margin 154.77)
- **Measured length:** `92` five-digit groups (`92` distinct), `113` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] w [...]ie [...]je dnia 15 listopada : [...] [bm] a [...] o [...] rosyjsko-niemieck[ich] [...]ów w Gdańsku. Przybędą Awałow, [...]ski i [Go]ltz. [...]em ma być akcja na [...] w [...]enia wojsk polsk[ich] do G[...]. Plan[ują] [...]owców dla [...]nia [...] [sze]k w [...]ich. Niezwłocznie powyższą wiadomość sprawdzić i zbadać czy ostatnie [...]ie [...]ów nie [...] [je] w [...] z [...]any[m] [...]em.

### English Translation (`translation.md`)

> [...] in [...] reports on 15 November: [...] on Russian-Germ[an] [...] in Gdańsk. Awałow, [...]ski and [Go]ltz will arrive. The [aim] is to be an action in the [event] of entry of Pol[ish] troops into G[dańsk]. They plan [...]ers for [...]ing [...] in [...]. Verify the above report without delay and investigate whether the recent [...] of [...] does not [stand] in [connection] with the [...] [plan].

## 3. Cryptanalytic & Historical Notes

Kod St I intelligence warning sent via Hughes telegraph to Gdańsk quoting a 15 November report on Russian-German plotters in Gdańsk—specifically the expected arrival of Bermondt-Avalov, [...]ski, and von der Goltz in connection with possible Polish troop entry into Gdańsk—and ordering immediate verification (independently cross-confirmed by the 20 November Riga briefing, catalogue 6291).

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no53359`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no53359 --check`: `43/51` valued words exact (`84.3%`), `30` total holes (including `22` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no53359`: evaluated on Polish reading with English translation
- `targets/kodst1920no53359/control.py`: 5,000 random 10-digit keys (`z = 8.19`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.41`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6301`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 30 bracketed or open hole(s) (22 unvalued/damaged Kod St I code spans [...] and 8 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
