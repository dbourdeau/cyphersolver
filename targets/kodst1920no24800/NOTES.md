# kodst1920no24800: Col. Bendorowski via Polish General Staff (NDWP Division II) to Military Attaché in Riga, 19 June 1920: two-key Kod St I cipher telegram 24800 on routing Ukrainian transports via Dźwińsk and Wilno and transferring the Galician matter (CAW-WBH I.301.8.640/4 p. 30, catalogue 7018)

Status: read in part (`44 / 82 = 53.66%` exact cipher words deducting all open-code and Grade-C holes; `44 / 56 = 78.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.81` key-permutation and `z = 9.33` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 30 (Sz. No. 24787/II, disp. 24800)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=30
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-06-19)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 6183): 0-9 -> 5089412367 (fit score 118.84, margin 114.72), Part 2 (switch 1111): 0-9 -> 8630547192 (fit score 93.36, margin 124.02)
- **Measured length:** `136` four-digit groups (`128` distinct), `134` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Po deszyfrowaniu [red]ę [...]e depeszy zmienić i treśc[i] zakomunikować [tam]t. misj ukraiń[ski]e. Na tam[t]. nr 13[...], 14[...] i [...] [...] zawiadamia się [iż] transporty z Ukraińcami ma[...]ać następujący[m] [...]iem: italica. Dźwińsk, [...]kuny, Wiln[o], [...]kino, [...], [...], roz[...]ów [...] [...] do [...]a. [Tam] będą [...]i [...]owi [...]i ukraińskie[j], w celu dalsze[go] odtransportowania na [...] [...]. Z powodu [...]y[...]nowania Galicin[...] [...]ów, sprawa została przeznacz[o]na [...]owi wojskow[...].

### English Translation (`translation.md`)

> After deciphering, alter the [wording] [...] of the telegram and communicate its substance to the [local] Ukrainian mission. In reply to your nos. 13[...], 14[6], and [...], you are notified [that] transports with Ukrainians are to [proceed] along the following [route]: [check: italica.] Daugavpils [Dźwińsk], [...]kuny, Wilno, [...]kino, [...], [...], [...] to [...]. [There] they will be [handed over] to the Ukrainian [...], for onward transport to [...]. Because of the [...] of the Galician [...], the matter has been assigned to the military [...].

## 3. Cryptanalytic & Historical Notes

Two-part Kod St I dispatch 24800 (relayed from Col. Bendorowski's message 1493 of 12 June, switching digit permutation at marker 1111 after check word italica) to the Polish Military Attaché in Riga instructing him to paraphrase the telegram before communicating its substance to the local Ukrainian mission, detailing the transport route of Ukrainians via Dźwińsk and Wilno for onward shipment, and noting that because of the Galicians' conduct the matter has been assigned to the military authorities.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no24800`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no24800 --check`: `44/56` valued words exact (`78.6%`), `38` total holes (including `26` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no24800`: evaluated on Polish reading with English translation
- `targets/kodst1920no24800/control.py`: 5,000 random 10-digit keys (`z = 8.81`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.33`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 4 group 4: 7516 (final digit 6 is heavily overtyped, possibly over 8 or 0, reads 6) — read: as typed/inked on archival sheet; checked: image, decode.
- preamble word 1: Bendorowski vs Bondorowski (2nd letter heavily inked/overtyped) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 38 bracketed or open hole(s) (26 unvalued/Grade-C Kod St I code spans [...] and 12 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 24787/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 24800`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `26` unvalued code units.
