# kodst1920no12161a: NDWP Division II to Capt. Myszkowski in Riga via Dźwińsk, 1 April 1920: three-part 4-digit Kod St I Hughes telegram Ew/5 No. 12161A/II relaying intercepted Soviet radio dispatches from Chicherin on delegations crossing via Rozanowskaja bridge (CAW-WBH I.301.8.652/2 p. 150, catalogue 6845)

Status: read in part (`97 / 178 = 54.49%` exact cipher words deducting all open-code and Grade-C holes; `97 / 99 = 98.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.25` key-permutation and `z = 9.85` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 150 (Ew/5 No. 12161A/II, disp. 12161A/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=150
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-04-01`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 6153): 0-9 -> 6487391520 (fit score 403.29, margin 210.16); Part 2 (switch 4444): 0-9 -> 6079341528 (fit score 337.72, margin 178.73); Part 3 (switch 5555): 0-9 -> 3895172604 (fit score 192.44, margin 81.15)
- **Measured length:** `245` four-digit groups (`224` distinct), `242` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] się do wiadomości i ze[...]nia dal[...][ch] szczegółów. Tekst depeszy bolszewickiej do estonskiej st. "RS" [...][...]je [...]zi 20 marca 1[...]20 węgier[...] delegacja będzie [...]sz[...]na do Rosj [...] [...] będzie posiadała odpowiednie [...][...] na wyjazd do Rosj [...]. [...]r[...]i będą wysłan do mostu st. Rozanow[...]ja [...] na [...] naczd[...]. [...][...] [...]entaliś. Do [...]a spraw [...] Mee[...] [...] [...] na [...] radjo nr [...][...]24. [...]e ro[...][...][...][...][...]ą [...] do Rosj [...] prze[...][...][...] będą bez zatrzym[...][...] na granicy. Proszę zakomunikować [...] sił[...]ą [...][ch], miejsce przej[...]a na [...], termin [...][...]a na [...] miejsce [...] nr [...][...][...][...] do [...] Cz[...]rin [...]ritas. [...]/ [...][...][...]20 do misj polskiej w [...] [...] delegacja [...][...]y[...] z eksper[...] i sztabem [...] do Roz[...][...]oje w najbliższy [...], Cz[...][...]in, nr [...][...].

### English Translation (`translation.md`)

> [Communicated] for information and collection of [further] details. Text of a Bolshevik telegram to Estonian station "RS" [...] 20 March 1[9]20: the Hungarian delegation will be [admitted] to Russia [provided] it possesses proper [credentials] for travel to Russia. [Orders/escorts] will be sent to the bridge at Rozanow[ka]ja station [...]. [Null: parentalis]. To the [Minister] of [Foreign] Affairs [Meierovics] [Riga] in reply to radio No. [4][...]24: Russian [citizens/delegates returning] to Russia will be [passed through] without delay at the border. Please communicate the [numerical] strength [...], the crossing point at [...], and the date [...] Cz[iche]rin. [Null: raritas]. [...]/[1][...]20 to the Polish Mission in [Riga]: a delegation [...] with exper[ts] and staff [will arrive] at Roz[an][owsk]oje in the nearest [days], Ch[i][cher]in, No. [7][...].

## 3. Cryptanalytic & Historical Notes

Three-part Polish General Staff Kod St I 4-digit Hughes telegram Ew/5 No. 12161A/II (1 April 1920, with internal key switches 4444 and 5555 after Latin nulls 'parentalis' and 'raritas') to Capt. Myszkowski in Riga via Dźwińsk transmitting three intercepted Soviet radio dispatches from Commissar Georgy Chicherin: (1) a 20 March message via Estonian station 'RS' on admitting a Hungarian delegation via the Rozanowskaja station bridge, (2) a radio reply to Latvian Foreign Minister Zigfrīds Anna Meierovics on border crossing logistics, and (3) a message to the Polish Mission in Riga announcing a delegation with experts and staff arriving at Rozanowskoje.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no12161a`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no12161a --check`: `97/99` valued words exact (`98.0%`), `81` total holes (including `79` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no12161a`: evaluated on Polish reading with English translation
- `targets/kodst1920no12161a/control.py`: 5,000 random 10-digit keys (`z = 9.25`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.85`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- No Hughes tape strip attached on this page (ciphertext pasted as typed strips) — read: as typed/inked on archival sheet; checked: image, decode.
- Row 4 col 11 ('5316'): heavy '1' overtyped over '0'/'o' to correct digit to '1' — read: as typed/inked on archival sheet; checked: image, decode.
- Row 8 col 1 ('3218'): binder punch hole sits just above '2', leaving all four digits readable — read: as typed/inked on archival sheet; checked: image, decode.
- Row 16 col 1 ('??70'): binder punch hole completely removes digit 1 and nearly all of digit 2 (tiny rounded right edge visible, insufficient to identify). Marked '??' — read: as typed/inked on archival sheet; checked: image, decode.
- Row 20 col 1 ('5283'): final digit is heavily overtyped ('3' over '1' or vice versa); '3' is the strongest reading — read: as typed/inked on archival sheet; checked: image, decode.
- Internal 4-of-a-kind switch markers preserved: '4444' (row 10 col 4) and '5555' (row 17 col 12) — read: as typed/inked on archival sheet; checked: image, decode.
- Normalized typewriter lowercase 'o' -> '0' and 'l' -> '1' throughout — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 81 bracketed or open hole(s) (79 unvalued/Grade-C Kod St I code spans [...] and 2 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/5 No. 12161A/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/5 No. 12161A/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `79` open-code spans.
