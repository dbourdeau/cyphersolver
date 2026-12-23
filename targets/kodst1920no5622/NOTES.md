# kodst1920no5622: Gen. Stanisław Haller (NDWP) to Capt. Myszkowski in Riga, 6 February 1920: two-part 4-digit Kod St I radio-telegram Ew. No. 5622/II on concluding the Letgalia operation, occupying Pomerania, the 29 January Soviet peace note, and the Estonia-Russia peace treaty (CAW-WBH I.301.8.652/2 p. 15, catalogue 6793)

Status: read in part (`77 / 142 = 54.23%` exact cipher words deducting all open-code and Grade-C holes; `77 / 92 = 83.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 11.64` key-permutation and `z = 12.47` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 15 (Ew. No. 5622/II, disp. 5622/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=15
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-02-06`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3975): 0-9 -> 3416729805 (fit score 466.69, margin 229.61); Part 2 (switch 0000): 0-9 -> 1306792584 (fit score 334.70, margin 152.16)
- **Measured length:** `209` four-digit groups (`193` distinct), `207` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] i łotewsk[...] kończy się z chwila zajęcia linji[:] [...][...]gowo - Pod[...] - [...] Siniucha - [...] Oswojea - [...]. [...] ta będzie w tych dnia[ch] [...][...]a. [...][...]e [wypad]y na [...]cie frontu [...]ego [...]ją nieprzyjaciel[...][...]ę. Ostatnie 2 [...] [wypad]y na [...][ę] Sławeczno [...] i [...]e zajęcie [...] [...]ną [...]owe linjje [...][ne] nieprzyjaciela i [...]y [...] zdobycz. Na front[...][m] [...]e [...]nie nota. Terenów wstrzym[...] do 8-go [...]. [10]-go lutego [...] oddziały [...][...][...] do [...]. 30-go stycznia wojsk[a] polskie zaję[ły] Gdańsk[...]. 3 [...][...]ego [przejeżdż][...] przez Warszaw[ę] [...] polski [...][...]ony na [...][...] teren plebiscytowy[.] Rząd polsk[i] [...] pokojową [...] rządu sowiecski[ego] z dnia [29]-go stycz[nia] [...]ego [...]u. 2 lutego zawarty został pokoj między Estonja a Rosj[ą] sowiec[ką][...].

### English Translation (`translation.md`)

> The [Polish] and Latvian [operation] ends the moment the line [...]-gowo - Pod[...] - [...] Siniucha - [...] Osweja - [...] is occupied. That [line] will be [reached] in these days. [Local] [raids] on the [...] sector of the front [inflict losses on] the enemy. The last 2 [...] [raids] on Sławeczno [station] and the [temporary] capture of [...] [disrupted] enemy [communication] lines and [brought rich] booty. On the [...] front [quiet]. [Null: nota]. [Occupation] of territories [was] suspended until 8 [February]; on [10] February [our] troops [reach] [the sea]. On 30 January Polish troops occupied Gdańsk [Pomerania]. On 3 [February] [...] [Allied troops] transited through Warsaw [...] destined for the [...] plebiscite territory. The Polish government [is examining] the peace [note] of the Soviet government of [29] January [of the current year]. On 2 February peace was concluded between Estonia and Soviet Russia.

## 3. Cryptanalytic & Historical Notes

Two-part Polish General Staff Kod St I 4-digit radio-telegram Ew. No. 5622/II (6 February 1920, signed Acting Chief of General Staff Gen. Stanisław Haller, with internal key switch 0000 after Latin null 'nota') to Capt. Myszkowski in Riga summarizing the conclusion of the joint Polish-Latvian Letgalia offensive (Operation Winter reaching the Siniucha-Osweja line), raids on Sławeczno in Polesie, Polish takeover of Pomerania toward the Baltic coast (30 Jan - 10 Feb 1920), Allied plebiscite troop transit via Warsaw, Warsaw's review of Sovnarkom's 29 January peace note, and the 2 February 1920 Treaty of Tartu between Estonia and Soviet Russia.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no5622`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no5622 --check`: `77/92` valued words exact (`83.7%`), `65` total holes (including `50` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no5622`: evaluated on Polish reading with English translation
- `targets/kodst1920no5622/control.py`: 5,000 random 10-digit keys (`z = 11.64`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 12.47`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- 2288 (group 35, row 3 col 7): heavily overtyped/bold in original; reads clearly as 2288 — read: as typed/inked on archival sheet; checked: image, decode.
- 3628 (group 77, row 7 col 1): binder punch hole clips top-left of first digit; bottom loop and tail match '3' (see crop p015_punch1.jpg) — read: as typed/inked on archival sheet; checked: image, decode.
- 9976 (group 173, row 15 col 1): binder punch hole clips top of first digit; curved bottom-left tail matches '9' (see crop p015_punch2.jpg), though slightly uncertain (9 vs 3/5) — read: as typed/inked on archival sheet; checked: image, decode.
- Total count 209 groups matches handwritten margin marking '209-128' exactly — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 65 bracketed or open hole(s) (50 unvalued/Grade-C Kod St I code spans [...] and 15 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew. No. 5622/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew. No. 5622/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `50` open-code spans.
