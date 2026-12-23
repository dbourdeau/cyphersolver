# kodst1920no38391: Polish General Staff (NDWP Division II) to Lt. Michalski in Sevastopol, 26 August 1920: 5-digit-packed Kod St I cipher telegram 38391 (Sz. No. 38256/II) summarizing northern victory west of Mława and inquiring about Gen. Makhrov's departure from Crimea (CAW-WBH I.301.8.640/6 p. 71, catalogue 6564)

Status: read in part (`62 / 109 = 56.88%` exact cipher words deducting all open-code and Grade-C holes; `62 / 70 = 88.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.69` key-permutation and `z = 11.70` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 71 (Sz. No. 38256/II, disp. 38391)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=71
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-08-26)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 50427): 0-9 -> 4917305628 (fit score 183.60, margin 274.88)
- **Measured length:** `120` five-digit groups (`118` distinct), `148` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] [...]nie [...] bolszewickich na zachód linji [...] linj Mław[a] [...] toku. Zajęliśmy [...]. Przy[...]szkwy [...]ę[...]my [...] jeńców i zdobycz. [...] [...]kow bolszewickich w re[j]onie [...] w toku, [...]ęto [...] jeńców 20 dział i [...] karabinów maszyn. [...] [...] na północy jest [...] ukończeniu. Armje bolszewików [...]ci[...] na [...] [...] tysięcy w [...] [...] [...]tych i rannych. Od [...] [...] do Dniestru lokalne walki i [...][ki]. Natychmiast podać czy Mach[em] [...] z Krym[u] [...] i. Czy miał [...]ać do Polsc[e] bezpośrednio czy drogą [...] [...][...]ną. Czy [...] jest [...] [...][em] się [znajd][...] obecnie.

### English Translation (`translation.md`)

> [Liquidation] of Bolshevik [forces] west of the [...] Mława line is in progress. We occupied [...]. Near Prza[snysz?] we took [...] prisoners and booty. [Disarming] of Bolshevik [remnants] in the [...] area is in progress; [...] prisoners, 20 guns, and [...] machine guns were taken. [The operation] in the north is nearing completion. The Bolshevik armies [suffered losses] of [...] thousand in [killed] and wounded. From [...] to the Dniester, local fighting and [skirmishes]. Report immediately whether Makh[rov] [departed] from Crimea and whether he was to [travel] to Poland directly or by a [roundabout] route, and where he is [located] at present.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 38391 (Sz. No. 38256/II, packed in 5-digit groups) to Lt. Michalski at the Polish Military Mission in Sevastopol reporting ongoing liquidation of Bolshevik forces west of the Mława line with prisoners, 20 guns, and machine guns captured and heavy Bolshevik casualties as northern operations conclude, and urgently asking whether General Makhrov has departed Crimea for Poland and by what route.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no38391`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no38391 --check`: `62/70` valued words exact (`88.6%`), `47` total holes (including `39` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no38391`: evaluated on Polish reading with English translation
- `targets/kodst1920no38391/control.py`: 5,000 random 10-digit keys (`z = 10.69`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.70`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Top-right corner has a diagonal tear/fold affecting lines 1-4 right margin: line 3 group 9 (03605) has '3605' shifted slightly up from '0'; line 4 group 9 (05781) has '81' shifted up and possibly reads '05731' or '05781' — read: as typed/inked on archival sheet; checked: image, decode.
- Line 4 group 8 (07217): last digit faint, could be '7' or '2' — read: as typed/inked on archival sheet; checked: image, decode.
- Line 5 group 6 (01989): fourth digit faint, could be '8' or '9' — read: as typed/inked on archival sheet; checked: image, decode.
- Line 5 group 7 (63448): first digit could be '6' or '8' — read: as typed/inked on archival sheet; checked: image, decode.
- Line 7 group 8 (00326): third digit faint, reads '3' (possibly '5') — read: as typed/inked on archival sheet; checked: image, decode.
- Line 9 group 3 (05201): digits 1 and 4 are faint/clipped at bottom — read: as typed/inked on archival sheet; checked: image, decode.
- Line 9 group 5 (13505): digits 1 and 4 are faint — read: as typed/inked on archival sheet; checked: image, decode.
- Line 10 group 9 (67987): fourth digit faint, reads '8' (possibly '2' or '3') — read: as typed/inked on archival sheet; checked: image, decode.
- Line 11 group 1 (13308): shifted slightly higher in left margin — read: as typed/inked on archival sheet; checked: image, decode.
- Line 12 group 2 (24317): third digit faint at top, reads '3' (possibly '5') — read: as typed/inked on archival sheet; checked: image, decode.
- Line 13 group 4 (4427?): last digit heavily overstruck (looks like '6'/'8'/'5') with handwritten '1' (or '7') above it — read: as typed/inked on archival sheet; checked: image, decode.
- Line 14 group 2 (60441): first and fourth digits are faint — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 47 bracketed or open hole(s) (39 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38256/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 38391`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `39` unvalued code units.
