# kodst1920no26211: Polish General Staff (NDWP Division II) to Military Attaché in Riga, 22 June 1920: Kod St I cipher telegram 26211 on investigating Latvian brigade deployments, troop transfers to the Polish front, and reports of Budyonny's cavalry march (CAW-WBH I.301.8.640/4 p. 40, catalogue 7023)

Status: read in part (`42 / 71 = 59.15%` exact cipher words deducting all open-code and Grade-C holes; `42 / 52 = 80.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.27` key-permutation and `z = 8.77` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 40 (Sz. No. 26211/II, disp. 26211)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=40
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-06-22)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 6138): 0-9 -> 9142605783 (fit score 227.54, margin 244.36)
- **Measured length:** `121` four-digit groups (`111` distinct), `120` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Zbadać przebieg [lu][...][an]ia odbywające[go] się obecnie, [znajd]ujące się [...] łotewsk[ie] 2-go [...] przez ba[...]r [...] brygadę [...] skład i [liczebność] 2-go [...] i [...] przerzuc[en][ia] [...]ych jej pułków oraz wiadomość o przerzuceniu na front polsk[i] 2 brygad [...]-go [...] i dwu [...]ów kolejowych. Źródła estonskie i polskie podają wymarsz z [...]a [...]sza[...] [...] Bud[ion]nego na front polsk[i]. Sprawdzić [...] [...] i [...] te[j] jazdy.

### English Translation (`translation.md`)

> Investigate the course of the [...] currently taking place, the Latvian [...] of the 2nd [...] located [...], brigade [...], the composition and [strength] of the 2nd [...] and [...] the transfer of its [...] regiments, as well as the report of transferring to the Polish front 2 brigades of the [...]-th [...] and two railway [battalion]s. Estonian and Polish sources report the march out from [...] of Bud[yon]ny's [forces] toward the Polish front. Verify the [...], [...], and [direction] of this cavalry.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I intelligence order 26211 to the Military Attaché in Riga requesting investigation of ongoing recruiting/mobilization, the location, composition, and strength of 2nd regiment/brigade units, reports of transferring two brigades and two railway battalions to the Polish front, and Estonian and Polish reports of Budyonny's cavalry marching toward the Polish front.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no26211`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no26211 --check`: `42/52` valued words exact (`80.8%`), `29` total holes (including `19` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no26211`: evaluated on Polish reading with English translation
- `targets/kodst1920no26211/control.py`: 5,000 random 10-digit keys (`z = 8.27`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.77`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 7 group 1: 1492 vs 1422 (3rd digit overtyped: heavy 9 over 2 or 2 over 9) — read: as typed/inked on archival sheet; checked: image, decode.
- line 13 group 3: 4011 vs 4311 vs 4301 vs 4001 (heavily overtyped/smudged 2nd and 3rd digits: faint lowercase 'o' or '3' followed by '0' and '1' overtyped) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 29 bracketed or open hole(s) (19 unvalued/Grade-C Kod St I code spans [...] and 10 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 26211/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 26211`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `19` unvalued code units.
