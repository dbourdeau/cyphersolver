# kodst1920no29454: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 17 July 1920: Kod St I cipher telegram 29454 (Sz. No. 29470/II) on countering unfavourable reports and stating Bolshevik troop strength in thousands of bayonets (CAW-WBH I.301.8.640/5 p. 19, catalogue 6469)

Status: read in part (`26 / 46 = 56.52%` exact cipher words deducting all open-code and Grade-C holes; `26 / 28 = 92.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.61` key-permutation and `z = 7.05` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 19 (Sz. No. 29470/II, disp. 29454)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=19
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Bucharest, 1920-07-17)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (5629): 0-9 -> 0732654189 (fit score 124.09, margin 119.75)
- **Measured length:** `66` four-digit groups (`61` distinct), `65` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...] [...] [...] nr 15 [...] z [...] / [...]. Należy w [...] sił i wojsk bolszewickich na front [...]enetować w [...] i [...] [...] z [...]ami [...]odanmi niekorzystn[e] wiadomości, [...]ając sił[y] wojsk bolszewickich na [...] 0 tysięcy do [...] tysięcy [...] [...]etów.

### English Translation (`translation.md`)

> In reply to [your] [cipher] no. 15[...] of [12]/[...]. Regarding [...] of Bolshevik forces and troops at the front, one must [...] with [authorit]ative [...] unfavourable news, [...]ing the strength of Bolshevik troops at [...]0 thousand to [...] thousand [bayon]ets.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 29454 (Sz. No. 29470/II) to the Military Attaché in Bucharest replying to cipher no. 15[...] of [12] July, instructing him to counter unfavourable reports with authoritative figures and state Bolshevik troop strength on the front in thousands of bayonets.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no29454`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no29454 --check`: `26/28` valued words exact (`92.9%`), `20` total holes (including `18` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no29454`: evaluated on Polish reading with English translation
- `targets/kodst1920no29454/control.py`: 5,000 random 10-digit keys (`z = 6.61`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.05`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None in the active 4-digit cipher body; lowercase typewriter `o` and `l` for `0` and `1` were verified on high-resolution zoomed crops and normalized cleanly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 20 bracketed or open hole(s) (18 unvalued/Grade-C Kod St I code spans [...] and 2 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 29470/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 29454`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `18` unvalued code units.
