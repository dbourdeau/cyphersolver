# kodst1920no31883: Polish General Staff (NDWP Division II) to Military Plenipotentiary in London, 29 July 1920: two-key Kod St I cipher telegram 31883 (Sz. No. 31799/II) reporting frontline positions along the Styr and Dniepr-Bug Canal, Allied missions in Warsaw, and the 30 July armistice delegation (CAW-WBH I.301.8.640/5 p. 72, catalogue 6586)

Status: read in part (`58 / 95 = 61.05%` exact cipher words deducting all open-code and Grade-C holes; `58 / 69 = 84.1%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.71` key-permutation and `z = 10.79` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 72 (Sz. No. 31799/II, disp. 31883)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=72
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> London, 1920-07-29)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (1135): 0-9 -> 2019546378 (fit score 82.23, margin 99.86), Part 2 (3333): 0-9 -> 7906348512 (fit score 149.05, margin 150.76)
- **Measured length:** `161` four-digit groups (`157` distinct), `159` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] frontu [...]ie wzdłuż [...]u, dalej na [...] na O[...]-[...], przez Beresteczko wzdłuż Styru do [...][ul]a, [...]em do Uhrynowicz-[...]ł Dniepr-Bug, [...], [...]o[...], [m]. [...], [...]szcza[...]ty[...]in, Oso[...]. Concordia. W Warszaw[ie] bawią misj[j]e aljanckie, bada[j]ą sytuację i w [w] zmianą [...] [...] w sprawie pomoc[y] dla Polsk[i], 30 lipca przedstawiciele Naczdow wyjeżdżają celem zawarcia rozejmu. Należy natychmiast komunikować wszelk[ie] wiadomości o rokowan[iach] polsko-sowieckich [...] z tekst[ami] wymienion[...][any][ch] not. [...] [...]e da[ne], [...] by [...]ało się że [...] zna [...].

### English Translation (`translation.md`)

> [...] of the front [...] along the [...], further toward [...] through Beresteczko along the Styr to [...], [...] to Uhrynowicz-[cana]l Dniepr-Bug, [...], Oso[...]. [Check: Concordia.] Allied missions are staying in Warsaw, examining the situation and [...] regarding aid for Pol[and]; on 30 July representatives of Supreme Command are departing to conclude an armistice. Immediately communicate all news regarding Polish-Soviet negotiat[ions] [...] together with the text[s] of the exchang[ed] notes. [...] data, [...] so that [...] knows [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 31883 (Sz. No. 31799/II, switching digit permutation at marker 3333 after Part 1 check word Concordia) to the Polish Military Plenipotentiary in London describing the frontline through Beresteczko along the Styr to Uhrynowicz and the Dniepr-Bug Canal, reporting the presence of Allied missions in Warsaw examining aid to Poland and the departure on 30 July of Supreme Command representatives to conclude an armistice, and instructing immediate transmission of all news and diplomatic notes concerning Polish-Soviet negotiations.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no31883`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no31883 --check`: `58/69` valued words exact (`84.1%`), `37` total holes (including `26` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no31883`: evaluated on Polish reading with English translation
- `targets/kodst1920no31883/control.py`: 5,000 random 10-digit keys (`z = 10.71`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.79`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None in the active 4-digit cipher body; lowercase typewriter `o` and `l` for `0` and `1` were verified on high-resolution zoomed crops and normalized cleanly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 37 bracketed or open hole(s) (26 unvalued/Grade-C Kod St I code spans [...] and 11 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 31799/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 31883`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `26` unvalued code units.
