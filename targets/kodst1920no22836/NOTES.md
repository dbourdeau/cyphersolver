# kodst1920no22836: Polish General Staff (NDWP Division II) to Military Attaché in Helsingfors, 4 June 1920: three-key 4-digit Kod St I cipher telegram 22836 (Sz. No. 22661/II) on Połock-Mołodeczno operations, fighting Budyonny's cavalry between Dnieper and Dniester, and the 180th Soviet Regiment (CAW-WBH I.301.8.640/3 p. 101, catalogue 6431)

Status: read in part (`87 / 137 = 63.5%` exact cipher words deducting all open-code and Grade-C holes; `87 / 94 = 92.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 12.43` key-permutation and `z = 13.05` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 101 (Sz. No. 22661/II, disp. 22836)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=101
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Helsinki, 1920-06-04)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted directly in 4-digit rzymdwa groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 1124): 0-9 -> 1359674280 (fit score 63.94, margin 87.01), Part 2 (switch 4444): 0-9 -> 5928417063 (fit score 135.52, margin 181.70), Part 3 (switch 8888): 0-9 -> 5243179680 (fit score 65.30, margin 41.16)
- **Measured length:** `207` four-digit groups (`197` distinct), `204` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Między [...] a [...] wojsk nasze [...]chają nieprzyjaciela do je[go] [...]owy[ch] stanowisk. Na północ od [...]a na [...] zajęto [:] [...] [...] [...] [...]je i [...]iany, [...]ę[...] jeńców i [...][ę]. W reonie linji kolejowej Połock - Mołodeczno [...] [...] [...] się [...]. [...]nia. Na odcinku [...] - [...] oddziały nasze [...] [...] linj [...] [...]k [...] [...]sy i Wiej[ny]. Od [...] [.] do Kijow [.] [...]. Na Dnieprze zajęliliśmy [...]. Między Dnieprem a Dniestrem trwają zacięte walki z konną armją Budiennego w kierunku na [...]. Akcja rozwi[...] się pomyślnie, jedna z brygad Bud[.] [...] na naszą stron[ę] a [...] dywizja [...]ta. Na [...]y[m] skrzy[...] zmianian [.] bel[...][...]. Sprawdzić czy 180-go [pułku] sowieckiej [...] odsze na front polsk (zgodnie z depeszą nr [...] [...] z [...] maja).

### English Translation (`translation.md`)

> Between [...] and [...] our troops are [push]ing the enemy back to his [starting] positions. North of [...] on [...] we occupied [...] and took prisoners and [booty]. In the area of the Połock - Mołodeczno railway line [...]. On the [...] - [...] sector our detachments [reached] the line [...]. From [...] to Kiev [quiet]. On the Dnieper we occupied [...]. Between the Dnieper and the Dniester fierce fighting continues against Budyonny's Cavalry Army in the direction of [...]. The operation is develop[ing] favorably; one of Bud[yonny]'s brigades [crossed over] to our side and the [...] division was [routed]. On the [...] wing [no] change. [Check: bellum.] Verify whether the 180th Soviet [Regiment/Division] departed for the Polish front (in accordance with telegram no. [...] of [29] May).

## 3. Cryptanalytic & Historical Notes

Three-part 4-digit Kod St I operational and intelligence dispatch 22836 (Sz. No. 22661/II, 207 groups switching digit permutation at 4444 and 8888 after check word bellum) to the Polish Military Attaché in Helsingfors (Helsinki) reporting northern advances along the Połock-Mołodeczno railway, positions to Kiev and the Dnieper, heavy fighting with Budyonny's Konarmia between the Dnieper and Dniester in which one of Budyonny's brigades defected to Polish lines, and ordering verification whether the 180th Soviet Regiment departed for the Polish front.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no22836`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no22836 --check`: `87/94` valued words exact (`92.6%`), `50` total holes (including `43` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no22836`: evaluated on Polish reading with English translation
- `targets/kodst1920no22836/control.py`: 5,000 random 10-digit keys (`z = 12.43`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 13.05`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- 0197 (line 14, group 2): final digit overtyped (7 over 2 or 2 over 7); verified via 4x crop p101_0197.png — read: as typed/inked on archival sheet; checked: image, decode.
- 4432 (line 16, group 4): faint stray 'v' typed just before '4432' — read: as typed/inked on archival sheet; checked: image, decode.
- Visual count is 207 groups (pencil note at bottom left reads '206 - 129') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 50 bracketed or open hole(s) (43 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 22661/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 22836`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `43` unvalued code units.
