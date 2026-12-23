# kodst1920no56015: Gen. Rozwadowski (NDWP) to Col. Matuszewski in Riga, 10 December 1920: 5-digit-packed Kod St I cipher telegram 56015 (Sz. No. 57311/II) relaying a 4th Army report on a local protest handed to a Bolshevik liaison officer against Soviet occupation (CAW-WBH I.301.8.640/2 p. 61, catalogue 6422)

Status: read in part (`41 / 84 = 48.81%` exact cipher words deducting all open-code and Grade-C holes; `41 / 46 = 89.1%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.21` key-permutation and `z = 6.72` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 61 (Sz. No. 57311/II, disp. 56015)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=61
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-10`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69422): 0-9 -> 7613082954 (fit score 402.73, margin 223.20)
- **Measured length:** `85` five-digit groups (`85` distinct), `105` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] się do wiadomości [...]ę [...]u prasowiego oddziału 2 dow [...] armj nr [...] [...] [...] 2 z dnia [...] [...]a: "[...] [...]a [...]u [...]iego [...]a na [...]e oficera łącznikowe[go] bolszewickiego [...] [...] [...] wojsk polsk[ch] protest [...] zajęciu [...]u [...][...] przez wojsk sowiec[...]. W [...] [...] [...]ia[ne] jest [...] [...] [...]ona [...] do [...]a [...] i do zbrojnego [...]u i że [...] [...] zostanie [...]y [...][m] [...][m]."

### English Translation (`translation.md`)

> [Communicated] for information is an [extract] of the press [bulletin] of Division II of [4th] Army HQ No. [...][/]2 of [...] [instant]: "The [population] of [...] [district] [handed] to the Bolshevik liaison officer [upon the withdrawal of] Polish troops a protest [against] the occupation of [...] [district] by Soviet troops. In [the protest] it is [stated] [that] the [population] is [determined] [...] even to armed [resistance] and that [...]."

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 56015 (Sz. No. 57311/II, signed Lt. Gen. Tadeusz Rozwadowski, packed in 5-digit groups) to Col. Matuszewski in Riga transmitting a 4th Army Second Section press report quoting a formal protest delivered by local inhabitants to a Bolshevik liaison officer against Soviet occupation of their district and warning of armed resistance.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no56015`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no56015 --check`: `41/46` valued words exact (`89.1%`), `43` total holes (including `38` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no56015`: evaluated on Polish reading with English translation
- `targets/kodst1920no56015/control.py`: 5,000 random 10-digit keys (`z = 6.21`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.72`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Row 1 col 5 (33673): faint stray 'x' typed immediately after '3' in the inter-group space; excluded — read: as typed/inked on archival sheet; checked: image, decode.
- Row 2 col 2 (35626): faint stray 'c' typed immediately after '6' in the inter-group space; excluded — read: as typed/inked on archival sheet; checked: image, decode.
- Row 5 col 10 (01418): digit '1' in position 2 is lightly struck/worn at top, bottom serif clear — read: as typed/inked on archival sheet; checked: image, decode.
- Row 6 col 10 (30249): digit '0' (typewriter 'o') is broken/open on the right side resembling 'c' — read: as typed/inked on archival sheet; checked: image, decode.
- Margin note '85-69' matches total count of 85 groups — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 43 bracketed or open hole(s) (38 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 57311/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 57311/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `38` open-code spans.
