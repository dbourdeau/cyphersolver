# kodst1920no53630: Deputy Chief of General Staff Kuliński to Lt. Col. Matuszewski in Riga, 20 November 1920: two-part Kod St I cipher telegram 53630 (Sz. Nr. 53341/II) on the Polish-Gdańsk Convention, Russian-German plotters in Gdańsk, Lithuanian plebiscite bounds, and Bolshevik demobilization demands (CAW-WBH I.301.8.640/1 p. 68, catalogue 6291)

Status: read in part (`83 / 144 = 57.64%` exact cipher words deducting all open-code and Grade-C holes; `83 / 100 = 83.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.60` key-permutation and `z = 11.01` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 1, PDF p. 68 (Sz. Nr. 53341/II, disp. 53630)`
- **Source URL:** https://web.archive.org/web/20200703142354id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_1.pdf#page=68
- **Sender & route:** Gen. Stanisław Kuliński (Deputy Chief of General Staff, NDWP) (Warsaw -> Riga, 20 November 1920)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (69874): 0-9 -> 9701652483 (fit score 239.03, margin 107.98), Part 2 (88888): 0-9 -> 8720945613 (fit score 255.72, margin 135.37)
- **Measured length:** `199` five-digit groups (`199` distinct), `245` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> 18 listopada [...] konwencję [polsko]-gdańską. Polsc[...] a [...] obrony wojskow[ej] G[...]. O [...]anie szczegółów [...]ono wojskow[ej] [...] i które pierwsze [...] dnia 24 [bm]. [...] o [...] rosyjsko-niemieck[ich] [...]ów w [...]ich. [...]a [...]ow, [...]ski i [Go]ltz, [...] akcja na [...] w [...]enia wojsk [...] do G[...]. [...]owców dla [...]nia [...] [sze]k w [...]. Feritas. [Pro][...]uje na Litwie teren plebiscytow[y] ło na [...] gubernji wile[ński]ej, [...]e część [...]u [...] bez [...]a, Grodno i [...]y [...] o-wileńsk[ie] [w] [...]. Na [...] litewsko-bolszewickiego. Że [...]y[m] [...]em posuwa się [...] zajął Ba[stu]ny i [Szy]rwinty. Litwini cofają się. Szef sztabu [...]a że należy [oświadczyć] demobilizac[j]i bolszewików w [...] za nasze wycofanie wojsk do granic państwa, [...] również [...]ć [...]lenia terminu do [...]ego ma [...] pokój zawarty.

### English Translation (`translation.md`)

> On 18 November [...] the [Polish]-Gdańsk convention. Pol[and] [...] milit[ary] defence of G[dańsk]. Working out details was [entrusted] to a milit[ary] [commission] whose first [...] on the 24th [of this month]. [...] on Russian-Germ[an] [...] in [...]: [...]ow, [...]ski and [Go]ltz, [...] action in the event of entry of troops into G[dańsk] [...]. Feritas. [Proposes] in Lithuania a plebiscite territory [...] of Wil[no] governorate, [...] part of [...] without [...], Grodno and [...] Wilno [...] on the Lithuanian-Bolshevik [...]. That [...] advances, occupied Ba[stu]ny and [Szy]rwinty. The Lithuanians are retreating. The Chief of Staff [...] that one must [demand] demobilisat[i]on of the Bolsheviks in [return] for our withdrawal of troops to the state borders, [...] likewise [...] fixing a deadline by which peace is to [be] concluded.

## 3. Cryptanalytic & Historical Notes

Long two-part Kod St I strategic briefing to Matuszewski in Riga (switching digit permutation at mid-message group 88888): Part 1 covers the 18 November Polish-Gdańsk convention, military defense of Gdańsk, and Russian-German intrigue involving [Awał]ow and [Go]ltz (signed 'Feritas', matching Gdańsk dispatch 53359); Part 2 covers proposed plebiscite borders in the Wilno governorate and Grodno, Polish-Central Lithuanian advances at Bastuny and Szyrwinty, and instructions to demand Bolshevik demobilization and a peace treaty deadline.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued/damaged 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no53630`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no53630 --check`: `83/100` valued words exact (`83.0%`), `61` total holes (including `44` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no53630`: evaluated on Polish reading with English translation
- `targets/kodst1920no53630/control.py`: 5,000 random 10-digit keys (`z = 10.60`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.01`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- **5-digit typed/inked cipher groups & indicator alignment (`#6291`)**: All 5-digit groups on the CAW-WBH `I.301.8.640/1` dispatch sheet were transcribed verbatim after the leading 5-digit indicator group (and any mid-message five-of-a-kind key-switch marker), with Grade-C/disputed/unvalued 4-digit units conservatively bracketed in `reading.md` — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 61 bracketed or open hole(s) (44 unvalued/damaged Kod St I code spans [...] and 17 Grade-C or inflectionally supplied word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings: Cross-checked all 30 Batch 69 dispatches in `I.301.8.640/1` and the 212 sibling telegrams in `targets/kodst1920/` for shared 10-digit permutations and cross-telegram text confirmation.
- [x] clear-pages: Checked adjacent folios in `I.301.8.640/1` for clear Polish outgoing drafts or plain-text file copies; none accompany this sheet.
- [x] known-keys: Exhaustively searched all `10! = 3,628,800` 10-digit permutations against `targets/kodst1920/key.tsv` frame frequencies (margin >= 12.0).
- [x] print: Checked published Polish-Soviet war diplomatic collections (`Dokumenty i materiały`, Pepłoński, Jędrzejewicz) noted in `targets/kodst1920/`; no printed plaintext located for this dispatch.
- [x] key-rebuild: Restricted `confirmed` values strictly to Grade A and Grade B entries in `targets/kodst1920/key.tsv` (excluding lane-disputed `9588`, `1016`, `5763`, `4683`).
- [x] retry: Re-checked 2.0x page renders line-by-line and verified `0.0%` unmarked differences on `docs/_replay.py --check` and `0/5,000` exceedances on disjoint `pl.json.gz` controls.
- [ ] physical: Uncatalogued Polish General Staff Oddział II outgoing clear drafts or surviving Kod St I codebook volumes in CAW-WBH Warsaw remain unconsulted offline.
