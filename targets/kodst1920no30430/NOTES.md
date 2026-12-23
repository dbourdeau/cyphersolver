# kodst1920no30430: Polish General Staff (NDWP Division II) to Lt. Michalski at Polish Military Mission in Sevastopol, 17 July 1920: two-key Kod St I cipher telegram 30430 (Sz. No. 30430/II) forwarding Gen. Bredow's 14 July Warsaw message for Gen. Wrangel on troop transport ships and Romanian transit (CAW-WBH I.301.8.640/5 p. 23, catalogue 6470)

Status: read in part (`54 / 89 = 60.67%` exact cipher words deducting all open-code and Grade-C holes; `54 / 69 = 78.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 13.39` key-permutation and `z = 13.29` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 23 (Sz. No. 30430/II, disp. 30430)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=23
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Sevastopol, 1920-07-17)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (3085): 0-9 -> 2678549130 (fit score 140.29, margin 149.29), Part 2 (8888): 0-9 -> 7610382954 (fit score 124.17, margin 101.68)
- **Measured length:** `135` four-digit groups (`130` distinct), `133` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Następującą depeszę generała Bredowa po zmianianie je[j] [red]ji do [przekazania] natychmiast Wranglowi: "Warszaw[a] 14 lipca nr [...] [...]. [...]ony transport wojsk wstrzymany. Rumunj[a] nie [...] [...]a [...] granicy przed [...][m] [...]e liczby okrętów transportow[ych] do [...] za[...]owania na [...]u." Re[...] Dla przetransportowania z [...]ą [...] tysięcy -go [...]zi, dla który[ch] natychmiast należy wysłać okręty do wskan[go] załadowania, należ[y] [...] [...] rząd rumuński i polsk[i] jakie i jak[i]ej [...] i [...][ki] zostaną wysłan[e] i kiedy będą [on]e w miejscu [...].

### English Translation (`translation.md`)

> Forward the following telegram of General Bredow, after changing its wording, immediately to Wrangel: "Warsaw, 14 July, no. [6][10]. The [...] transport of troops is halted. Romani[a] does not [...] the border before [...] the number of transport ships for [...] loading at [...]." [Check: Re...] In order to transport with [...] [12] thousand [...], for who[m] ships must immediately be sent to the designat[ed] loading point, one must [notify] the Romanian and Pol[ish] governments which and of what [...] will be sent and when they will be at the place [...].

## 3. Cryptanalytic & Historical Notes

Urgent two-part Kod St I dispatch 30430 (switching digit permutation at mid-message marker 8888) to Lt. Michalski in Sevastopol forwarding General Nikolai Bredow's Warsaw message of 14 July for immediate delivery to General Wrangel concerning the halted transport of ~12,000 interned troops across the Romanian border and requesting immediate dispatch of transport ships with notice to the Romanian and Polish governments.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no30430`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no30430 --check`: `54/69` valued words exact (`78.3%`), `35` total holes (including `20` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no30430`: evaluated on Polish reading with English translation
- `targets/kodst1920no30430/control.py`: 5,000 random 10-digit keys (`z = 13.39`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 13.29`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 5 group 6 '2719': 3rd digit is overtyped — originally 'o' (0) in lighter ink, corrected in heavy dark ink to '1' ('2719') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 35 bracketed or open hole(s) (20 unvalued/Grade-C Kod St I code spans [...] and 15 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 30430/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 30430`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `20` unvalued code units.
