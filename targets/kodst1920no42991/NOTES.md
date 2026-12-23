# kodst1920no42991: Polish General Staff (NDWP Division II) to Lt. Michalski in Sevastopol, 18 September 1920: two-key 5-digit-packed Kod St I cipher telegram 42991 (Sz. No. 41790/II) on Gen. Makhrov's insufficient powers in Warsaw, Gen. Glazenap, and peace talks with the Bolsheviks (CAW-WBH I.301.8.640/7 p. 49, catalogue 6667)

Status: read in part (`96 / 176 = 54.55%` exact cipher words deducting all open-code and Grade-C holes; `96 / 113 = 85.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 12.06` key-permutation and `z = 12.85` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 7, PDF p. 49 (Sz. No. 41790/II, disp. 42991)`
- **Source URL:** https://web.archive.org/web/20200703134704id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_7.pdf#page=49
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-09-18)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 30282): 0-9 -> 2839547160 (fit score 200.10, margin 258.97), Part 2 (switch 44444): 0-9 -> 5741932806 (fit score 166.64, margin 181.25)
- **Measured length:** `210` five-digit groups (`210` distinct), `259` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Mach[em] przyjechał z [...] [...] niewystar[...] [...]mi gdyż sam nie może zawierać umow, nadto jest to [...] [...] ciężko [...] [...]. Do Wrangla z [...]mi [...] Glazenap. Ze względu na [...]lną sytuac[j]ę i rokow[an]ia pokojowe wsk[az]an[e] [...] de[...]t nie [...] [...] [...] że [...]ja Wra pułk[...]la [...] być [jak] naj[...] w Warszaw[ie] i to [...]a, [...] i [...]a dokładnie o [...][ch] [...][ch]. Zwrócić uwagę że ze względu na [...] [...] [...] najprędzej [...] zawarty [...] gdyż w [...] tylko [...] [...] wstrzymać [...]e zawarcie pokoju z bolszewikami. [...] [...][m] wsk[az]anem był[oby] [...]ć że [...] [...] Ma[ch][em]a musza być roz[...] [...]e i [...] [...] było [...] [...] Glazenap [...]ł udział w [...][ch], [...] [...] sam [...] nie może [...] [...]le misj[...] Mach[em]a. Proszę [...] te uwagi do wiadomości i [...] [je] nieoficjalnie i [...], [...] nie należ[y] [...] do [...]ego [...] [...]. Wysłanie naszej [delegac]ji do Wra[n]gla nastąpi [...] po wyjaśnieniu [...] zawarej sprawy.

### English Translation (`translation.md`)

> Makh[rov] arrived with insufficient [plenipotentiary powers], as he cannot conclude agreements himself; moreover he is a seriously [ill?] [...]. Glazenap [departed] to Wrangel with [...]. In view of the [genera]l situation and the peace negotiations, it is advis[able] [...] that Wrangel's [mission/decision] be in Warsaw [as] soon as possible, [...] and thoroughly [informed] of [...]. Point out that in view of [...] an agreement should be concluded most rapidly, for only in [that way] could conclusion of peace with the Bolsheviks be delayed. It would [likewise] be advis[able] to [suggest] that Makh[rov]'s [powers] must be broad[ened] and it would be [desirable] that Glazenap [take] part in the [talks], [...] Makh[rov]'s mission. Please [take] these remarks for your information and [convey] [them] unofficially and [tactfully], [...] not belonging to [...]. The dispatch of our [delegation] to Wrangel will follow [...] after clarification of the above matter.

## 3. Cryptanalytic & Historical Notes

Two-part 5-digit-packed Kod St I diplomatic-military dispatch 42991 (Sz. No. 41790/II, 210 five-digit groups switching digit permutation at 44444) to Lt. Michalski in Sevastopol reporting that General Wrangel's envoy General Makhrov arrived in Warsaw without sufficient plenipotentiary powers to conclude agreements, noting General Glazenap's mission to Wrangel, urging unofficially that Wrangel's plenipotentiary decision reach Warsaw as rapidly as possible in view of ongoing peace negotiations with the Bolsheviks, recommending that Makhrov's powers be broadened and Glazenap participate, and deferring dispatch of a Polish delegation to Wrangel until the matter is clarified.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no42991`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no42991 --check`: `96/113` valued words exact (`85.0%`), `80` total holes (including `63` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no42991`: evaluated on Polish reading with English translation
- `targets/kodst1920no42991/control.py`: 5,000 random 10-digit keys (`z = 12.06`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 12.85`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 1 group 5 (32108): third digit is '1' overstruck on '4' (or vice versa); could be 32408 — read: as typed/inked on archival sheet; checked: image, decode.
- Line 17 (between 99468 and 02990): stray small lowercase 'v' typed in the gap, ignored — read: as typed/inked on archival sheet; checked: image, decode.
- Line 18 group 6 (92142): second digit is '2' overstruck on '4' (or vice versa); could be 94142 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 80 bracketed or open hole(s) (63 unvalued/Grade-C Kod St I code spans [...] and 17 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 41790/II`), and surrounding pages in `I_301_8_640_7.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 42991`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `63` unvalued code units.
