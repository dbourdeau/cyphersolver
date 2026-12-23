# kodst1920no28400: Gen. Haller (NDWP) to Capt. Myszkowski in Riga, 4 July 1920: urgent Kod St I cipher telegram 28400/II (Sz. 27776/II) announcing the start of the Bolshevik Dvina-Berezina offensive and requesting a Latvian counterattack from Prydruisk-Tschurilowo and toward Połock (CAW-WBH I.301.8.640/4 p. 82, catalogue 7062)

Status: read in part (`67 / 119 = 56.3%` exact cipher words deducting all open-code and Grade-C holes; `67 / 81 = 82.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.79` key-permutation and `z = 8.27` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 82 (Sz. No. 27776/II, disp. 28400/II)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=82
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-07-04)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 6153): 0-9 -> 0123456789 (fit score 254.61, margin 294.09), Part 2 (switch 1111): 0-9 -> 8630547192 (fit score 62.00, margin 66.21)
- **Measured length:** `200` four-digit groups (`185` distinct), `198` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Atak bolszewicki na odcinku między [...] [...] a Berezyn[...] rozpoczął się. [...] się natychmiast z [poselstwo] [...] łotewsk[im] by siły ło[...] na styku z naszą [...]-go armjją w [...][m] [...]ie były [...]n przeciwdziała[ć] [...]u [...] [...] armji, kontratakując z re[jon]u [...]dru[...] - Tschurilowo [...] [...]ując z rejonu Prydruisk - Ts[ch]urilowo na [...] przez [...] [...]. [...] równo[...][ny][m] uderzeniu rezerwy 1-go armi[...] z [...]onu Po[go]st z rejonu Pogost na północ. italica. Grupa łotew[ka] [...] aby [...] [...] [...]ą [łączność] z [...]-go [...]. i [je]j [...][m] [...]em. [...]a dalej [...]ca akcja łoskiej [...] na Połock w [...][m] sto[p]niu pożądana. [...] wsk[...], odpowiedź natychmiast.

### English Translation (`translation.md`)

> The Bolshevik attack on the sector between [the Dvina] and the Berezina has begun. [Communicate] immediately with the Latvian [command/legation] so that La[tvian] forces at the junction with our [1]st Army in [...] may be [ready] to counteract the [...] of the [...] army, counterattacking from the [Pry]dru[isk] – Tschurilowo area [...] from the Prydruisk – Tschurilowo area toward [...] across [the Dvina], [with] a simul[taneous] strike by the reserve of the 1st Army from the Pogost area northward. [Check: italica.] The Latvian group [...] so as to [maintain] [...] [contact] with the [1]st [Army] and [its] [...] flank. A further-reaching action of the Latvian [army] toward Połock is in the [highest] degree desirable. [Haste] advis[ed]; reply immediately.

## 3. Cryptanalytic & Historical Notes

Urgent Polish General Staff Kod St I operational dispatch 28400/II (Sz. 27776/II, signed Gen. Stanisław Haller; Part 1 transmitted in unsuperenciphered identity mapping 0123456789 before switch marker 1111 after check word italica, Part 2 superenciphered under 8630547192) to Capt. Myszkowski in Riga announcing that the Bolshevik offensive between the Dvina and the Berezina has begun and requesting immediate Latvian counteraction from the Prydruisk-Tschurilowo area alongside the Polish 1st Army reserve strike northward from Pogost, as well as Latvian action toward Połock.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no28400`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no28400 --check`: `67/81` valued words exact (`82.7%`), `52` total holes (including `38` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no28400`: evaluated on Polish reading with English translation
- `targets/kodst1920no28400/control.py`: 5,000 random 10-digit keys (`z = 7.79`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.27`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 7, group 7: 5716 — overstrike on 4th digit (6 with vertical stroke through center; possibly 5714 or 5711) — read: as typed/inked on archival sheet; checked: image, decode.
- line 15, group 11: 7407 — minor overstrike on 3rd digit (0 struck over 2; clearly intended as 7407) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 52 bracketed or open hole(s) (38 unvalued/Grade-C Kod St I code spans [...] and 14 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 27776/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 28400/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `38` unvalued code units.
