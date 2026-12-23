# kodst1920no23572: Polish General Staff (NDWP Division II) to Military Attaché in Helsingfors, 8 June 1920: 4-digit Kod St I cipher telegram 23572 (Sz. No. 23932/II) on verifying and countering the proposed appointment of a Germanophile Finnish Military Attaché to Warsaw (CAW-WBH I.301.8.640/3 p. 112, catalogue 6436)

Status: read in part (`34 / 53 = 64.15%` exact cipher words deducting all open-code and Grade-C holes; `34 / 44 = 77.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.55` key-permutation and `z = 11.45` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 112 (Sz. No. 23932/II, disp. 23572)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=112
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Helsinki, 1920-06-08)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted directly in 4-digit rzymdwa groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 5843): 0-9 -> 5468097123 (fit score 147.93, margin 147.37)
- **Measured length:** `79` four-digit groups (`75` distinct), `78` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Naczdow otrzymał wiadomość od attaché ze [...]u że na życz[enie] [...]a Finland[.] ma zosta[ć] [...]any attaché wojskow[m] w Warszaw pułkownika H[...] [...]. Ma [jon] być [...]y[m] ger[m]no[...]em. Wiadomości te należy sprawdzić i [zawiadomi]ć [poselstwo], by mogło w razie sprawdzenia się tych wiadomości przeciwdziała[ć] je[go] [...] [...]ytywie.

### English Translation (`translation.md`)

> The Supreme Command has received word from the attaché in [Stockholm] that at the wish of [...] of Finland, Colonel Ah[...] [...] is to be [appoint]ed Military Attaché in Warsaw. He is said to be an [avowed] Germano[phile]. Verify this information and [notify] the [legation] so that, should this information prove true, it may counter his [appointment/candida]cy.

## 3. Cryptanalytic & Historical Notes

Polish General Staff 4-digit Kod St I dispatch 23572 (Sz. No. 23932/II) to the Polish Military Attaché in Helsingfors (Helsinki) relaying intelligence from the attaché in Stockholm that Finland intends to appoint a Colonel Ah[...] — reported to be a committed Germanophile — as Finnish Military Attaché in Warsaw, and instructing him to verify the report and notify the Polish legation so it can counter the initiative if confirmed.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no23572`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no23572 --check`: `34/44` valued words exact (`77.3%`), `19` total holes (including `9` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no23572`: evaluated on Polish reading with English translation
- `targets/kodst1920no23572/control.py`: 5,000 random 10-digit keys (`z = 10.55`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.45`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 2 last group 3747 has a vertical dark smudge at the right edge; zoom confirms '3747' — read: as typed/inked on archival sheet; checked: image, decode.
- Handwritten pencil note reads '78-47', whereas visual count including the leading group is 79 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 19 bracketed or open hole(s) (9 unvalued/Grade-C Kod St I code spans [...] and 10 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 23932/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 23572`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `9` unvalued code units.
