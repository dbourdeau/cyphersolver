# kodst1920no60002: Gen. Rozwadowski (NDWP) to Col. Matuszewski in Riga, 27 December 1920: two-part 5-digit-packed Kod St I cipher telegram 60002 (Sz. No. 58956/II) on Minsk commission talks between Jordanski and Hempel over neutral-zone detachments and liaison officers (CAW-WBH I.301.8.640/2 p. 50, catalogue 6414)

Status: read in part (`96 / 188 = 51.06%` exact cipher words deducting all open-code and Grade-C holes; `96 / 107 = 89.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.69` key-permutation and `z = 8.22` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 50 (Sz. No. 58956/II, disp. 60002)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=50
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-27`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69255): 0-9 -> 5879163042 (fit score 572.90, margin 318.71); Part 2 (switch 44444): 0-9 -> 0316745928 (fit score 379.31, margin 202.54)
- **Measured length:** `209` five-digit groups (`209` distinct), `258` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Dnia [...] [...] na [...] [...][m] [...]u w Mińsku Jordansk[i] za[...]ł [...] [...] [...]ych [...]ów do strefy neutraln[e]j celem zwalczania [...]y z [...]. Hempel [...] [...] [...]ę [...] [...] [...]jącą [...] [...]cję [...] [...] w kr[...], sprawa ma być [...]ona w [...] [...]. Należy [...] zgodzić na [...]ę z tem że [...] [...]y będą [...]ty w cał[ym] pasie neutralny[m] z [...] stron [...] 2) [...] [...] oddziałów będzie [...]ona (na [...] [...] [...] lub [...] na 30 kilometrów pasa neutralniego) [...] 3) licz[...] [...] [...]ów będzie podana do wiadomości strony [...]e. [...]cr[...]tio. Na tym [...] [...]u w Mińsku [...] [...] od[...][ć] oficerów łącznikow[ych] [...] dywizja[ch] z [...][m] [...] grudnia. [...]y rozkaz Naczdow [...] [...]no [...] Jor[...]sk za[...]ł odwołanie [...] [...]ow[ych] [...] armja[ch] [...] na [...] Hempel się nie zgodz[...]. Stanowisko [...]ski [...] [...]o [...]. Bolszewicy [...]ją plan [...] [...]ę z Mińska do [...] [...]. [...]y [...]stronne. H[...] [...] [...]uje.

### English Translation (`translation.md`)

> On [...] [December] at a [sitting] in Minsk, Jordanski [demanded the introduction of] [...] detachments into the neutral zone in order to combat [banditry/contraband] [...]. Hempel [rejected the proposal] [as] [...] [exceeding competence], and the matter is to be [decided] in [Riga]. One should agree to the [proposal] subject to the conditions that [1)] [detachments] will be [introduced] throughout the entire neutral strip from [both] sides [...]; 2) the [strength] of the detachments will be [limited] (to [...] [1] [platoon/company] or [...] per 30 kilometers of the neutral strip) [...]; 3) the number [and disposition of detachments] will be communicated to the [other] side. [Null: discretio]. At that [same sitting] in Minsk it was [agreed to] recall liaison officers [attached to] divisions as of [...] December. [...] Supreme Command order [...] Jordanski [demanded] the recall of [liaison officers attached to] armies, to [which] Hempel did not agree. [...] [legation]. The Bolsheviks [harbor] a plan [to transfer the commission] from Minsk to [...]. [Unilateral] [steps]. H[empel] [...].

## 3. Cryptanalytic & Historical Notes

Two-part Polish General Staff Kod St I dispatch 60002 (Sz. No. 58956/II, signed Lt. Gen. Tadeusz Rozwadowski, packed in 5-digit groups with internal key switch 44444) to Col. Matuszewski in Riga instructing the Polish delegation on negotiations in the Minsk mixed armistice commission between Soviet representative Nikolai Jordanski and Maj. Stanisław Hempel over policing detachments in the neutral zone (capped per 30 km of strip with reciprocal notification) and the recall of division versus army liaison officers.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no60002`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no60002 --check`: `96/107` valued words exact (`89.7%`), `92` total holes (including `81` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no60002`: evaluated on Polish reading with English translation
- `targets/kodst1920no60002/control.py`: 5,000 random 10-digit keys (`z = 7.69`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.22`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- R14c5 (index 115, 41603): 2nd digit heavily overtyped ('1' over '4' or '2') — read: as typed/inked on archival sheet; checked: image, decode.
- R17c8 (index 145, 66155): 4th digit overtyped ('5' over '1' or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.
- R18c8 (index 154, 57636): 1st digit overtyped ('5' over '4' or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.
- R18c9 (index 155, 72911): 1st digit overtyped ('7' over '2' or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.
- R21c5 (index 178, 44462): stray lowercase 'v' immediately precedes group ('v44462'); transcribed as 44462 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 92 bracketed or open hole(s) (81 unvalued/Grade-C Kod St I code spans [...] and 11 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 58956/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 58956/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `81` open-code spans.
