# kodst1920no59696: Gen. Kuliński (NDWP) to Col. Matuszewski in Riga, 30 December 1920: 5-digit-packed Kod St I cipher telegram 59696 (Sz. No. 58969/II) on Ministry of Military Affairs review of delegates' stance and Habicht's role as POW and anti-epidemic expert (CAW-WBH I.301.8.640/2 p. 49, catalogue 6413)

Status: read in part (`39 / 74 = 52.70%` exact cipher words deducting all open-code and Grade-C holes; `39 / 44 = 88.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.04` key-permutation and `z = 9.75` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 49 (Sz. No. 58969/II, disp. 59696)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=49
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-30`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69422): 0-9 -> 9870613542 (fit score 457.89, margin 257.43)
- **Measured length:** `96` five-digit groups (`96` distinct), `118` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na raport nr 8. Sprawę stanowiska delegatów [...]ono przez MSWojsk. [...] [...]o [...] wysłało [...] [...] depesz[ę] następującą: "Habicht [...] [...] ekspert [...] [...] w [...] [...] jeńców [...] Naczdow, oraz w sprawie zwalczania [...]ji." [...]ę [...]je[t] stan [...]a [...] [...]wia [...] spraw [...][ch] - [...] [...] [...]kow[...]ie. Po otrzymaniu odpowiedzi w tych sprawa[ch], [...] również w [...] [...] [...]t[em]ej - [...] będzie zakomunikowany natychmiast.

### English Translation (`translation.md`)

> In reply to report No. 8. The question of the delegates' stance was [examined] by the Ministry of Military Affairs. [...] sent [...] the following telegram: "Habicht [acts] [as] an expert [...] on [matters of] prisoners of war [of the] Supreme Command, as well as on combating [epidemics]." [...] the state of [...] affairs [...]. Upon receipt of a reply on these [matters], [...] will also be communicated immediately.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 59696 (Sz. No. 58969/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) to Col. Ignacy Matuszewski at Polmission Riga replying to Report No. 8 on the Ministry of Military Affairs review of the peace delegates' position, quoting a dispatch designating Dr. Ernest Habicht as POW and anti-epidemic expert, and promising immediate notice once replies arrive.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no59696`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no59696 --check`: `39/44` valued words exact (`88.6%`), `35` total holes (including `30` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no59696`: evaluated on Polish reading with English translation
- `targets/kodst1920no59696/control.py`: 5,000 random 10-digit keys (`z = 9.04`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.75`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- R3c2 (index 14, 83666): blotted/cancelled extra 6th character typed right after '83666' (appears to be struck-out 'x'/'6' smudge); kept 5-digit group 83666 — read: as typed/inked on archival sheet; checked: image, decode.
- R3c3 (index 15, 90843): 5th digit overtyped ('3' vs '7' / '8') — read: as typed/inked on archival sheet; checked: image, decode.
- R8c4 (index 61, 50502): 1st digit overtyped ('5' over '6') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 35 bracketed or open hole(s) (30 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 58969/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 58969/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `30` open-code spans.
