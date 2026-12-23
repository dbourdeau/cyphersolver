# kodst1920no6802: NDWP Division II to Polish Military Attaché in Budapest, 15 February 1920: two-part 4-digit Kod St I Hughes telegram Ew/4 No. 6802/II on twice-monthly diplomatic courier service, secrecy of Polish military plans toward Russia, and Hungarian-Romanian relations (CAW-WBH I.301.8.652/2 pp. 31-32, catalogue 6797)

Status: read in part (`72 / 135 = 53.33%` exact cipher words deducting all open-code and Grade-C holes; `72 / 86 = 83.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 11.74` key-permutation and `z = 12.11` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 31-32 (Ew/4 No. 6802/II, disp. 6802/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=31
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Budapest`, `1920-02-15`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3576): 0-9 -> 4827605193 (fit score 510.60, margin 263.25); Part 2 (switch 0000): 0-9 -> 2970841536 (fit score 265.60, margin 114.41)
- **Measured length:** `191` four-digit groups (`179` distinct), `189` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na tamt. nr [...] [...] z [...]-go stycznia [...]. Na podstaw[i]e now[go] [...]u jazdy [...]ów, będzie Budapeszt otrzym[...] poczt[ę] 2 razy w [...]u [...] [...] bezpośrednio i [...] po[...]o przez [...]. Przeznacz[y]wanie naszej poczty [...]y[m] nie[...]e. Rzeczy ważn i [...] będzie [...] komunikować [...] [...]. Z powodu brak [...]ych [...]ów odkrywanie [...]ny[ch] naszej [...]i i [...] zamiarów [...]y wojskow[j] w stosunku do Ro[s]ji jest niewsk[az]an. [...]tedula. [...]e [...]nie sobie sytuaci [...] wojskow[e]j byłoby wsk[az]an[...] Rumunj jest [...] [...]ence[m] i w naszy[m] [...]ie [...]y[...]e z nia [...][ch] stosunków, [...]nie wiadomości o [...][...] się [...][...] do [...], tem [...] że dowództwo węgier [...][...][...]on [...][...] rumuńsk[...].

### English Translation (`translation.md`)

> In reply to your No. [...] of [15] January. Under the new [schedule] of [courier] runs, Budapest will receive mail twice a [month], [once] directly and [once] indirectly via [Vienna/Prague]. Assigning our mail to [foreign couriers] is im[possible]. Important and [urgent] matters will be communicated [by telegraph]. For lack of [concrete foundations], disclosing the [guidelines] of our [policy] and [our] military intentions toward Russia is inadvisable. [Null: ntedula]. [Mutual] [clarification] of the military situation would be advisable; Romania is an [ally] [...] and it lies in our [interest] to [maintain good] relations with her, [...] especially as the Hungarian command [...] Romanian [...].

## 3. Cryptanalytic & Historical Notes

Two-part Polish General Staff Kod St I 4-digit Hughes telegram Ew/4 No. 6802/II (15 February 1920, with internal key switch 0000; Part 2 shares digit permutation 2970841536 with cat 6804) to the Polish Military Attaché in Budapest announcing a twice-monthly diplomatic courier schedule, warning against disclosing Polish military intentions toward Russia, and advising caution regarding Romania and the Hungarian military command.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no6802`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no6802 --check`: `72/86` valued words exact (`83.7%`), `63` total holes (including `49` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no6802`: evaluated on Polish reading with English translation
- `targets/kodst1920no6802/control.py`: 5,000 random 10-digit keys (`z = 11.74`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 12.11`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Cross-checked all 191 groups against the Hughes telegraph strip on p.32 (header: '.+ warszawy sztbgn 2001,-232,-15./2,-12.-20= budapest attache militaire polonais .= nacz dow ew /4 no 6802/ rzym 2 z dnia 15 lutego 1920') — read: as typed/inked on archival sheet; checked: image, decode.
- 0861 (row 5 col 4): leading '0' has a purple ink mark on strip p.32; clearly '0861' on p.31 — read: as typed/inked on archival sheet; checked: image, decode.
- 6410 (row 11 col 6): faint first digit on strip p.32 (looks superficially like '5410'), clearly '6410' on p.31 — read: as typed/inked on archival sheet; checked: image, decode.
- 9293 (row 15 col 1): top of leading '9' is slightly flat/faint on p.31; confirmed as '9293' by strip p.32 — read: as typed/inked on archival sheet; checked: image, decode.
- 0082 (row 16 col 2): smudge over 2nd digit on strip p.32; clearly '0082' on p.31 — read: as typed/inked on archival sheet; checked: image, decode.
- Note blank spacing between 1167 and 8153 on strip p.32 (row 14 col 9-10) is a paste/operator gap with no missing group — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 63 bracketed or open hole(s) (49 unvalued/Grade-C Kod St I code spans [...] and 14 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/4 No. 6802/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/4 No. 6802/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `49` open-code spans.
