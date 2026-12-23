# kodst1920no5343: Gen. Stanisław Haller (NDWP) to Capt. Myszkowski in Riga, 14 February 1920: 4-digit Kod St I radio-telegram Ew/6 No. 5343/II consenting to passage of Gen. Bułak-Bałachowicz's detachment and avoiding friction with Latvia and Estonia (CAW-WBH I.301.8.652/2 p. 12, catalogue 6792)

Status: read in part (`39 / 62 = 62.90%` exact cipher words deducting all open-code and Grade-C holes; `39 / 47 = 83.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.67` key-permutation and `z = 10.77` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 12 (Ew/6 No. 5343/II, disp. 5343/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=12
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-02-14`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3956): 0-9 -> 2695470381 (fit score 416.07, margin 213.90)
- **Measured length:** `97` four-digit groups (`94` distinct), `96` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> W odpowiedzi na nr 3[...] i nr [4]25. Naczdow zgadza się na przej[...] Bałachow[...] z oddziałem, [...] pod warunkiem [...]cia [go] na [...][...][im] [jako] oddział ukraiń[ski]. [...][ć] dokład[ne] wiadomości o [...][...] i skład[z]ie oddziału. [...][...]anie na tą sprawę Ło[t]wy i Estonji. Nieporozumieni[...] z temi państwami [...][...], w razie zgo[d]y Ba[.] nastąpią dalsze zarządzenia.

### English Translation (`translation.md`)

> In reply to No. 3[...] and No. [4]25. The Supreme Command agrees to the [transfer/passage] of Bałachow[icz] with his detachment, [however] on condition of [accepting] [it] on [...] [territory] [as] a Ukrainian detachment. [Send] exact information on the [strength] and composition of the detachment, [and on the attitude] toward this matter of Latvia and Estonia. Misunderstandings with those states [must be avoided]; in the event of Ba[łachowicz's] agreement, further instructions will follow.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit radio-telegram Ew/6 No. 5343/II (14 February 1920, signed Acting Chief of General Staff Gen. Stanisław Haller) to Capt. Tytus Myszkowski in Riga authorizing the transfer of Gen. Stanisław Bułak-Bałachowicz and his detachment from Estonia to the Polish front on condition of framing it as a Ukrainian unit, requesting exact troop strength and the views of Latvia and Estonia so as to avoid diplomatic friction.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no5343`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no5343 --check`: `39/47` valued words exact (`83.0%`), `23` total holes (including `15` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no5343`: evaluated on Polish reading with English translation
- `targets/kodst1920no5343/control.py`: 5,000 random 10-digit keys (`z = 10.67`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.77`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- 0316 (group 9, row 1 col 6): faint left arc on leading 'o' (normalized to 0), confirmed by crop p012_0316.jpg — read: as typed/inked on archival sheet; checked: image, decode.
- 8341 (group 35, row 3 col 8): last digit is an overtype of 'l' (1) and 'o' (0) (see crop p012_834x.jpg); recorded as 8341 but could be 8340 — read: as typed/inked on archival sheet; checked: image, decode.
- 4?68 (group 76, row 7 col 1): binder punch hole completely removes the 2nd digit (curved top visible, likely 2, 3, or 8; see crop p012_punch.jpg) — read: as typed/inked on archival sheet; checked: image, decode.
- Sheet carries marking '96 - 63' at bottom-left; transcribed total is 97 groups (3 preamble + 7x12 + 10 = 97) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 23 bracketed or open hole(s) (15 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/6 No. 5343/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/6 No. 5343/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `15` open-code spans.
