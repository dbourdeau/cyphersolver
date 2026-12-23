# kodst1920no34318: Ministry of Military Affairs (MSWojsk Od. IV Szt. 1668/A.O.) via Chief of General Staff Rozwadowski to Military Attaché in Helsinki, 5 August 1920: two-key Kod St I cipher telegram 34318 (Sz. No. 34318/II) on Finnish war-booty negotiations, 9,000 kg of pyroxylin, and transfer of 208,000 Finnish marks (CAW-WBH I.301.8.640/5 p. 101, catalogue 6507)

Status: read in part (`72 / 143 = 50.35%` exact cipher words deducting all open-code and Grade-C holes; `72 / 85 = 84.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.29` key-permutation and `z = 8.01` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 101 (Sz. No. 34318/II, disp. 34318)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=101
- **Sender & route:** Gen. Tadeusz Rozwadowski / MSWojsk Od. IV Szt. (Warsaw -> Helsinki, 1920-08-05)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (5876): 0-9 -> 5691403872 (fit score 151.18, margin 244.35), Part 2 (5555): 0-9 -> 8735021649 (fit score 81.66, margin 100.57)
- **Measured length:** `212` four-digit groups (`193` distinct), `210` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Proszę [...] z [...]ą ([...] av [...][n] gdzien Foerkrigsbyte, [...], Ba[...] [...] 14"), przed[...]e rokowania celem [...]cia [...]u [...]rinowe[go] 20 tysięcy [...]ów po [...] mar[...] za 1 [...], py[...]sylin [...] tysięcy kg po [...] mar. za [...] kg. Na materiał [...] [...] MSWojsk jest w [...]tka[ch] [...]skich lub kawaler[syjs] [ch] nie [...] [...] [...][ch] [ważnym] od [...] [...] [...] do [...] [...] [...] a [...] [...] [...] nj sił i może być w [...]ach [...][t] [...][ch] [ważnym] i około [...] [...] [...] kg. linj[...]. Proszę [...] [ować] [jak]ą drogą najlep[...] [...] go do Polsk[i]. [...] [...] rokowania ma [...] bez [...]ia do chwili [...] w [...]ej MSWojsk [...]e[niesie] [telegraficznie] że potrzebną [...][ę] (208 tysięcy marek [fi]nski[ch]) od MS[...] otrzymał, [...] [...] nastąpi w pierwszych dnia[ch] [...] [...].

### English Translation (`translation.md`)

> Please [...] with [...] ([...] Förkrigsbyte, [...], Ba[...] 14"), preliminary negotiations to purchase [...] 20 thousand [...] at [...] marks per 1 [...], py[rox]ylin [9] thousand kg at [...] marks per [1] kg. For [...] material the Ministry of Military Affairs is in [...] or caval[ry] [...] from [...] [5] to [1] [...] and [10] [...] and may be in [...] about [...] [1] kg. [...] Please [report] by [what] route it is best [to ship] it to Pol[and]. [...] negotiations are to [...] without [...] until the Ministry of Military Affairs [notifies] [by telegraph] that it has received the required [sum] (208 thousand [Fi]nnish marks) from the Ministry of [...], [...] will take place in the first days of [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I procurement dispatch 34318 (Sz. No. 34318/II, switching digit permutation at marker 5555) from MSWojsk Section IV through Chief of General Staff Rozwadowski to the Military Attaché in Helsinki instructing negotiations with the Finnish war-booty office (Förkrigsbyte) for 20,000 items and 9,000 kg of pyroxylin, specifying infantry/cavalry technical tolerances, inquiring on best shipping routes to Poland, and noting receipt of 208,000 Finnish marks.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no34318`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no34318 --check`: `72/85` valued words exact (`84.7%`), `71` total holes (including `58` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no34318`: evaluated on Polish reading with English translation
- `targets/kodst1920no34318/control.py`: 5,000 random 10-digit keys (`z = 7.29`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.01`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 2, group 7 (9571): typed as 'b9571' with a stray lowercase 'b' immediately preceding 9571 (omitted from numeric group) — read: as typed/inked on archival sheet; checked: image, decode.
- Line 5, between group 4 (2712) and group 5 (9522): typist accidentally duplicated '2712' and X'd it out ('xxxx' over '2712'); omitted from active transcription — read: as typed/inked on archival sheet; checked: image, decode.
- Line 9, between group 7 (1481) and group 8 (3035): typist accidentally duplicated '1481' and X'd it out ('xxxx' over '1481'); omitted from active transcription — read: as typed/inked on archival sheet; checked: image, decode.
- Line 11, group 4 (6024): second digit is a heavy overtype of lowercase 'o' (0) and '8' (looks like 'o' struck over '8' — darker lower oval — so transcribed as 6024, alt: 6824) — read: as typed/inked on archival sheet; checked: image, decode.
- Line 15, group 7 (3797): typed as '3797v' with a stray lowercase 'v' immediately following 3797 (omitted from numeric group) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 71 bracketed or open hole(s) (58 unvalued/Grade-C Kod St I code spans [...] and 13 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 34318/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 34318`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `58` unvalued code units.
