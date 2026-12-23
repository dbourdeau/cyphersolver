# kodst1920no58447: Gen. Kuliński (NDWP) to Col. Matuszewski in Riga, 23 December 1920: 5-digit-packed Kod St I cipher telegram 58447 (Sz. No. 58943/II) relaying Frankowski's intelligence from the French military attaché on Soviet cavalry at Pskov, German purchases, and the Lithuanian question (CAW-WBH I.301.8.640/2 p. 51, catalogue 6415)

Status: read in part (`47 / 74 = 63.51%` exact cipher words deducting all open-code and Grade-C holes; `47 / 50 = 94.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.26` key-permutation and `z = 8.35` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 51 (Sz. No. 58943/II, disp. 58447)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=51
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-23`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69748): 0-9 -> 6320894517 (fit score 469.14, margin 260.65)
- **Measured length:** `90` five-digit groups (`90` distinct), `111` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] się do wiadomości tekst depeszy ze [...]u podan[...] przez [...] [...]: "Fr[an]kowski nr [...]8[...]t z [...] grudnia. Francusk[...] attaché wojskow[y] zakomunik[...] [...] [...] [...]ą wiadomość: w Psków - 3 dywizje kawalerji, 8 [...], w [...]e 1 dywizja jazdy. Wojsk naj[...]. Bolszewicy [...] kupują w Niemcze[ch] [...] i nie[...]ą drogą [...]ją do Rosj [...]. Możliwe [...]o[...]ni bolszewickie w związku z [...]ją litewską."

### English Translation (`translation.md`)

> [Communicated] for information is the text of a telegram from [...] transmitted by [our] [representative]: "Fr[an]kowski No. [29]8[/]t of [...] December. The French military attaché communicated [...] the [following] intelligence: in Pskov - 3 cavalry divisions, 8 [...], in [...] 1 cavalry division. Troops of the [best quality]. The Bolsheviks are [secretly] buying [arms/materiel] in Germany and shipping it by [illegal/indirect] route to Russia. A Bolshevik [move/action] is possible in connection with the Lithuanian [question]."

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 58447 (Sz. No. 58943/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) to Col. Matuszewski in Riga forwarding a December report from diplomat Feliks Frankowski quoting the French military attaché on three Soviet cavalry divisions at Pskov, clandestine Bolshevik procurement in Germany shipped into Russia, and a possible Soviet move tied to the Lithuanian question.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no58447`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no58447 --check`: `47/50` valued words exact (`94.0%`), `27` total holes (including `24` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no58447`: evaluated on Polish reading with English translation
- `targets/kodst1920no58447/control.py`: 5,000 random 10-digit keys (`z = 8.26`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.35`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- R3c4 (index 16, 41460): 2nd digit has slight lower-right hook (J-shaped serif of '1' or damaged type) — read: as typed/inked on archival sheet; checked: image, decode.
- R4c5 (index 27, 78421): 1st digit very faint/clipped; only top-left corner and upper-right stroke of '7' visible (could be '1' or '7') — read: as typed/inked on archival sheet; checked: image, decode.
- R5c1 (index 33, 51406): 4th digit is a partial lowercase 'o' missing its upper arch (transcribed as '0') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 27 bracketed or open hole(s) (24 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 58943/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 58943/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `24` open-code spans.
