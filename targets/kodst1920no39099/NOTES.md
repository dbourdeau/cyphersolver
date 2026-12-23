# kodst1920no39099: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 5 September 1920: three-key 5-digit-packed Kod St I cipher telegram 39099 (Sz. No. 38999/II) on diplomatic negotiations for railway transit of two Ukrainian divisions (10,000-12,000 troops) across Romania (CAW-WBH I.301.8.640/6 p. 126, catalogue 6582)

Status: read in part (`121 / 210 = 57.62%` exact cipher words deducting all open-code and Grade-C holes; `121 / 143 = 84.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 15.31` key-permutation and `z = 16.95` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 126 (Sz. No. 38999/II, disp. 39099)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=126
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-09-05)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 56923): 0-9 -> 6594172083 (fit score 173.58, margin 198.62), Part 2 (switch 55555): 0-9 -> 2491576803 (fit score 142.45, margin 145.71), Part 3 (switch 99999): 0-9 -> 9218340675 (fit score 189.97, margin 230.30)
- **Measured length:** `241` five-digit groups (`241` distinct), `297` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> W [...]stowa[...] [...]nia że ukraiń[ski]e dowództwo za naszemi [...]ma[...]ło [...] o przetransportowania armj ukraiń[ski]e[j] przez Rumun[j]ę na [...] [...] [...]ę Naczdow komunikuje [iż] o tych [rozmow]ach główne [...]y wojsk ukraiń[ch] było [...] poinform[...]. Obecnie należy dopomoc [...]u ukraiń[...] w je[go] starania[ch] u rządu rumuńskiego o przetransportowania 2 dywizji z [...]ą, [...]ą opulentia i wszelk[i]mi [...]ami przez Rumunj [...] na [...] [...]. Należ[y] zbadać czy rząd rumuński da na to swoją zgodę oraz na [...]ich warunkach, kiedy i w jak[m] [czas]ie mogłoby [...] być [...] [...]e [...] a szczególnie w jakiem miejscu [...]łoby nastąpi[ć] przej[...] wojsk ukraiń[sk]iego przez [...] rumunsko-ukraiń[...]. [...]n[...]us. [...] [...]a sił [...], [...] i materia[...] [...]go któ[r]e ma [...] [prze]transport[...] do [...][...] na[...]y [...]ać na [...] tysięcy do [...] [...] 0 ludzi wraz z oficer[ami], [...] tysięcy do 8 tysięcy końi, 15[...] do [...] [...]ów, [...] [...] z [...]em [...][m] i [...]ą na 40 do [...] tysięcy ludzi. O [wynik][...] powyższych [rozmow]ów [...]eść niezwłocznie Naczdow., [...]ie transportów może [...] [...] [...] [...][m], także z [...]iem tych [...] [...] na 20. września [...][ć] proszę.

### English Translation (`translation.md`)

> In [...] that the Ukrainian command [...] regarding the transport of the Ukrainian army across Romania to [...], the Supreme Command informs you [that] the high [command] of the Ukrainian troops was [...] informed of these [talks]. At present you must assist the Ukrainian [representative] in his representations with the Romanian government for the transport of 2 divisions with [artillery], [check?: opulentia], and all [equipment] across Romania to [...]. Ascertain whether the Romanian government will give its consent to this and on [what] terms, when and within what [time] it could be [carried out], and especially at what point the crossing of the Ukrainian troops across the Romanian-Ukrainian [border] could take place. [Check: ...nus.] The total strength of troops, [...], and material to be transported to [...] should be [estimated] at [10] thousand to [12],[00]0 men together with officer[s], [6] thousand to 8 thousand horses, 15[0] to [...] [wagons/guns], [...] and [munitions/supplies] for 40 to [50] thousand men. [Report] the [outcome] of the above [talks] immediately to the Supreme Command; [commencement] of the transports may [...], so please [reckon] on 20 September.

## 3. Cryptanalytic & Historical Notes

Three-part 5-digit-packed Kod St I dispatch 39099 (Sz. No. 38999/II, 241 five-digit groups switching digit permutation at 55555 and 99999) to the Polish Military Attaché in Bucharest instructing him to assist the Ukrainian representative in negotiations with the Romanian government for the railway transit of two Ukrainian divisions across Romania, detailing the force size (10,000-12,000 men with officers, 6,000-8,000 horses, guns, and supplies for 40,000-50,000 men) and requesting immediate telegraphic report on Romanian consent, conditions, border crossing point, and readiness by 20 September.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no39099`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no39099 --check`: `121/143` valued words exact (`84.6%`), `89` total holes (including `67` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no39099`: evaluated on Polish reading with English translation
- `targets/kodst1920no39099/control.py`: 5,000 random 10-digit keys (`z = 15.31`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 16.95`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L1G6 (02809): 4th digit is '0' with a slanted stroke/tick on its right side (possibly overtype/correction toward '4' or '9') — read: as typed/inked on archival sheet; checked: image, decode.
- L4G6 (25703): 3rd digit overtyped ('7' and rounded '6'/'8'/'0' visible) — read: as typed/inked on archival sheet; checked: image, decode.
- L6G6 (00312): 5th digit overtyped ('2' over '8' or '4') — read: as typed/inked on archival sheet; checked: image, decode.
- L6G8 (70874): 2nd digit overtyped ('0' over '5'/'3'/'2') — read: as typed/inked on archival sheet; checked: image, decode.
- L11G10 (76201): 3rd digit overtyped ('2' over '0'/'8') — read: as typed/inked on archival sheet; checked: image, decode.
- L14G1 (?9359): 1st digit obscured by punched binder hole; bottom stroke resembles '2' — read: as typed/inked on archival sheet; checked: image, decode.
- L22G1 (?1314): 1st digit completely removed by punched binder hole — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 89 bracketed or open hole(s) (67 unvalued/Grade-C Kod St I code spans [...] and 22 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38999/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 39099`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `67` unvalued code units.
