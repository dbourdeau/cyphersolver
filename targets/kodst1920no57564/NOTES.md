# kodst1920no57564: Gen. Kuliński (NDWP) to Col. Matuszewski in Riga, 11 December 1920: two-part 5-digit-packed Kod St I cipher telegram 57564 (Sz. No. 57323/II) on Bolshevik neutral-zone incursion pursuing Bałachowicz and Voldemaras's Geneva demand to cancel the Wilno plebiscite (CAW-WBH I.301.8.640/2 p. 60, catalogue 6421)

Status: read in part (`106 / 180 = 58.89%` exact cipher words deducting all open-code and Grade-C holes; `106 / 114 = 93.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.09` key-permutation and `z = 10.90` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 60 (Sz. No. 57323/II, disp. 57564)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=60
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-11`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69748): 0-9 -> 0316745928 (fit score 664.81, margin 360.18); Part 2 (switch 77777): 0-9 -> 5130769824 (fit score 399.84, margin 212.71)
- **Measured length:** `211` five-digit groups (`211` distinct), `261` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Bolszewicy w [...]u za oddział[...] Bałachowi[...] w[...]yli dnia [...] [...] do strefy neutralne[j], [...]jąc do [...]. [...]o[...]. Po [...] [...]ek oddziałów Ba[...][...]cza na naszą granic[ę] [...]wą bolszewicy [...] na linj[...]e. [...] grudnia [...] granicę w rejonie [...]nkow[...] oddział [...]i w sile 30 oficerów i [...] żołnierzy i został rozbrojo[ny]. Dnia 8 [...] bolszewick[...]y jedny[m] [...]em piechot, jedny[m] [...]em kawaleri i 1 [...]em pancerny[m] zajęli [...][...]kow[...] i [...] że ma zamiar [...] [...]c[...]i w Remeji. Dowództwo 2 armj wysłało protest do Mińsk [...], [...]municatio [...]. Na przedpol 3 armj sowiec. W pasie neutralny[m] bolszewicy z[...] [...] komitety [...]e przy który[ch] [...][...] się [...]zy [...]ci [...] [...] [...] [...]om. [...]stin [...] [...] w Genewie Wal[...] [...] [...]ł żądanie odwołania Char[...]y i [...]enia plebiscytu Wiln [...], [...][...]c w[...][...]iem wojsk bolszewickich na teren plebiscytow. [...]nie [...]ono. Raport nr [...][...].

### English Translation (`translation.md`)

> The Bolsheviks, in [pursuit] of Bałachowi[cz's] detachments, [entered] the neutral zone on [...] [December], [reaching] the locality of [...]. After the [crossing] of remnants of Ba[łachowi]cz's detachments onto our border, the Bolsheviks [halted] on the line [...]. On [...] December an [anti-Bolshevik] detachment of 30 officers and [...] soldiers [crossed] the border in the [Niesie]nkow[icze] area and was disarmed. On 8 [December] the Bolsheviks, with one infantry [regiment/battalion], one cavalry [regiment] and 1 armored [train], occupied [Sa][win]kow[...] and [...] in Remeja. The 2nd Army Command sent a protest to Minsk. [Null: communicatio]. In the forefield of the Soviet 3rd Army, in the neutral strip, the Bolsheviks [organized] [revolutionary] committees [...]. [...] in Geneva, Wal[demaras] [submitted] a demand to recall Char[dign]y and [abandon] the Wilno plebiscite, [threatening] the [entry] of Bolshevik troops into the plebiscite territory. The [declaration] was [rejected]. Report No. [6][...].

## 3. Cryptanalytic & Historical Notes

Two-part Polish General Staff Kod St I dispatch 57564 (Sz. No. 57323/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups with internal key switch 77777; Part 1 shares digit permutation 0316745928 with cat 6414 Part 2) to Col. Matuszewski in Riga reporting Bolshevik incursions into the neutral zone in pursuit of Gen. Bułak-Bałachowicz's troops, disarmament of a 30-officer detachment, a 2nd Army protest to Minsk, and Lithuanian representative Augustinas Voldemaras's demand in Geneva to recall Col. Pierre Chardigny and cancel the League of Nations Wilno plebiscite under threat of Soviet entry into the plebiscite zone.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no57564`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no57564 --check`: `106/114` valued words exact (`93.0%`), `74` total holes (including `66` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no57564`: evaluated on Polish reading with English translation
- `targets/kodst1920no57564/control.py`: 5,000 random 10-digit keys (`z = 10.09`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.90`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Row 19 col 6 (64390): faint stray/ghosted 'n' typed after the trailing '0' in the inter-group space; excluded — read: as typed/inked on archival sheet; checked: image, decode.
- Margin note '211-138' matches total count of 211 groups — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 74 bracketed or open hole(s) (66 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 57323/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 57323/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `66` open-code spans.
