# kodst1920no53089: Chief of General Staff Rozwadowski to Lt. Col. Matuszewski in Riga, 18 November 1920: two-part Kod St I cipher telegram 53089 (Sz. Nr. 53368/II) on Crimea, the Ukrainian front east of Płoskirów, Bolshevik neutral-zone incursions, and Col. Rybak's courier to Riga (CAW-WBH I.301.8.640/1 p. 71, catalogue 6293)

Status: read in part (`79 / 134 = 58.96%` exact cipher words deducting all open-code and Grade-C holes; `79 / 98 = 80.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.88` key-permutation and `z = 11.12` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 71 (Sz. Nr. 53368/II, disp. 53089)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=71
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> Riga, 18 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (69756): 0-9 -> 1842936075 (fit score 251.09, margin 125.19), Part 2 (11111): 0-9 -> 9830716452 (fit score 238.97, margin 116.55)
- **Measured length:** `189` five-digit groups (`189` distinct), `233` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Sprawa Krymu z[...]a. [...] ukraiń[sk]iego frontu przebieg [...] dnia [nr] listopad 13 kilometrów na wschód od Płoskirówa. [...] Mo[linj]ce [...] w [...] Ukraińców. [...] w [...] [ukraińsk]. [...]a się, przez Pawlenkę i [...]ne jest [ona] ona [...]. Bolszewicy zajęli w pasie neutralny[m] [16] [bm] Seredyna [...]ie [Nowo]grad-Emil[...] i grożą zajęcie[m] [Ziemianki] [6] kilometrów na zachód od e[...]yna. Lati[...]. W [...] wycofania się [...] -go [armji] [oświadcz][a]my [...]enia pod[...]ji. [6] armja zarządziła 18, lokalne przegrupowania. 19 listopad wyjeżdża [kurjer] do [Ryga] z tekst[ami] [...]ów [pułkownik]a Rybaka. E ma [...] i za[j]ęli [...]s. [...]ormi[an] [...] ciężkie. [...]e. Z bolszewikami [...]. Sprawa [...] i [...]u [...]. Rząd [...] zawiera z [Jugosławji] [...] celem gwarantowania [...]ski. W [...] nadal [nad] [...]. [...]tstu jest w [...]i.

### English Translation (`translation.md`)

> The Crimea affair is [...]. [...] course of the Ukrain[ian] front [...] on [...] November 13 kilometres east of Płoskirów. [...] in [...] of the Ukrainians [...] by Pawlenko [...]. The Bolsheviks occupied in the neutr[al] belt on the [16th] [of this month] Seredyna [...] [Nowo]grad-Emil[czyn] and threaten occupation of [Ziemianki] [6] kilometres west of [...]. In [view of] the withdrawal of the [...]th [Army] we [declare] [...]. The [6th] Army ordered on the 18th local regroupings. On 19 November a [courier] leaves for [Riga] with the text[s] of [Colonel] Rybak's [...]. [...] heavy [...] with the Bolsheviks [...]. The government [...] concludes with [Yugoslavia] [...] in order to guarantee [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I intelligence and operational summary to Matuszewski in Riga (switching digit permutation at mid-message group 11111): Part 1 reports on Crimea, the Ukrainian front 13 km east of Płoskirów under Gen. Omelyanovych-Pavlenko, and Bolshevik incursions into the neutral zone near Novograd-Emilczyn; Part 2 covers 6th Army local regroupings on 18 November, a courier departing 19 November for Riga with Col. Józef Rybak's texts, and diplomatic negotiations involving Yugoslavia.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no53089`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no53089 --check`: `79/98` valued words exact (`80.6%`), `55` total holes (including `36` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no53089`: evaluated on Polish reading with English translation
- `targets/kodst1920no53089/control.py`: 5,000 random 10-digit keys (`z = 10.88`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.12`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6293`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 55 bracketed or open hole(s) (36 unvalued/damaged Kod St I code spans [...] and 19 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
