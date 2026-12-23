# kodst1920no29154: Ministry of Military Affairs Division II via General Staff to Military Attaché in Bucharest, 10 July 1920: three-key Kod St I cipher telegram 29154 (Sz. No. 29154/II) on Romanian border delays halting Gen. Bredow's troop trains (CAW-WBH I.301.8.640/4 p. 127, catalogue 7167)

Status: read in part (`110 / 173 = 63.58%` exact cipher words deducting all open-code and Grade-C holes; `110 / 126 = 87.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 13.67` key-permutation and `z = 15.13` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 127 (Sz. No. 29154/II, disp. 29154)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=127
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-07-10)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 5683): 0-9 -> 3026718495 (fit score 236.22, margin 229.75), Part 2 (switch 2222): 0-9 -> 9218340675 (fit score 171.98, margin 182.51), Part 3 (switch 6666): 0-9 -> 3072589164 (fit score 119.43, margin 125.02)
- **Measured length:** `283` four-digit groups (`263` distinct), `280` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na podstawie raportów Pana [...]a, w który[ch] zapewniał, [iż] korespondencja pociągów transportując[...] armję generała Bredowa z okręt[...] [...]a Wrangla [...] zapewnona [...] zarządziło MSWojsk rozpoczęcie transportów z [dnie][m] [...]-go lipca, zgodnie z życz[enie][m] w jedny[m] z raportów [...] [...]n[m]. Pierwszy transport jednak nie został [...]ony na [...]ytorju[m] rumuńskie, [...]n[...] [...] [...] nie [przybył], pociąg z Bredow[...]mi cz[...]a [...] 2 dni w [...]ie na [...] [...] i zezwolenie. O tym [...]pol[en]iu [...]ą [...] władze rumuńskie na [...] granic[...][j] i poselstwo Rumunji w Warszaw[ie] [...], [...] tłumaczą się, że nie [...] [...] [...] instrukcji od swojego rządu. [...] energicznie tak u Wrangla [...] i u rządu rumuńskiego. stoma[ch]us. Tabor kolejow[y] nie może być [...] związany z [...] transportową B[...]owa. Dalsze [...] [...] kolejowe wstrzyman[e], aż do [...]retnego [...]ia przez Pana [...]a terminów i [...] [...] w [...][ch] [...]ją bez zatrzym[...]n i przeszkód zezwol[enie] na przejazd do [...]u.

### English Translation (`translation.md`)

> On the basis of your reports, [Major], in whi[ch] you assured us [that] the connection of the trains transporting General Bredow's army with [General] Wrangel's ship[s] [was] assured, [...] the Ministry of Military Affairs ordered the commencement of transports effective [...] July, in accordance with the request [expressed] in one of your reports. The first transport, however, was not [admitt]ed onto Romanian [ter]ritory, [...] did not [arrive], and the train with Bredow's [men] has been wait[ing] [...] 2 days at [...] for [...] and permission. The Romanian authorities at the border [station] and the Romanian legation in Warsaw [...] about this [...], [but] excuse themselves that they [have] not [received] instructions from their government. [Intervene] energetically both with Wrangel [and] with the Romanian government. [Check: stomachus.] Railway rolling stock cannot remain [further] tied up with B[red]ow's transport [operation]. Further railway [transports] are halted until [conc]rete [settlement] by you, [Major], of the dates and [day] [...] on [whi][ch] they will [obtain] without stoppages and hindrances permiss[ion] for transit to the [port].

## 3. Cryptanalytic & Historical Notes

Three-part Kod St I dispatch 29154 (MSWojsk Oddz. II Szt. 5766/def/20 via Ndsztgen, switching digit permutation at markers 2222 and 6666) to the Polish Military Attaché in Bucharest reporting that although MSWojsk began transporting General Bredow's army in July based on the Major's assurances of train-to-ship coordination with General Wrangel's vessels, the first train of Bredow's men was not admitted onto Romanian territory and has waited two days at the border while Romanian border authorities and the Warsaw legation plead lack of instructions, ordering energetic intervention with both Wrangel and the Romanian government and suspending further railway transports until firm transit dates and permits to the port are secured.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no29154`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no29154 --check`: `110/126` valued words exact (`87.3%`), `63` total holes (including `47` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no29154`: evaluated on Polish reading with English translation
- `targets/kodst1920no29154/control.py`: 5,000 random 10-digit keys (`z = 13.67`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 15.13`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L5 G10: 5574 — diagonal paper crease cuts through 1st digit (possibly 3, 5, or 6) — read: as typed/inked on archival sheet; checked: image, decode.
- L7 G5: typed as '2564c' (faint stray 'c' after group, transcribed as 2564) — read: as typed/inked on archival sheet; checked: image, decode.
- L7 G9: 7118 — diagonal crease between 3rd and 4th digit; 4th digit reads 8 (possibly 3) — read: as typed/inked on archival sheet; checked: image, decode.
- L8 G9: 1999 — diagonal crease through 2nd digit; reads 9 (possibly 8) — read: as typed/inked on archival sheet; checked: image, decode.
- L14 G5: 9829 — 3rd digit slightly overtyped (2 vs 3) — read: as typed/inked on archival sheet; checked: image, decode.
- L14 G7: 7302 — 1st digit heavily overtyped (looks like 7 over 1 or 4, or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.
- L15 G7: 1151 — diagonal crease passes through 3rd digit; reads 5 (possibly 6) — read: as typed/inked on archival sheet; checked: image, decode.
- L16 G7: 8662 — diagonal crease passes through 1st digit (8 vs 2 vs 3) — read: as typed/inked on archival sheet; checked: image, decode.
- L18 G3: 3262 — 3rd digit overtyped (6 vs 5) — read: as typed/inked on archival sheet; checked: image, decode.
- L27 G1: 77?1 — 3rd digit obscured by dark ink blot/small hole (possibly 5, 6, or 8) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 63 bracketed or open hole(s) (47 unvalued/Grade-C Kod St I code spans [...] and 16 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 29154/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 29154`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `47` unvalued code units.
