# kodst1920no47098: Gen. Rozwadowski (NDWP) to Military Attachés in Riga, Reval and Helsingfors, 13 October 1920: 5-digit-packed Kod St I circular 47098 (Sz. No. 46914/II) requesting urgent reports on Baltic border guard organization and anti-Bolshevik propaganda controls for peacetime transition (CAW-WBH I.301.8.640/3 p. 27, catalogue 6392)

Status: read in part (`55 / 82 = 67.07%` exact cipher words deducting all open-code and Grade-C holes; `55 / 60 = 91.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.44` key-permutation and `z = 10.69` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 27 (Sz. No. 46914/II, disp. 47098)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=27
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, Tallinn and Helsinki, 1920-10-13)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 50832): 0-9 -> 1583029764 (fit score 192.77, margin 247.81)
- **Measured length:** `102` five-digit groups (`102` distinct), `126` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Należy możliwie najszybcie[j] [...]o[...]ać wiadomości [...]e: 1) organizacji służby granic[...][j] między państwem gdzie pan jest a[...]owany a bolszewik[ami]. 2[)] [...] [...]i linji wojskow[j] i [...]en [...]zny[ch]. 3) zwalczania [...]ania [...]y bolszewickiej. 2) [...] bo[.] przy [...]ie i [...]uglu. Powyższe wraz z [...] [...] pana będzie [...]an dla wy[...] [...]ych zarządzeń w armja i [...] po wejiu w życie stanu pokoj i dla [...] [...] nadejść to co prędzej.

### English Translation (`translation.md`)

> You should as rapidly as possible [compile/forward] the [following] information: (1) organization of the border service between the state to which you are a[ccredited] and the Bolshevik[s]; (2) [...] of the military line and [...]s; (3) combating the [spread] of Bolshevik [propaganda]; ([4]) [control] at [...] and smuggling. The above together with your [remarks] will be [used] for [issuing appropriate] regulations in the army and [...] upon entry into force of the state of peace, and should therefore arrive as soon as possible.

## 3. Cryptanalytic & Historical Notes

Polish General Staff circular Kod St I dispatch 47098 (Sz. No. 46914/II, signed Lt. Gen. Tadeusz Rozwadowski on the day after the Riga armistice signing, packed in 5-digit groups) to the Polish Military Attachés in Riga, Reval (Tallinn), and Helsingfors (Helsinki) requesting rapid intelligence on host-country border service organization vis-à-vis the Bolsheviks, military line arrangements, countermeasures against Bolshevik propaganda, and border smuggling controls to guide Polish army regulations upon entry into peacetime.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no47098`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no47098 --check`: `55/60` valued words exact (`91.7%`), `27` total holes (including `22` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no47098`: evaluated on Polish reading with English translation
- `targets/kodst1920no47098/control.py`: 5,000 random 10-digit keys (`z = 10.44`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.69`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Clean purple carbon copy; all 102 five-digit groups are clearly legible — read: as typed/inked on archival sheet; checked: image, decode.
- Lowercase typewriter 'o' normalized to '0' and 'l' to '1' throughout — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 27 bracketed or open hole(s) (22 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 46914/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 47098`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `22` unvalued code units.
