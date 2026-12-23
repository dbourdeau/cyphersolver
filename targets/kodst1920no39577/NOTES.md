# kodst1920no39577: Gen. Kuliński (NDWP) to Capt. Bogusławski in Tallinn (copy Riga, Helsinki), 2 September 1920: 5-digit-packed Kod St I cipher telegram 39577 (Sz. No. 38969/II) on Dikgof-Derental's mission for Boris Savinkov's Russian detachments and Bułak-Bałachowicz (CAW-WBH I.301.8.640/6 p. 111, catalogue 6577)

Status: read in part (`32 / 51 = 62.75%` exact cipher words deducting all open-code and Grade-C holes; `32 / 37 = 86.5%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.47` key-permutation and `z = 6.43` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 111 (Sz. No. 38969/II, disp. 39577)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=111
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Tallinn, Riga and Helsinki, 1920-09-02)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 50837): 0-9 -> 3046178529 (fit score 150.75, margin 158.44)
- **Measured length:** `65` five-digit groups (`65` distinct), `80` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Dnia [...] września wyjeżdża do Rewla, [Ryga] i [...]u pan de[...]talk Dikhof celem [...]nia do oddziałów rosyjskich w Polsc[e], tworzony[ch] przez Sawinkowa. Należ[y] [...] mu na [...][ę]. Bałachow[...] współdziała z Sa[...]. Akcja [...]un[...] nie [...]a [...] do [...] z [...] powstańczą.

### English Translation (`translation.md`)

> On [4] September Mr. De[ren]tal-Dikhoff departs for Reval, [Riga], and [Helsinki] in order to [recruit/arrange dispatch] to the Russian detachments in Poland being formed by Savinkov. One should [grant] him [assistance]. Bałachow[icz] is cooperating with Sa[vinkov]. The [...] action [...] insurgent [operation].

## 3. Cryptanalytic & Historical Notes

Urgent Polish General Staff Kod St I dispatch 39577 (Sz. No. 38969/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) notifying Capt. Bogusławski in Reval (Tallinn) that on 4 September Mr. Dikgof-Derental departs for Reval, Riga, and Helsinki in connection with Russian detachments being formed in Poland by Boris Savinkov, ordering assistance and noting that General Bułak-Bałachowicz is cooperating with Savinkov.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no39577`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no39577 --check`: `32/37` valued words exact (`86.5%`), `19` total holes (including `14` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no39577`: evaluated on Polish reading with English translation
- `targets/kodst1920no39577/control.py`: 5,000 random 10-digit keys (`z = 6.47`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.43`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None in the active cipher body; lowercase typewriter `o` and `l` for `0` and `1` were verified on high-resolution zoomed crops and normalized cleanly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 19 bracketed or open hole(s) (14 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38969/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 39577`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `14` unvalued code units.
