# kodst1920no50631: Chief of General Staff Rozwadowski to Polish Military Mission in London, 8 November 1920: Kod St I cipher telegram 50631 (Sz. No. 51288/II) explaining Major [...]ałkowski's stay and combat withdrawal from Wilno alongside a Lithuanian division (CAW-WBH I.301.8.640/1 p. 30, catalogue 6256)

Status: read in part (`69 / 117 = 58.97%` exact cipher words deducting all open-code and Grade-C holes; `69 / 88 = 78.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.41` key-permutation and `z = 8.73` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 30 (Sz. No. 51288/II, disp. 50631)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=30
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> London, 8 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (47433): 0-9 -> 4179832605 (fit score 232.13, margin 116.89), Part 2 (77777): 0-9 -> 9320681754 (fit score 167.62, margin 72.49)
- **Measured length:** `152` five-digit groups (`152` distinct), `187` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na nr [...] t. Co do [...] [major]a [...]ałkowski to Naczdow zawiadam[ia] [...] na dla [piln]ego [...]ystania że pobyt jego w Wiln[ie] jest [...] [zrozumiał]y gdyż [...] i jon z [...], w [czas]ie cofania [się] wojsk polsk[ich] z Wiln[a] [...] stanowisko [szef]a [...]a inform[ac]yjnego [...]ą pił [do] [form]owania [...] u [...]ników wileńskich ma te [...]. [...] którymi w [...] walcz[ą]c z bolszewik[ami] w obronie [...] ne[go] [...]a cof[ając] [się] z Wiln[a] mając rannych i zabitych. Nic [...]nego że razem z tymi [...]ami [...]mi z samego Wiln[a] wraz z dywizją [...]o litewską wrócił na [...] i [...] z [...]ej [...] i [...]ą bronił przed [...]em [...].

### English Translation (`translation.md`)

> In reply to no. [...] t. Regarding the [...] of [Major] [...]ałkowski, Supreme Command [informs] [...] for [urgent] [...] use that his stay in Wiln[o] is [...] [understandab]le, since [...] and he from [...], [at the time] of the withdrawal of Pol[ish] troops from Wiln[o] [...] the post of [chief] of the [...] inform[at]ion [...] to the [form]ing of [...] Wilno [...]ers has these [...]. [...] with whom in [...] fight[in]g against the Bolshevik[s] in defence of [...] withdraw[ing] from Wiln[o], having wounded and killed. Nothing [...] that together with these [...] from Wiln[o] itself along with a [...] Lithuanian division he returned to [...] and [...] defended against [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I telegram (switching digit permutation at mid-message marker 77777) from General Staff Chief Rozwadowski to London explaining Major [...]ałkowski's stay in Wilno during the earlier Polish retreat, his intelligence/information post, and his unit's fighting against the Bolsheviks alongside a Lithuanian division with wounded and killed.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no50631`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no50631 --check`: `69/88` valued words exact (`78.4%`), `48` total holes (including `29` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no50631`: evaluated on Polish reading with English translation
- `targets/kodst1920no50631/control.py`: 5,000 random 10-digit keys (`z = 8.41`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.73`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6256`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 48 bracketed or open hole(s) (29 unvalued/damaged Kod St I code spans [...] and 19 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
