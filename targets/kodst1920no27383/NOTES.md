# kodst1920no27383: Polish General Staff (NDWP Division II) to Military Attaché in Riga, 3 July 1920: three-key Kod St I cipher telegram 27383 (Sz. No. 27745/II) on Col. Hartman's inquiry into Latvian military action in case of a Bolshevik offensive (CAW-WBH I.301.8.640/4 p. 73, catalogue 7059)

Status: read in part (`78 / 128 = 60.94%` exact cipher words deducting all open-code and Grade-C holes; `78 / 90 = 86.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 12.42` key-permutation and `z = 12.90` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 73 (Sz. No. 27745/II, disp. 27383)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=73
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-07-03)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 6147): 0-9 -> 9871524360 (fit score 87.01, margin 85.99), Part 2 (switch 2222): 0-9 -> 3895172604 (fit score 105.81, margin 115.01), Part 3 (switch 5555): 0-9 -> 1429375680 (fit score 69.27, margin 91.12)
- **Measured length:** `180` four-digit groups (`172` distinct), `177` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Pułkownik Hartman wysyła [kurjer]a z [...]iem, jakie stanowisko zaj[m]ą [...]y wojskow[e] łotewskie w razie ofensywy bolszewickiej, [...]ie naszej, na front [...] [ra]r[...] [...]. W razie zgody [...] wojskowych ło[...] na akcję [...]ą z [...]i należy podać [im] do wiadomości że [...]y, mające za cel [...]e o[...]anie [...][j] akcji [...]y [...] miejsce w Warszaw[ie], szczegóły [...] [...]y być oprac[...] w dowództwie frontu [...] [...] [ul]cus. Należ[...] podkreś[...] [...] [...]o bolszewickie jest [...] groż[ne] dla Polsk[...] i dla Łoski. [...]cie zgrupowania bolszewickiego między [...] i [...] miał[oby] dla Polsc[e] i Ło[...] [...] znacz[...] [...]. Wobec [...]ango w nie[...][m] [czas]ie atak bolszewików [...] w [...]i konieczny.

### English Translation (`translation.md`)

> Colonel Hartman is sending a [courier] with the [inquiry] as to what stance the Latvian military [authorities] will take in the event of a Bolshevik offensive, [or] ours, on the [...] front. In the event of the consent of the La[tvian] military [authorities] to [joint] action with [us], [they] should be informed that [talks] aimed at [...] framing [joint] action [would] take place in Warsaw, while operational details [would] be worked out at the front command [...] [check: ulcus.] It must be emphasized [that] the Bolshevik [danger] is [equally] threatening for Poland [and] for Latvia. [Shatter]ing the Bolshevik grouping between [the Dvina] and [the Berezina] would have [decisive] significance for Poland and Latvia. In view of the Bolshevik attack [expected] in the near [time], [haste] in [decision] is essential.

## 3. Cryptanalytic & Historical Notes

Three-part Kod St I dispatch 27383 (Sz. No. 27745/II, switching digit permutation at markers 2222 and 5555) to the Polish Military Attaché in Riga reporting that Col. Hartman is sending a courier to ascertain the Latvian military stance in the event of a Bolshevik offensive, outlining Warsaw staff talks should Latvia agree to joint action, and emphasizing the shared danger to Poland and Latvia from the Bolshevik concentration on the eve of the July offensive.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no27383`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no27383 --check`: `78/90` valued words exact (`86.7%`), `50` total holes (including `38` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no27383`: evaluated on Polish reading with English translation
- `targets/kodst1920no27383/control.py`: 5,000 random 10-digit keys (`z = 12.42`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 12.90`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 12 group 6 (0298): faint trailing letter 'c' (or partially erased typo) immediately after '0298', not part of the 4-digit group — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 50 bracketed or open hole(s) (38 unvalued/Grade-C Kod St I code spans [...] and 12 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 27745/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 27383`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `38` unvalued code units.
