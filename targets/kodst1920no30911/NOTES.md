# kodst1920no30911: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 22 July 1920: two-key Kod St I cipher telegram 30911 (Sz. No. 31161/II) on defending Galicia, Bolshevik bayonet strength, and Kotovsky's brigade from Odessa forming a division against Romania (CAW-WBH I.301.8.640/5 p. 40, catalogue 6475)

Status: read in part (`45 / 68 = 66.18%` exact cipher words deducting all open-code and Grade-C holes; `45 / 51 = 88.2%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.03` key-permutation and `z = 9.24` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 40 (Sz. No. 31161/II, disp. 30911)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=40
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Bucharest, 1920-07-22)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (5692): 0-9 -> 9248316750 (fit score 83.47, margin 89.75), Part 2 (3333): 0-9 -> 0823467519 (fit score 87.60, margin 83.29)
- **Measured length:** `101` four-digit groups (`97` distinct), `99` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...]. nr 15 [...] z dnia [...] lipca należy wiadomości o Galicja [...] [...]e de[...] [ować], zaznaczając że będzie za[...] [...]n[ie] broniona. Sił[y] wojsk bolszewickich podawać na [...] [...] do [...] tysięcy bagnetów. nmus. Bolszewicy [...]ka brygada Kotowski [...]a [...][ki] z Odesy [...]e z Serbow, Rumunów i [...]ów i ma ode[j]ść do [...]ia celem [form]owania dywizji przeciw Rumunom.

### English Translation (`translation.md`)

> In reply to [your] no. 15[46] of [...] July, reports regarding Galicia must be de[nied], emphasizing that it will be [...] defended. State the strength of Bolshevik troops at [...] to [...] thousand bayonets. [Check: nmus.] The Bolshevik [...] Kotovsky brigade [...] from Odessa [...] of Serbs, Romanians, and [...]s is to depart for [...] in order to [form] a division against the Romanians.

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 30911 (Sz. No. 31161/II, switching digit permutation at marker 3333 after Part 1 check word) to the Polish Military Attaché in Bucharest ordering denials of reports on Galicia (emphasizing it will be defended), specifying Bolshevik bayonet strength to cite, and warning that Grigory Kotovsky's Bolshevik brigade from Odessa—recruiting Serbs, Romanians, and others—is moving to form a division directed against Romania.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no30911`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no30911 --check`: `45/51` valued words exact (`88.2%`), `23` total holes (including `17` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no30911`: evaluated on Polish reading with English translation
- `targets/kodst1920no30911/control.py`: 5,000 random 10-digit keys (`z = 9.03`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.24`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 4, group 7 (9587): faint vertical mark/smudge (resembling a pale 'v') immediately before '9'; digits themselves are clear — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 23 bracketed or open hole(s) (17 unvalued/Grade-C Kod St I code spans [...] and 6 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 31161/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 30911`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `17` unvalued code units.
