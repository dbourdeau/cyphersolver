# kodst1920no24838: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 15 June 1920: two-key Kod St I cipher telegram 24838 (Sz. No. 24661/II) on transit of ~10,000 troops of Gen. Bredow's corps across Romania to Gen. Wrangel's ships for Crimea (CAW-WBH I.301.8.640/4 p. 8, catalogue 7007)

Status: read in part (`59 / 99 = 59.6%` exact cipher words deducting all open-code and Grade-C holes; `59 / 73 = 80.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.71` key-permutation and `z = 9.17` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 8 (Sz. No. 24661/II, disp. 24838)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=8
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-06-15)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 5645): 0-9 -> 7180395264 (fit score 192.35, margin 214.53), Part 2 (switch 4444): 0-9 -> 9540712683 (fit score 107.00, margin 109.07)
- **Measured length:** `163` four-digit groups (`156` distinct), `161` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Naczdow [...]ie [jak] najszybcie[j] wysłać korpus Bredowa do Wrangla, w celu [...] [...]enia je[go] akcjji zaczepne[j]. Należy [...][ć] zgodę Rumunji na transport około [...] tysięcy Bredowców przez Rumun[j]ę i [piln]ą pomoc w za[...]owaniu i opie[...] [...]itarn[ej] w [czas]ie transportu. Korzyst[...][m] był[oby] [...] współdziałanie Rumunj[...] w tym [...]. [dur] [...]ia. [...]e [...]twienie w związku z [posel][...]em konieczne. Odpowiedź czy Rumunj[...] [...]ła [...] [...] a [...]ej 2 pociągi Bredowców [...]owo do [...]u. Dalszy transport u[...] [...] [...] Wrangel[...]mi okręt[ami] na Krym.

### English Translation (`translation.md`)

> The Supreme Command [wishes] [as] quickly as possible to send General Bredow's corps to Wrangel, in order to [...] [support] his offensive action. Romania's consent must be [obtain]ed for the transport of about [10] thousand of Bredow's men across Romania, along with [urgent] assistance in provisioning and [san]itary care during the transport. [...] cooperation of Romania in this [...] would be advantageous. [...] [...] settlement in liaison with the [legation] is essential. Reply whether Romania [...] 1 or [...] 2 trains of Bredow's men [...] to the [port]. Further transport [...] by Wrangel's ships to Crimea.

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 24838 (Sz. No. 24661/II, switching digit permutation at marker 4444) to the Polish Military Attaché in Bucharest stating Supreme Command's wish to send General Bredow's corps (~10,000 men) to General Wrangel as soon as possible, instructing him to obtain Romania's consent for transit and sanitary care across Romania, and inquiring whether Romania will allow trains of Bredow's men to port for onward transfer by Wrangel's ships to Crimea.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no24838`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no24838 --check`: `59/73` valued words exact (`80.8%`), `40` total holes (including `26` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no24838`: evaluated on Polish reading with English translation
- `targets/kodst1920no24838/control.py`: 5,000 random 10-digit keys (`z = 8.71`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.17`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None in the active 4-digit cipher body; lowercase typewriter `o` and `l` for `0` and `1` were verified on high-resolution zoomed crops and normalized cleanly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 40 bracketed or open hole(s) (26 unvalued/Grade-C Kod St I code spans [...] and 14 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 24661/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 24838`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `26` unvalued code units.
