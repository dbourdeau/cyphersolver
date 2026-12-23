# kodst1920no3893: NDWP Division II to Polish Military Attaché in Budapest, 12 February 1920: 4-digit Kod St I cipher telegram Ew/4 No. 3893/II authorizing participation of the Polish envoy and military attaché provided no political demonstration occurs (CAW-WBH I.301.8.652/2 pp. 5-6, catalogue 6790)

Status: read in part (`32 / 65 = 49.23%` exact cipher words deducting all open-code and Grade-C holes; `32 / 41 = 78.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.60` key-permutation and `z = 6.84` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 5-6 (Ew/4 No. 3893/II, disp. 3893/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=5
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Budapest`, `1920-02-12`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3576): 0-9 -> 6073518492 (fit score 369.63, margin 195.12)
- **Measured length:** `99` four-digit groups (`96` distinct), `98` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na tam[t.] depeszę nr [...] [...] z [10]/2. [O ile] poseł i attaché zostaną zaproszę[n]i, o ile poseł [...] to za odpowiednie, należy [...] udział. MS[...] [...][...]ło [6]/2 do [...]a w Budapeszt[u] depesz[ę] następujące[...]: "[...]am [...][...] udział w [wyc]u[...]u, [o ile] nie będzie [...][...][ne]go [...][...]u [...] [...][...] demo[...]." [...] w [...][...] życz[eń] odpowiedź nastąpi.

### English Translation (`translation.md`)

> In reply to your telegram No. [...] of [10]/2. [Provided] the envoy and attaché are invited, and provided the envoy [deems] it appropriate, they should [take] part. The Ministry of [Foreign Affairs] [sent] on [6]/2 to the [representative] in Budapest a telegram of the following [content]: "[I authorize] taking part in [...], [provided] there will be no [...] demo[nstration]." A reply regarding [your other] wishes will follow.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit dispatch Ew/4 No. 3893/II (12 February 1920, with reverse Hughes telegraph tape) to the Polish Military Attaché in Budapest replying to his 10 February inquiry, authorizing the envoy and attaché to attend an official Budapest ceremony in line with a 6 February Foreign Ministry instruction provided no political demonstration takes place.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no3893`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no3893 --check`: `32/41` valued words exact (`78.0%`), `33` total holes (including `24` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no3893`: evaluated on Polish reading with English translation
- `targets/kodst1920no3893/control.py`: 5,000 random 10-digit keys (`z = 6.60`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.84`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Cross-verified 100% against Hughes telegraph strip on reverse (v652_p2_p006.jpg, page 6) — read: as typed/inked on archival sheet; checked: image, decode.
- On reverse strip, Row 8 col 11 ('5072') has its final digit clipped by a punch hole; front sheet is completely clear — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 33 bracketed or open hole(s) (24 unvalued/Grade-C Kod St I code spans [...] and 9 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/4 No. 3893/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/4 No. 3893/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `24` open-code spans.
