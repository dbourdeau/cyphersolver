# kodst1920no8748: NDWP Division II to Capt. Myszkowski in Riga, 29 February 1920: 4-digit Kod St I cipher telegram Ew/6 No. 8748/II on inviting Baltic delegates to Warsaw and preparing a separate military convention with Latvia (CAW-WBH I.301.8.652/2 p. 78, catalogue 6810)

Status: read in part (`46 / 80 = 57.50%` exact cipher words deducting all open-code and Grade-C holes; `46 / 59 = 78.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.59` key-permutation and `z = 10.79` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 78 (Ew/6 No. 8748/II, disp. 8748/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=78
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-02-29`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3974): 0-9 -> 7162980453 (fit score 472.99, margin 242.01)
- **Measured length:** `119` four-digit groups (`113` distinct), `118` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Rząd polsk[i] [...][...] porozumienie się z państwami [nad]bałtyckiemi w sprawie konwencji. Wobec te[go] za[...]no Finland[ji], Estonja i Łotwie [...][ć] moż[...] naj[...][...][...] delegatów do Warszaw[y]. [...] udziału [...] nie będzie. Moż[...] że i Estonja, po [...]iu stosunków z Rosj[ą] delegatów nie [...][...]e. Obecnie prowadz[on]e [...] w Naczdow [...]cze prace mające na celu zawarcie odrę[bn]e[j] konwencji z Ło[twą], nie[...][...][...]ej konw[e]n[...][...][ne][j] państw [nad]bałtyckich.

### English Translation (`translation.md`)

> The Polish government [seeks] an understanding with the Baltic states regarding a convention. Accordingly, Finland, Estonia, and Latvia have been [invited] to [send] delegates to Warsaw as [soon as possible]. [Lithuania] will take no part. It is [possible] that Estonia too, after [regulating] relations with Russia, will not [send] delegates. Preparatory work is currently being conducted in the Supreme Command aimed at concluding a separate convention with Latvia, [independent of a general] convention of the Baltic states.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit dispatch Ew/6 No. 8748/II (dated 28/29 February 1920) to Capt. Myszkowski in Riga outlining Warsaw's invitation to Finland, Estonia, and Latvia to send delegates to the upcoming Warsaw Baltic Conference, noting that Estonia might abstain after signing peace with Soviet Russia, and revealing that the Polish Supreme Command is drafting a separate bilateral military convention with Latvia.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no8748`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no8748 --check`: `46/59` valued words exact (`78.0%`), `34` total holes (including `21` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no8748`: evaluated on Polish reading with English translation
- `targets/kodst1920no8748/control.py`: 5,000 random 10-digit keys (`z = 10.59`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.79`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Group 89 ('5332'): binder punch hole covers the middle two digits of the typed group; recovered from explicit red handwritten annotation '5332' immediately above it — read: as typed/inked on archival sheet; checked: image, decode.
- Group 41 ('2404'): final digit appears overtyped (4 over 5 or 5 over 4); read as '2404', alternative '2405' — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 34 bracketed or open hole(s) (21 unvalued/Grade-C Kod St I code spans [...] and 13 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/6 No. 8748/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/6 No. 8748/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `21` open-code spans.
