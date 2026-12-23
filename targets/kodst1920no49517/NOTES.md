# kodst1920no49517: Chief of General Staff Rozwadowski to Polish Military Attaché in Reval, 9 November 1920: Kod St I radio cipher telegram 49517 (Sz. No. 51274/II) assessing reports of German forces in Lithuania and denying the presence of special German detachments (CAW-WBH I.301.8.640/1 p. 50, catalogue 6266)

Status: read in part (`20 / 38 = 52.63%` exact cipher words deducting all open-code and Grade-C holes; `20 / 30 = 66.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.80` key-permutation and `z = 6.25` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 50 (Sz. No. 51274/II, disp. 49517)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=50
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> Tallinn (Reval), 9 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (63822): 0-9 -> 0418659732 (fit score 140.12, margin 63.85)
- **Measured length:** `49` five-digit groups (`49` distinct), `60` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [Na] [tam]. nr 15 [...]. Po [...]iu da[nych] [...]ała się wiadomość o wojsk[ach] niemieck[ich] na [...]u litewsk[...] z [jon]ą. Na Litwie sił niemieck[ich] [...]ików w sił[e] i 2 [...]ów, specjal[nych] oddziałów niemiec[kich] nie [...]ono.

### English Translation (`translation.md`)

> [In reply to] [your] no. 15[...]. After [...]ing the da[ta], the report of Germ[an] troop[s] on the Lithuani[an] [...] turned out [...]. In Lithuania Germ[an] forces [...] in strength and 2 [...], no speci[al] Germ[an] detachments were [found].

## 3. Cryptanalytic & Historical Notes

Kod St I intelligence reply from Warsaw to Reval evaluating reports of German troops in Lithuania and reporting that no special German detachments were confirmed.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no49517`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no49517 --check`: `20/30` valued words exact (`66.7%`), `18` total holes (including `8` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no49517`: evaluated on Polish reading with English translation
- `targets/kodst1920no49517/control.py`: 5,000 random 10-digit keys (`z = 5.80`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.25`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6266`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 18 bracketed or open hole(s) (8 unvalued/damaged Kod St I code spans [...] and 10 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
