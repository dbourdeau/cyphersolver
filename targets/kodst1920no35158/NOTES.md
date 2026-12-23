# kodst1920no35158: Polish General Staff (NDWP Division II) to Military Attaché in Budapest, 11 August 1920: Kod St I cipher telegram 35158 (Sz. No. 35292) on arrival of a Hungarian aid delegation in Warsaw and German press reports of a Franco-Hungarian military convention against the Soviets (CAW-WBH I.301.8.640/5 p. 121, catalogue 6514)

Status: read in part (`49 / 86 = 56.98%` exact cipher words deducting all open-code and Grade-C holes; `49 / 60 = 81.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 12.04` key-permutation and `z = 12.60` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 121 (Sz. No. 35292/II, disp. 35158)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=121
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Budapest, 1920-08-11)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (5576): 0-9 -> 0237458196 (fit score 211.01, margin 271.12)
- **Measured length:** `128` four-digit groups (`121` distinct), `127` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Do Warszaw[y] [...] [przybył]a delegacja [...]u węgierski[ego] z [...] [...]wieniem i zapewnieniem gotowości [...]e pomocy dla Polsk[i]. Idzie o [...] tysięcy ludzi. Ze [...] [...] [...] co do tego, [...]ając [...]ę [...] prasy węgierski[ej]. Dzienniki niemieckie donoszą o [...][ch] w Budapeszt [...] w sprawie konwencji wojskow[ej] i węgiersko-francuskiej. [...] [...][ują] się [...] [...]ić 14[...] armję do walki z sowiec[ami] za [co] miałyby [...] korzystn[e] [...]anie granic ze strony Rumunji i [...] [...], śledzić i [...] [...] [...].

### English Translation (`translation.md`)

> A Hungarian [...] delegation [has arriv]ed in Warsaw with [...] and assurances of readiness [...] to aid Pol[and]. It concerns [...] thousand men. [...] regarding this, [...]ing the [...] of the Hungarian press. German newspapers report [...] in Budapest concerning a Franco-Hungarian military convention. [...] to field an army of 14[...] to fight the Soviet[s], in return for [which] they would receive [...] favourable border [...] on the part of Romania and [...]; monitor and [report by telegraph].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 35158 (Sz. No. 35292) to the Polish Military Attaché in Budapest (Akademia utca 9) reporting the arrival in Warsaw of a Hungarian delegation expressing readiness to provide thousands of men in aid to Poland, noting German press reports of Budapest talks on a Franco-Hungarian military convention to field an army against the Soviets in exchange for favourable border adjustments from Romania and neighbours, and ordering close monitoring and telegraphic reporting.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no35158`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no35158 --check`: `49/60` valued words exact (`81.7%`), `37` total holes (including `26` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no35158`: evaluated on Polish reading with English translation
- `targets/kodst1920no35158/control.py`: 5,000 random 10-digit keys (`z = 12.04`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 12.60`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 8 group 6 (pos 78): '9310' has overtyped last digit ('0' over '8' or '0' shifted); transcribed as '9310' matching repeated '9310' on lines 2 and 6 — read: as typed/inked on archival sheet; checked: image, decode.
- line 9 group 2 (pos 85): '7349' has overtyped 3rd digit ('4' over '2' or '2' over '4'); transcribed as '7349' — read: as typed/inked on archival sheet; checked: image, decode.
- line 11 group 8 (pos 112): '7359' has overtyped 2nd digit ('3' over '1' or '1' over '3'); transcribed as '7359' — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 37 bracketed or open hole(s) (26 unvalued/Grade-C Kod St I code spans [...] and 11 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 35292/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 35158`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `26` unvalued code units.
