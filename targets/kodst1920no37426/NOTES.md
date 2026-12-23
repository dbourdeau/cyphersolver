# kodst1920no37426: Ministry of Military Affairs Maritime Dept via General Staff to Military Plenipotentiary in London, 23 August 1920: 5-digit-packed Kod St I cipher telegram 37426 (Sz. No. 37426/II) on obtaining ready vessels or naval craft (CAW-WBH I.301.8.640/6 p. 36, catalogue 6589)

Status: read in part (`21 / 35 = 60.0%` exact cipher words deducting all open-code and Grade-C holes; `21 / 23 = 91.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.80` key-permutation and `z = 6.88` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 36 (Sz. No. 37426/II, disp. 37426)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=36
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> London, 1920-08-23)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 47638): 0-9 -> 4801392567 (fit score 66.73, margin 82.03)
- **Measured length:** `39` five-digit groups (`39` distinct), `47` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> 18 [...]. Czy jest moż[liwe] otrzymanie [...] gotowych [...]zi od rządu lub od [...]y. Jakie może być [...] pierwsze [...]y i kiedy. Ło[...] [...]my [...]. [...] [...] wiadomości o [...]owca[ch].

### English Translation (`translation.md`)

> [Ref.] 18 [...]. Is it poss[ible] to obtain [...] ready [boats/vessels] from the government or from a [firm]? What could the first [deliveries] be and when? We [...]. [Send] information concerning [naval/patrol] craft.

## 3. Cryptanalytic & Historical Notes

Polish Ministry of Military Affairs Department of Maritime Affairs (MSWojsk 3336/t DepMor) Kod St I dispatch 37426 (Sz. No. 37426/II, packed in 5-digit groups) to the Polish Military Plenipotentiary in London inquiring whether ready boats/vessels can be obtained from the British government or a private firm, in what quantity and how soon first deliveries could occur, and requesting information on patrol/naval craft.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no37426`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no37426 --check`: `21/23` valued words exact (`91.3%`), `14` total holes (including `12` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no37426`: evaluated on Polish reading with English translation
- `targets/kodst1920no37426/control.py`: 5,000 random 10-digit keys (`z = 6.80`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.88`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None in the active cipher body; lowercase typewriter `o` and `l` for `0` and `1` were verified on high-resolution zoomed crops and normalized cleanly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 14 bracketed or open hole(s) (12 unvalued/Grade-C Kod St I code spans [...] and 2 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 37426/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 37426`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `12` unvalued code units.
