# Michał Jan Borch to Chancellor Jan Jędrzej Józef Borch (7 August [1778]) - Catalogue #4555

Status: read in part (round 25 of 8 Dec 2026, after the check on the facsimile: 250 of 272 cipher words read, 0.919; 588=ep from the gloss on the 1777 letter gives *excepté*; the 15 open codes and 5 encipherer's slips have no key material left to try. Written up: docs/borch1778b.html, linked with borch1778, same key.)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Provenance Disclosure
Pages `633-634` (`rkps 90, fols. 345r-v`) were previously rendered and transcribed as the H2 sibling test in `borch1778` (Catalogue `#4554`). Because the pages were already viewed there, no retroactive holdout freeze was created for `borch1778b`. No published decipherment of `fols. 345r-v` appears in Kurkowski (2021, *Analecta* XXX/2), AGAD *Miscellanea* t. 24, Noyes (2021, *BJAH* 22), DECODE, or Cryptiana.

## Sibling Key, 7-Prefix Null Family, and Extensions
1. **7-prefix null family (`7`, `70..79`, `700..799`):** Zero codes in `borch1778` `key.tsv` start with digit `7`. In `#4555`, 72 tokens across 32 distinct `7`-prefixed numbers occur inside or between intact French words as *non-valeurs* (e.g., `par-[756.78]-ler`, `malg-[700.749]-re`, `depense-[74.736]-r`, `s-[701.7]-ommes`, `beauco-[71]-up`, `no-[798.70.71]-us`, `no-[79.7]-us`). In a 9,999-control frequency-matched permutation test against `fr.json.gz`, treating the 32 `7`-prefixed types as nulls yields `0.9944` lexicon coverage under shared key v3 vs control mean `0.972` (`sd = 0.0088`, `z = 2.55`, `p_emp = 0.0005`); under the pure pre-frozen `#4554` key (`key_v2.tsv`, zero `#4555` fitting), it yields `0.9658` vs control mean `0.9487` (`sd = 0.0111`, `z = 1.56`, `p_emp = 0.0539`).
2. **Same-codex 22 July 1777 crib (`rkps 90, pp. 518-519`):** Direct visual inspection confirmed contemporary interlinear glosses `314 = Monsieur` (`p. 518 L04`), `662 = gi` (`p. 518 L05`), and `526 = h` (`p. 519 L08`).
3. **Eight sibling key corrections exposed by `#4555`:** Cross-letter alignment corrected four misassignments and upgraded four truncated values in `borch1778`: `668 = bo` (6x across `#4554+#4555`), `631 = hu` (2x: *hussards*, *humiliation*), `516 = he` (6x), `526 = h` (3x), `25 = ou` (9/9 across `#4554+#4555`: *toujours, souvent, pourra, prouvera, nous, ouvert, d'etourdi, ou*), `64 = ja` (5/5: *jamais, deja, vojage, j'avais*), `624 = ci` (4/4, adjacent to `623 = co`: *ici*), and `148 = a` (7/7: *qu'il nous a ete* and 6x in `#4554`).
4. **Multi-attested (`n >= 2`) extensions:** `580 = ar` (4x), `95 = argent` (3x), `135 = or` (3x), `645 = ex` (2x), `806 = pere` (2x, alphabetical `804 < 806 < 811`), `961 = qui` (3x across `#4554+#4555`), `963 = quel` (2x, `962 < 963`), `362 = jour` (3x across `#4554+#4555`), `695 = fait` (2x across `#4554+#4555`), and `663 = nu` (2x in `#4555`).
5. **Cursive numeral codewords (`Xe`, `far.`, `Mo. qual.`, `Lan qual.`, `pal.`):** Borch uses cursive Latin/French-like syllables for numerals: `Xe = un` (`1`, `n = 2` cross-letter match: `#4554 p585_L01` *J'ai fait `xe` [un] coup d'etat* and `#4555 p634_L18` *pour `Xe`-`14` [un-e] chambre*) and `far. = deux` (`2`, `n = 2` in `#4555`: *dans `far.` [deux] mois et demi*, *chambre a `far.` [deux] lits*). None appear glossed on `pp. 518-519`. All five cursive codewords remain consistently tagged in `{...}` in `transcription_v1.txt` and `reading.md` so `14 = e` aligns directly after `{Xe}` without forcing `[une]` in `replay.tsv`.

## Historical Origin and Catalogue Correction (`Monsieur [H]ennin`)
On `p633_L20-L21`, `314. 591. 518. 504. [797.7] 645. 130. [79.7] 588. 851` decodes mechanically as `monsieur en-n-in ex-c-[?588]-te` (*Monsieur [H]ennin exc[?588]te*). **Pierre-Michel Hennin (1728-1807)** served as French Resident in Warsaw (`1752-1764`), French Resident in **Geneva** (`1765-March 1778`), and First Clerk of Foreign Affairs at **Versailles** from spring `1778`. Although the 19th-century archival wrapper (`p. 572`) filed this undated `"Du 7. Aout."` leaf under August 1778 Rome (`z Rzymu: ... 5 VIII, 7 VIII (szyfr.)`), a letter quoting prices in **`francs de France`** and naming Hennin as Borch's sole local acquaintance is a strong hypothesis for **Geneva, August 1774** (roughly two and a half months after leaving Krakow) rather than Rome.

## Validation Summary
- **`docs/_validate.py` (shared key v3, `fr-modern`):** `677` tokens, `151` types, score `-1.895`, random keys `z = 14.2`, shuffled refit `z = 41.5`, verdict **`pass`** (`--control` fails/underdetermined).
- **`docs/_validate.py` (sibling-only 155 codes + 7-prefix nulls, zero `#4555`-fitted letter codes):** passes independently (`z = 18.1`, see `validation_sibling_only.tsv`).
- **`docs/_check_reading.py`:** `readable` (`fr`, `shape = reading`).
- **`docs/_replay.py --check`:** `244/250` exact (`97.6%`, `98.0%` with `i/y`), `5` marked, `0` unmarked (`reproduces`).

## Maintainer review (8 Dec 2026)
- **Was the key fitted on the text it is tested on?** In part. Of the 695 groups, 551 carry values unchanged from `borch1778/verification/key_v2.tsv`, frozen under an RFC 3161 stamp before these pages were transcribed (holdout H2 in `borch1778`); 122 depend on values chosen on this letter: the 72 nulls of the 7-prefix family, 29 groups whose sibling value was corrected, 21 groups of new codes (580, 95, 135, 645, 806, 963, 663 and others); 4 come from the 1777 crib (314, 662); 18 are unvalued. The nine corrections are shared with the sibling (*Hussards*, *lui a refusé*, *parlé à la Reine*, *c'est-à-dire*, *ici*, *petite boete*, *retenu un moment*), and they are now applied there too. The nulls and new codes rest on this letter alone. The frozen key by itself covered 579/695 groups (83.3%) and H2 was NOT VALIDATED at its pre-set bar; the earlier 97.41% figure was measured with the fitted key and counted groups. The "sibling-only" `_validate.py` run (z 18.1) used the frozen key plus the 7-prefix nulls, which were fitted here.
- **Key.** Five review corrections, each from two to five contexts across both letters, applied to both: 10=o (distinctio-ns, enfin o-n, risqu-o-ns), 12=jo (jo-uissant, ma-jo-r, cinquante jo-urs), 189=y (qu'il y a, logement y est, pa-y-ons, pa-y-er, m'envo-y-er), 505=os (v-os nouvelles, p-os-sible), 651=lui (les lui a refusé, la lui a donné, au devant de lui). `key.tsv` is identical in both folders. `decode_v2.txt` is the mechanical decode with it; `decode_v1.txt` is kept.
- **Reading.** Brackets removed where the key gives the word as written (*risquons*, *possible*, *il y a*, *y*, *payons*, *payer*, *exorbitament*, the name *Ennin*); spelling as written, stated in the header. Replay: reproduces, every difference marked. Word share: 249 cipher words, 23 holes, 0.915 (partial).
- `docs/_validate.py` with the revised key: 677 tokens, -1.895, random keys z 14.2, shuffled refit z 41.5: pass.
- The null permutation test discrepancy (0.9906 vs 0.9935) is reconciled in Stage 08 below.
- The dating to Geneva, August 1774 (prices in *francs de France*, *Monsieur Ennin* as Pierre-Michel Hennin) is recorded as a hypothesis.

## Stage 08 image audit and null-test reconciliation (8 Dec 2026)
- **15x visual check of all 5 marked places (contributor's proof sheet `reports/FIVE_MARKED_AND_BLOTS_15X.png`, not submitted):** All 5 groups are written in crisp, unblotted ink on `pp. 633-634` (authorial orthography or enciphering slips, zero transcription errors):
  1. `patern[elle]` (`p633_L03` tok 10-16: `801. 851. 2. [73. 745]. 518. 250.` = `pa-te-r-n-les`): `250` (`les`) is clearly written before null `7`; Borch omitted medial `-el-` and used word-code `250 = les` rebus-style for `-le/-elle`.
  2. `[dents]` (`p633_L13` tok 5-8: `184. 591. 83. 14.` = `d-en-s-e` before `842.` = `si`): crisp ink; `184.591.83` = `dens` (standard 18th-c. plural without `t`, cf. `di-a-ma-n-s` twice in `#4554 p588`), followed by `14` (`e`) as a mute final `-e` or phonetic `e[t]`.
  3. `[ou]` (`p633_L17` tok 11: `70. 242. 543.` = `on du [moins]`): crisp `242.` (`on`, not `25`/`505`); authorial `u`/`n` minim slip (*ou* -> *on*).
  4. `p[a]raîtra` (`p634_L02` tok 9-13: `59. 2. 69. 88. 826.` = `p-r-ai-t-ra`): crisp `59. 2.` (`p-r` instead of `801. 2.` `pa-r`); authorial vowel syncope (*p'raîtra*).
  5. `[besoin]` (`p634_L13` tok 1-3: `688. 843. 38.` = `be-so-ju`): crisp `38.` (`ju`); authorial key-table lookup slip between cursive minim lookalikes `ju` (`38`) and `in` (`504`).
- **7-prefix null permutation test reconciliation (`9,999` frequency-matched controls against `fr.json.gz`):**
  - Stage 05 (before `25/64/624/148` upgrades): `0.9906` vs `0.9679` (`z = 2.51`, `p_emp = 0.0012`).
  - Stage 07 (after `25/64/624/148` upgrades): `0.9935` vs `0.9710` (`z = 2.57`, `p_emp = 0.0005`).
  - Stage 08 shared key v3 (`#1505` merged `key.tsv`): `0.9944` vs `0.972` (`sd = 0.0088`, `z = 2.55`, `4/9,999`, `p_emp = 0.0005`).
  - Stage 08 pure pre-frozen `#4554` key ONLY (`borch1778/verification/key_v2.tsv`, `551` unchanged groups, zero `#4555` fitting): `0.9658` vs `0.9487` (`sd = 0.0111`, `z = 1.56`, `538/9,999`, `p_emp = 0.0539`).

## Maintainer review, round 24 (8 Dec 2026, PR #1511)
- **Count.** Unchanged by the PR: 249 cipher words, 23 holes (18 unvalued groups of 16 codes, 5 marked places), 0.915 (`v10_relabel.measure_detail`): read in part. Replay: reproduces, every difference marked. The shared key changes of PR #1511 (9, 424, 653) do not occur in this letter.
- **Images.** The contributor reports the 5 marked places and 12 blotted or smudged groups checked on the images (Transcription doubts below); the proof sheet was not submitted and the maintainer could not open the scans in this session, so the check is the contributor's. The 5 marked places are now classed as encipherer's slips (blocker no-key-material: no clear copy of this letter is known).
- **Null test.** The three coverage figures (Stage 05 0.9906, Stage 07 0.9935, shared key v3 0.9944) are now explained by the key version used. The script that produced them is not in the repository, so they were not rerun here. The useful figure is the frozen key alone: 0.9658 against a control mean of 0.9487 (z 1.56, p 0.054), which does not separate the 7-prefix null hypothesis from chance; the nulls rest on how the text reads with them, not on this test. The Stage 05 control figures given now (mean 0.9679, z 2.51, p 0.0012) differ from those first reported (mean 0.971, z 2.57, p 0.0005).
- **Unvalued codes.** Several have an obvious sense from context (*arrivé à [?458]* a place, twice; *[?642]ons dépensé* av; *Orl[?598]ski* ow; *ét[?596]* at; *de [?110]* a meal); a value fitted from one context would still count as a hole, so they stay open.
- **One key, two folders.** This letter and borch1778 share one key; the write-up should present them together or link them as the same key.

## Maintainer review, round 25 (8 Dec 2026): the facsimile
- **Images.** pp. 633-634 extracted from the Ossolineum PDF (see borch1778 NOTES, round 25) and compared line by line with `transcription_v1.txt`: no digit changed. The five marked places are written as transcribed (`250` after 801.851.2.73.745.518 on p633_L03; `184.591.83.14` on L13; `242` on L17; `59.2.69.88.826` on p634_L02; `38` on L13, plain). The blotted groups of the doubts list are as read; two more noted below (p634_L07 `603`, p634_L13 tok 7). The open codes are written as transcribed (139 rather than 129 on p633_L20; 87, 458, 558, 946, 642, 498, 392, 598, 120, 109, 190, 110, 596, 169 plain).
- **1777 crib.** The interlinear glosses of the 22 July 1777 letter (rkps 90 pp. 518-519) read for the open codes: 588 is glossed *ep* (p. 519, `668.14.588.10.823.14` glossed *bo e ep o qu e*), which gives *Monsieur Ennin exc-ep-té*, *excepté*; added to the shared `key.tsv` and applied (`decode_v2.txt`, `reading.md`, `validation.tsv`). None of the other open codes occurs on pp. 518-519.
- **Count.** 272 cipher words, 22 holes (17 unvalued groups of 15 codes, 5 supplied words or letters), 250 read, 0.919 (`v10_relabel.measure_detail`; the round-24 "249 cipher words" counted the words read). Replay: reproduces, every difference marked. `docs/_validate.py`: 678 read tokens, -1.894, random keys z 13.7, shuffled refit z 28.2, pass.
- **Outcome.** Read in part. The open codes have no key material left (no key sheet; the crib exhausted; all of them lie outside the alphabetical run 680-910), and the five slips have no clear copy: every gap is blocked from outside. Several codes have an obvious sense (*arrivé à [?458]* a place, twice; *[?642]ons dépensé*; *Orl[?598]ski*; *ét[?596]*), which would still count as holes.

## Transcription doubts
- `[1]22` (`p633_L04` tok 9) - read: `122` (`m` in *manquer*); checked: image, decode, transcription; 15x crop shows opaque vertical ink blot hiding initial digit `1` before crisp `22.` (zero-context passes read `822`; settled by `22.` + French context).
- `[8]3` (`p633_L09` tok 4) - read: `83` (`s` in *souvent*); checked: image, decode, transcription; 15x crop shows opaque triangular ink blot hiding initial digit `8` before visible `3.` (settled by `3.` + French context).
- `6[3]0` (`p634_L08` tok 10) - read: `630` (`no` in *nous*); checked: image, decode, transcription; 15x crop shows opaque ink blot hiding middle digit `3` between visible `6` and `0.` (Pass A read `600`, Pass B read `680`; settled by flanking digits + French context).
- `6[86]` (`p634_L09` tok 10) - read: `686` (`et` in *l'être*); checked: image, decode, transcription; 15x crop shows large opaque ink blot hiding digits 2-3 after visible `6` before `828.` (zero-context passes left `6??`; settled by initial `6` + French context).
- `668` (`p633_L03` tok 7) - read: `668` (`bo` in *bonté*); checked: image, decode, transcription; minor ink blot on middle `6`, legible at 15x and matching `p633_L25`, `p634_L11`, `p634_L14`.
- `518` (`p633_L05` tok 3) - read: `518` (`n` in *continué*); checked: image, decode, transcription; minor ink blot below baseline, all three digits crisp at 15x.
- `15` and `868` (`p633_L08` tok 7 and tok 11) - read: `15` (`g` in *malgré*) and `868` (`un` in *une*); checked: image, decode, transcription; minor smudges, both digits crisp at 15x (correcting `holdout_v2`'s `668` to `868`).
- `582. 895.` (`p634_L02` tok 6-7) - read: `582` (`il`) and `895` (`vo`); checked: image, decode, transcription; high curved top stroke on `5` (Pass A read `982`), confirmed `582` at 15x.
- `518` (`p634_L03` tok 6) - read: `518` (`n` in *étonnant*); checked: image, decode, transcription; heavy pen overwrite on `8`, legible as `518` at 15x.
- `634` (`p634_L05` tok 3) - read: `634` (`ca` in *ducats*); checked: image, decode, transcription; 15x crop confirms `3` in middle digit (Pass A read `694`, Pass B read `654`).
- `538` (`p634_L06` tok 9) - read: `538` (`ie` in *envoier*); checked: image, decode, transcription; 15x crop confirms closed `8` (Pass A read `536`, Pass B read `538`).
- `38` (`p634_L13` tok 3) - read: `38` (`ju` written for *in* in *besoin*); checked: image, decode, transcription; 15x crop confirms crisp, unblotted `38.` in the ink.
- `[del 682]` (`p634_L20` between `881` and `683`) - read: deleted `682` (omitted); checked: image, decode, transcription; 15x crop shows author's horizontal strike-through before `683`.

- `26` (`p634_L13` tok 7) - read: `26` (`a` in *qu'il y a*); checked: image, decode, transcription; the second digit is crossed by the descender of 591 in the line above, so a 0 is not excluded on the image; 26=a gives the sense, and 20 (open in borch1778, *sans qu[20]*, probably *quoi*) does not.
- `603` (`p634_L07` tok 7) - read: `603` (`av` in *avons*); checked: image, decode, transcription; an ink blot covers the foot of the 3, the 60 is plain; 603=av gives *nous avons été*.

## Remaining gaps
- 15 unvalued codes (17 groups: 458 and 190 twice, 87, 558, 946, 139, 642, 498, 392, 598, 120, 109, 110, 596, 169) - blocker: no-key-material; no key sheet survives; the 1777 interlinear glosses (pp. 518-519), read on the facsimile in round 25, gloss 588 (now applied) and none of these; all of them lie outside the alphabetical run 680-910.
- 5 supplied words or letters: *patern[elle]* (key *paternles*), *[dents]* (key *dense*), *[ou]* (key *on*), *p[a]raîtra*, *[besoin]* (38=ju written for *in*) - blocker: no-key-material; encipherer's slips, seen as written on the facsimile in round 25; no clear copy of the letter is known.

## Escalation
- [x] siblings - applied `borch1778` (`#4554`) key and checked adjacent `pp. 629-632` (5 Aug 1778 Rome) and `pp. 635-636` (30 Aug 1778 Siena).
- [x] clear-pages - verified `pp. 633-634` is self-contained with no separate wrapper or contemporary decipherment.
- [x] known-keys - checked same-codex 22 July 1777 interlinear crib (`pp. 518-519`), directly confirming `314=Monsieur`, `662=gi`, and `526=h`.
- [x] print - searched Kurkowski (2021), AGAD *Miscellanea* t. 24, and Noyes (2021) for August 1774-1778 itinerary, Hennin, and Orłowski context.
- [x] key-rebuild - identified 7-prefix null family, corrected sibling codes (shared key v3), and extended 10 multi-attested (`n >= 2`) codes.
- [x] retry - re-evaluated all 695 tokens and left all 18 unconfirmed open tokens visibly marked `[?code]`.
- [x] review 8 Dec 2026: image check of the 5 marked places and of all 12 blotted/smudged groups listed under Transcription doubts completed at 15x zoom (outside-bundle proof sheet `reports/FIVE_MARKED_AND_BLOTS_15X.png`).
- [x] review 8 Dec 2026, round 25: pp. 633-634 and the 1777 crib glosses checked on the facsimile; 588=ep from the crib.

## Round 27 (9 Dec 2026): the father's letter
- The father's letter of 8 June 1777 in the same key (`borch1777`, catalogue 4567, issue #1549 by CraigVG) has 946 where *prison* fits (*on vous fera encofrer da[?118]s une [?946] secrète*), as it does here (*nous risquons la [?946]*). Two contexts and no gloss: kept a hole in both, as for the other open codes. Nothing else in this folder changed.
