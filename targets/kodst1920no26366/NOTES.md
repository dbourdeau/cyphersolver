# kodst1920no26366: Ministry of Military Affairs Adjutant via Polish General Staff to Lt. Michalski in Sevastopol, 29 June 1920: two-key Kod St I cipher telegram 26366 forwarding Gen. Bredow's quoted evacuation request for Gen. Wrangel (CAW-WBH I.301.8.640/4 p. 56, catalogue 7031)

Status: read in part (`64 / 104 = 61.54%` exact cipher words deducting all open-code and Grade-C holes; `64 / 75 = 85.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.75` key-permutation and `z = 10.02` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 56 (Sz. No. 26366/II, disp. 26366)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=56
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-06-29)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 3072): 0-9 -> 5942610873 (fit score 131.48, margin 138.30), Part 2 (switch 6666): 0-9 -> 2839547160 (fit score 110.23, margin 142.05)
- **Measured length:** `158` four-digit groups (`151` distinct), `156` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...]e podaną depeszę generała Bredowa do Wrangla po [...] dokładny[m] zmien[...] tekstu [...] i [...]eniu na rosyjski oddać w [...]: "Polsk[ie] dowództwo [...]uje [...] [...] przez Rumunj[...] [...]. Zacząć za [...] do 2 [...]e [...]yć w końcu [...]ca now[ego] sty[lu]. [...] gwarant[ują] przejazd do [...]u bez przeszkód. villa. Proszę o zgode i [...] takowa nastąpi proszę o wsk[az]anie terminu podania transportowców do Gaski [...]u zgodni[ć] [...]ie transportów które [...]cy [ona] [...] wy[...] stąd co 2-go [dnia] [...]en transport [...]-[...] ludzi. [Generał] porucznik B[...]ow. Warszaw[a] [...] 6 nr [...] 11/b,"

### English Translation (`translation.md`)

> Deliver the telegram of General Bredow to Wrangel given [below], after [...] careful alteration of the text [...] and [translat]ion into Russian: "The Polish command is [organiz]ing [evacuation] across Romania [to a port]. To begin in [1] to 2 [...] and [finish] at the end of [July?] New Style. [They] guarantee transit to the [port] without hindrance. [Check: villa.] I request your consent and, [once] such ensues, I request indication of the date for providing transport ships to the Ga[lați?] [port] in keeping with [...] transports which [...] [depart] from here every 2nd [day], one transport of [...]-[...] men. [Lieutenant] General B[red]ow. Warsaw, [...] June, no. [7]11/b."

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 26366 (Sz. No. 26366/II, switching digit permutation at marker 6666 after check word villa) to Lt. Michalski in Sevastopol instructing him to paraphrase and translate into Russian a quoted telegram from Lieutenant General Nikolai Bredow in Warsaw (no. 711/b) to General Wrangel announcing that the Polish command is organizing evacuation through Romania to a port with guaranteed unhindered transit and asking Wrangel's consent and dates for transport ships departing every second day.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no26366`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no26366 --check`: `64/75` valued words exact (`85.3%`), `40` total holes (including `29` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no26366`: evaluated on Polish reading with English translation
- `targets/kodst1920no26366/control.py`: 5,000 random 10-digit keys (`z = 9.75`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.02`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 3 group 6 (5671): 4th digit is heavily smudged/overstruck; top serif and vertical stem/flat base indicate '1' overstruck over an earlier digit (possibly '0' or '2') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 40 bracketed or open hole(s) (29 unvalued/Grade-C Kod St I code spans [...] and 11 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 26366/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 26366`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `29` unvalued code units.
