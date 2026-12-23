# kodst1920no10985: NDWP Division II to Capt. Myszkowski in Riga via Dźwińsk, 15 March 1920: two-part 4-digit Kod St I Hughes telegram Ew/9 No. 10985/II on front actions, Silesia, Romanian talks, Chicherin's note to Finland, and the Kapp-Lüttwitz Putsch in Germany (CAW-WBH I.301.8.652/2 pp. 119-120, catalogue 6837)

Status: read in part (`73 / 128 = 57.03%` exact cipher words deducting all open-code and Grade-C holes; `73 / 76 = 96.1%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.88` key-permutation and `z = 10.44` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 119-120 (Ew/9 No. 10985/II, disp. 10985/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=119
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-03-15`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3965): 0-9 -> 1965748302 (fit score 393.65, margin 215.28); Part 2 (switch 4444): 0-9 -> 7610925384 (fit score 273.61, margin 118.48)
- **Measured length:** `180` four-digit groups (`174` distinct), `178` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na cał front lokaln ataki nieprzyjaciela. Na odcinku Siłysk u[...]nia [...] linję [...]ającą [...] kolejow [...]enkow[...]. Na [...] [...] [...]y trwają. Komisja koalic[...] za[...]ła wojsk ze [...] [...]. Rząd polsk energicznie [...]ał, rozpocz[...] się [...]y z [...]ją rumuńską. Cz[...]rin [...]ł Finland [...] że wstrzyma kroki [...]e z warunkiem [...]cia rokow[...] pokojowy[ch]. Nori[...][...]. [...], 13 mar rząd w Niemczech został [...]ony. [...]cle[...] państwa został generalny [...]or [...]y z [...] [...] - [...]p. [...]em obrony [...]w[e]j i głównodowód[...][...][m] - [...] [...]e[...][...]z. Zebranie [...][...][...]je [...][...]. [...]ści [...][...]owali na [...][...] generalny.

### English Translation (`translation.md`)

> Along the entire front, local enemy attacks. In the [...] sector [...] railway line [...]. In [...] [fighting] continues. The Allied Commission [demanded withdrawal of] troops from [Silesia]; the Polish government energetically [protested]. [Talks] have begun with the Romanian [delegation]. Ch[iche]rin [notified] Finland that he will suspend [military] actions on condition of [opening] peace negotiations. [Null: Noricum]. [Berlin], 13 March: the government in Germany was [overthrown]. General [Director] [...] from [Königsberg] - [Kap]p became [Chancellor] of the state; [General] [Lu]e[ttwit]z became [Minister] of [National] Defense and Commander-in-Chief. The [National] Assembly was [dissolved]. [Social]ists [proclaimed] a general [strike].

## 3. Cryptanalytic & Historical Notes

Two-part Polish General Staff Kod St I 4-digit Hughes telegram Ew/9 No. 10985/II (15 March 1920, with internal key switch 4444 after Latin null 'Noricum') to Capt. Myszkowski in Riga via Dźwińsk summarizing local front fighting, an Allied commission dispute over Silesia, opening of Polish-Romanian talks, Soviet Commissar Georgy Chicherin's conditional truce offer to Finland, and the 13 March 1920 Kapp-Lüttwitz Putsch in Berlin and resulting general strike.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no10985`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no10985 --check`: `73/76` valued words exact (`96.1%`), `55` total holes (including `52` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no10985`: evaluated on Polish reading with English translation
- `targets/kodst1920no10985/control.py`: 5,000 random 10-digit keys (`z = 9.88`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.44`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Year '1920' in preamble 'z dnia 15 marca 1920' excluded from cipher groups — read: as typed/inked on archival sheet; checked: image, decode.
- Group 53 (row 5 col 12): '9206' — last digit smudged on p119 (looks like 5/6); resolved as '9206' from strip p120 — read: as typed/inked on archival sheet; checked: image, decode.
- Group 78 (row 8 col 1): '9585' — first two digits covered by punch hole/smudge on p119; recovered as '9585' from strip p120 — read: as typed/inked on archival sheet; checked: image, decode.
- Group 148 (row 13 col 11): '0672' — leading 'o' clipped like 'c' on p119; confirmed '0672' on strip p120 — read: as typed/inked on archival sheet; checked: image, decode.
- Group 153 (row 14 col 4): '4612' has a stray trailing typewriter 'b' on p119; absent on strip p120 — read: as typed/inked on archival sheet; checked: image, decode.
- Group 170 (row 15 col 9): '3199' crosses paper crease on p119; confirmed '3199' on strip p120 — read: as typed/inked on archival sheet; checked: image, decode.
- Group 174 (row 16 col 1): '3921' — middle two digits punched out by hole on p119; recovered as '3921' from strip p120 — read: as typed/inked on archival sheet; checked: image, decode.
- Contains internal 4-of-a-kind switch marker '4444' at group 99 (row 9 col 10), preserved per rules — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 55 bracketed or open hole(s) (52 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/9 No. 10985/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/9 No. 10985/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `52` open-code spans.
