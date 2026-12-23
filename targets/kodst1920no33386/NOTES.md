# kodst1920no33386: Polish General Staff (NDWP Division II) to Lt. Michalski at Polish Military Mission in Sevastopol, 4 August 1920: two-key Kod St I cipher telegram 33386 (Sz. No. 33562/II) on the 30 July armistice delegation to Red Army command, preparation for further combat, and Gen. Wrangel / Gen. Makhrov military intelligence (CAW-WBH I.301.8.640/5 p. 91, catalogue 6502)

Status: read in part (`54 / 92 = 58.7%` exact cipher words deducting all open-code and Grade-C holes; `54 / 68 = 79.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 11.24` key-permutation and `z = 11.36` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 91 (Sz. No. 33562/II, disp. 33386)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=91
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Sevastopol, 1920-08-04)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (3075): 0-9 -> 3025167489 (fit score 164.74, margin 154.11), Part 2 (9999): 0-9 -> 2839547160 (fit score 109.76, margin 124.67)
- **Measured length:** `142` four-digit groups (`140` distinct), `140` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...]. nr [...] [...]. Naczdow na [skutek] stanowiska [...] i [...]ku [...] [...] wysłało 30 lipca [...]ę do dow Czerwone[j] Armji w sprawie zawiesz[eni]a broni. Stanowisko bolszewickie w [...] [...] rozejmu i pokoju jeszcze nie znan[e]. [...]i będą komunikowan[e], kraj przygotowuje się jednak do dalsze[j] [...]. Villa. [...] Wrangla [co] [do] przerzucen[ia] z frontu polsk[iego] na krymski niedokładny. [Nr], [...], [...] i 58 [...] z [...]iem 17 [...] brygady w [...]ści nadal na [linji] front[u]. [...] będzie [...]owi Mach[em]owi wyda[ny] [...] za udzielony [...] sztab w ich misj [...].

### English Translation (`translation.md`)

> In reply to [your] no. [...] [...]. As a [result] of the position of [...] Supreme Command sent a [delegat]ion on 30 July to Red Army command regarding a suspension of arms. The Bolshevik position on [...] an armistice and peace is not yet know[n]. The [result]s will be communicat[ed], however the country is preparing for further [...]. [Check: Villa.] Wrangel's [...] [regarding] redeployments from the Pol[ish] front to the Crimean front is inaccurate. [Nos.] [7], [...] and 58 [...] with [...] of the 17[4th] brigade remain in [...] on the front [line]. [...] will be issu[ed] to [General] Makh[rov] [...] for the [...] granted by the staff in their missi[on].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 33386 (Sz. No. 33562/II, switching digit permutation at marker 9999 after Part 1 check word Villa) to Lt. Michalski in Sevastopol reporting that Supreme Command sent a delegation on 30 July to Red Army headquarters regarding an armistice while the country prepares for further fighting, assessing Wrangel's intelligence on transfers from the Polish to the Crimean front as inaccurate, confirming formations still on the front line, and noting communication with General Makhrov's mission.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no33386`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no33386 --check`: `54/68` valued words exact (`79.4%`), `38` total holes (including `24` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no33386`: evaluated on Polish reading with English translation
- `targets/kodst1920no33386/control.py`: 5,000 random 10-digit keys (`z = 11.24`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.36`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 2, pos 1: faint stray typed letter 'v' immediately after '8849' (transcribed as '8849') — read: as typed/inked on archival sheet; checked: image, decode.
- Line 13, pos 6: faint stray typed letter 'b' immediately after '1450' (transcribed as '1450') — read: as typed/inked on archival sheet; checked: image, decode.
- Line 14, between '7985' and '0671': a mistyped 4-digit group (appears to be '6671') is heavily overstruck/crossed out with 'x'/'m' and omitted from transcription — read: as typed/inked on archival sheet; checked: image, decode.
- Declared count note '141-94' in pencil differs by 1 from actual 142 typed non-cancelled groups (5 + 12*10 + 9 + 8 = 142) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 38 bracketed or open hole(s) (24 unvalued/Grade-C Kod St I code spans [...] and 14 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 33562/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 33386`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `24` unvalued code units.
