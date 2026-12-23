# kodst1920no23681: Polish General Staff (NDWP Division II) to Lt. Michalski in Sevastopol, 11 June 1920: three-key 4-digit Kod St I cipher telegram 23681 (Sz. No. 23980/II) urging an unofficial approach to Gen. Wrangel on launching a Crimean offensive during heavy Ukrainian-front fighting (CAW-WBH I.301.8.640/3 p. 124, catalogue 6438)

Status: read in part (`73 / 111 = 65.77%` exact cipher words deducting all open-code and Grade-C holes; `73 / 86 = 84.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 12.80` key-permutation and `z = 13.03` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 124 (Sz. No. 23980/II, disp. 23681)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=124
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-06-11)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted directly in 4-digit rzymdwa groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 3025): 0-9 -> 3102594768 (fit score 154.59, margin 152.42), Part 2 (switch 8888): 0-9 -> 3108295467 (fit score 47.58, margin 63.06), Part 3 (switch 2222): 0-9 -> 7693845201 (fit score 97.78, margin 77.21)
- **Measured length:** `173` four-digit groups (`166` distinct), `170` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na front ukraiń[m] nasze wojsk toczą ciężkie walki z [...] [...]ający[m] nieprzyjacielem. Należy w roz[...]ie z Wranglem w [...] naj[...][j] [...]y zwrócić uwagę że chwila obecna, byłaby korzystną dla rozpocz[ęcia] z jego strony akcji zaczepnej w celu [...]ienia dy[...] [.]. bo[ra]. Kłaść nacisk że energiczne [wystąpi]enie [...]y w [...]y[m] [...]ie, jednak bez [...] nie [an]ga[...]wać [się] ofic[...]lnie. [se][...]. [...] dać do [...]ienia [...] [...]a akcja zaczepna Krymu nie pozostałaby [...] wpływu na stosunek [...]. Instrukcje co do [...] i [...] wobec Krymu nastąpią, [...] inform[ować] o przebieg [...] ofensywy W[.] i wiązany[ch] sił[ch] bolszewickich.

### English Translation (`translation.md`)

> On the Ukrainian front our troops are waging heavy battles against a [numerically superior/attacking] enemy. In [conversation] with Wrangel in the most [tactful] [form], you should point out that the present moment would be advantageous for launching an offensive action on his part in order to [create] a di[version]. [Check: bora.] Lay stress on energetic [action] in [mutual interest], yet without [...] do not commit yourself officially. [Check: se...] [Likewise] give to [understand] that an offensive action from Crimea would not remain [without] influence on [Poland's] attitude. Instructions regarding [policy] and [...] toward Crimea will follow; [meanwhile] report on the progress of W[rangel]'s offensive and the Bolshevik forces tied down.

## 3. Cryptanalytic & Historical Notes

Three-part 4-digit Kod St I strategic directive 23681 (Sz. No. 23980/II, 173 groups switching digit permutation at 8888 and 2222) to Lieutenant Michalski at the Polish Military Mission in Sevastopol reporting heavy Polish fighting on the Ukrainian front, instructing him to point out in talks with General Wrangel that the present moment is advantageous for launching a Crimean offensive without committing Poland officially, noting that such a Crimean offensive would influence Poland's attitude, and requesting reports on Wrangel's offensive and Bolshevik forces tied down.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no23681`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no23681 --check`: `73/86` valued words exact (`84.9%`), `38` total holes (including `25` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no23681`: evaluated on Polish reading with English translation
- `targets/kodst1920no23681/control.py`: 5,000 random 10-digit keys (`z = 12.80`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 13.03`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Checked pdf3_p125.jpg: it is a separate telegram (Rewel, Ndsztgen 23970 rzymdwa douze, 12/VI-20, Sz.No.24602/II), so pages_used is [124] — read: as typed/inked on archival sheet; checked: image, decode.
- Line 16 group 1 is physically lost due to a tear/hole in the paper; transcribed as '????' — read: as typed/inked on archival sheet; checked: image, decode.
- 172 legible groups + 1 missing ('????') = 173 total group positions; pencil note reads '172-95' — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 38 bracketed or open hole(s) (25 unvalued/Grade-C Kod St I code spans [...] and 13 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 23980/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 23681`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `25` unvalued code units.
