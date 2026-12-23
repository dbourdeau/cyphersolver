# kodst1920no32680: Polish General Staff (NDWP Division II) to Lt. Michalski at Polish Military Mission in Sevastopol, 30 July 1920: two-key Kod St I cipher telegram 32680 (Sz. No. 32571/II) detailing Soviet armies operating on the Polish front and Polish treatment of interned Bredow troops (CAW-WBH I.301.8.640/5 p. 84, catalogue 6499)

Status: read in part (`52 / 92 = 56.52%` exact cipher words deducting all open-code and Grade-C holes; `52 / 65 = 80.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.35` key-permutation and `z = 5.57` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 84 (Sz. No. 32571/II, disp. 32680)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=84
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Sevastopol, 1920-07-30)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (3098): 0-9 -> 1308295476 (fit score 217.41, margin 227.95), Part 2 (2222): 0-9 -> 9102548763 (fit score 75.85, margin 67.13)
- **Measured length:** `149` four-digit groups (`140` distinct), `147` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na depeszę nr [...] [...]. Na front polsk[im] oper[ują] armje [...], 15, 3, [...], grupa [pole] [ka], [...], [...] konna i 14 w skład[z]ie [...]ny[m] [...] dywizji i [...]-go brygad [...]ych piechot[y] w sile 15[...] bagnetów i około [...] tysięcy szabel jazdy dywizyjne[j], oraz 8 dywizji i [...] [...]gad [...]ych [...] z [...]y w si[le] 20 tysięcy [...] [...]l. Lea. Stosunek [...] do internowany[ch] Bredowców mimo [...]ów z ich strony w [czas]ie [...]ania korpusu B [...] do Polsk[i] był [...] [...]ny. [Piln]e [...] i [...]wać [jako] [...]e.

### English Translation (`translation.md`)

> In reply to telegram no. [10][...]. Operating on the Pol[ish] front are the [4th], 15th, 3rd, [16th] Armies, the [Polesie] Group, and the [12th], [1st] Cavalry, and 14th Armies, comprising [...] divisions and [12] [...] infantry brigades at a strength of 15[...] bayonets and about [...] thousand sabres of divisional cavalry, plus 8 divisions and [...] brigades [...] at a strength of 20 thousand [sabre]s. [Check: Lea.] The attitude [...] toward the interned Bredov troops, despite [...] on their part [at the time] of the [...]ing of B[.]'s corps into Pol[and], was [...]. [Urgent] [...] and [...] [as] [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I intelligence and diplomatic dispatch 32680 (Sz. No. 32571/II, switching digit permutation at marker 2222 after Part 1 check word Lea) to Lt. Michalski in Sevastopol listing the Soviet armies on the Polish front (4th, 15th, 3rd, 16th, Mozyr/Polesie Group, 12th, 1st Cavalry, and 14th Armies, with infantry bayonet and cavalry sabre totals) and explaining Poland's attitude toward General Bredow's interned Russian corps.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no32680`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no32680 --check`: `52/65` valued words exact (`80.0%`), `40` total holes (including `27` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no32680`: evaluated on Polish reading with English translation
- `targets/kodst1920no32680/control.py`: 5,000 random 10-digit keys (`z = 5.35`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.57`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Declared count note '145-87' in pencil at bottom differs from actual 149 typed groups (line 1 has 6 groups, lines 2-14 have 11 groups each = 6 + 13*11 = 149) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 40 bracketed or open hole(s) (27 unvalued/Grade-C Kod St I code spans [...] and 13 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 32571/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 32680`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `27` unvalued code units.
