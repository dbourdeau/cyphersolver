# PRIOR ART: morganmary1586 (Thomas Morgan to Mary Queen of Scots, 21 Mar 1586; TNA SP 53/17 nos. 32-33; DECODE R3884, R3886; key leaf SP 53/22 f. 43, R3949), v1.0, 25 Dec 2026

Checks made 25 Dec 2026 by Claude agents (Opus 5.5), in four passes, each stamped when made (`verification/`). Our own Zenodo deposits never count as a catch. Test for NOT FIRST: a published, human, line-by-line comparison of this cipher against its decipherment. The full records are in `prior_art/`:

1. `prior_art/PRIOR_ART_MQSCMP02_v1.0.md` (03:49Z): Boyd VIII no. 305, Tomokiyo, Zenodo, GitHub, Cyphersolver clone, Lasry et al. 2023.
2. `prior_art/PRIOR_ART_MQSCMP02b_v1.0.md` (about 03:56Z): Pollen 1922, Hicks 1964 (search-inside), Boyd VIII p. 266, Murdin 1759 pp. 481-503, Cecil Papers III no. 260.
3. `prior_art/OUTSIDE_CHECK_01_v1.0.md` (04:52:35Z): an independent open-web literature search by a separate Claude account and project, run blind to this one (model Fable). Not a non-Anthropic check.
4. `prior_art/PRIOR_ART_FILINGDAY_v1.0.md` (05:04:54Z): filing-day re-check of Zenodo (API, explicit AND, positive control), Cyphersolver issues, PRs and code, and upstream targets/.

## Verdict

1. **The text is not new.** Phelippes deciphered the letter in 1586 (interlinear on no. 32; fair copy no. 33). Murdin (1759) prints it in full from the Hatfield copy, headed "Ultimo Martii, 1586". Boyd (1914) calendars it as CSP Scotland VIII no. 305. Thorpe (1858) lists nos. 32-33.
2. **The key is not new in substance.** The key leaf SP 53/22 f. 43 survives and Tomokiyo names it as the key of no. 32 ("Interlined decipherment (deciphering worksheet?). The key is SP53/22 f.43"). We add the key in machine-readable form, frozen and measured.
3. **The comparison appears new.** No published, human, line-by-line comparison of the cipher against its decipherment was found. Pollen (1922, pp. lv-lvi) says only, in general, that he re-deciphered "many" of Phelippes's deciphers and found him faithful "in all essential matters"; he does not print or discuss this letter. Tomokiyo matches no. 32 to its key and to no. 33 with no word-by-word check.
4. **The two omissions appear unnoted.** No published note of the missing "alredy" or "majesty's" was found. Both printed witnesses lack them: Murdin p. 488, "I have given him some Addresse how to establish his Acquayntance with the sayd Embassador, and further offred him to make the same the stronger by your Frendes oute of these Partes"; Boyd VIII p. 266, "I have given him information how to establish acquaintance with the said ambassador" (the "further offred" sentence is left out).
5. Lead, not a find.

## Filing-day re-check (25 Dec 2026, about 04:58-05:04Z)

1. Zenodo API (Chrome, same-origin fetch, explicit AND). Positive control `Mary AND Queen AND Scots AND cipher` = 3 hits. Nine queries on Morgan, Phelippes, SP 53/17, the record numbers and the Howard sentence: no record on this letter except our own deposits 25586182 (Ligons 1577) and 25586342 (Englefield), which do not count.
2. Cyphersolver PRs and issues (GitHub search): `"SP 53/17"` 0 PRs, 0 issues; `Morgan` 6 PRs (positive control: #1476, morganpercy1577, a different letter of 1577) and 6 issues, none on this letter.
3. Cyphersolver code search (13 queries): hits only in Paget vetting notes, the Gifford sweep and a Naples prior-art return; targets/sp53 covers SP 53/16 nos. 78-79 and SP 53/22 f. 52 only. Upstream main 2299ce3 has no target for this letter.
4. Cryptiana mary.htm: not re-checked on filing day (the site was refused in Chrome); read earlier the same day by passes 1 and 3.

## Gaps (open, not blockers to a lead)

1. Boyd, CSP Scotland viii, under 21 March 1586: read only in our local OCR; the outside check could not reach it (BHO subscription). Pollen warns Boyd abridges some Morgan letters.
2. Hicks, An Elizabethan Problem (1964): search-inside only (quotes from the calendar at scan pp. 184, 204; no comparison); the outside check could not read it. His articles in The Month and Studies: not read.
3. Hatfield, Cecil Papers 164/30-40 (the copy behind Murdin): not seen. It would show whether the Hatfield copy descends from the fair copy.
4. Alford, The Watchers (notes only read; they cite SP 53/17/33 with the Hatfield copies and Murdin, no comment on differences); Bossy, Under the Molehill; Akkerman and Langman, Spycraft (2024): not read.
5. No non-Anthropic prior-art check.

AI-checked; no person has checked this by hand.
