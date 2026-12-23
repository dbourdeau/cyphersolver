# Consul J. A. Molinari's letters from Tunis, 1764-1770: a French 3-digit code run together with nulls 0 and 9 (Riksarkivet R0003585, lead 2260)

Status: read (from the period decipherment)

Stockholm, Riksarkivet, *Diplomatica Turcica, bihang Tunisica*, SE/RA/2119/2119.7/2 (image series R0003585, Public Domain
Mark), letters of the Swedish consul Johan Adam Molinari at Tunis. Lead 2260 was closed by vetting on 6 Nov 2026 as read:
Molinari's nine cipher letters (Sept 1764 to July 1765, July 1770) were each sent twice, at least one copy of each carries
an interlinear French decipherment (glossed pages 11-12, 62, 64, 70-71, 107-114, 116-119, 132-134, 139-141, 149-150,
155-156, 172, 363-364), and the bare pages are the undeciphered duplicates.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1560, 9 Dec 2026**, Zenodo 10.5281/zenodo.25002876
(downloaded 9 Dec 2026, SHA256SUMS checked; PDF report not copied). Files in `contributor_kvant/` (D/ = his adjudicated
transcription of 19 crops, gloss and digits per line).

## His result

- Three-digit groups [1-6][1-9][1-7] (plus 698 and 255 as markers), run together, with single digits 0 and 9 inserted
  freely as nulls between groups; shown by comparing the original 00364R with the chancery duplicate 00366R (7 July 1770),
  where 0 and 9 are dropped, added or swapped without changing a code.
- 289 values rebuilt by EM from the glossed lines with no manual seed; glossed page 00172 held out: SM 0.9441 against its
  gloss, z +20.28.
- The "bare" bottom rows of 00364R, 00150L, 00156L, 00133R decode as the continuation of the gloss above (the gloss is
  written tighter than the digits), not separate messages.
- **Correction of the gloss of 7 July 1770** (00364R line 10, and the duplicate 00366R): the clerk wrote *et que le Bey
  manque d'autorité*; the codes 142 673 123 331 155 517 384 594 557 617 665 364 275 give *et que le Bey a toute
  l'autorité*.

## Checked here (round 28, 9 Dec 2026)

- Nothing replayed: the decode needs his segmentation with the nulls, and the files were filed as sent.
- The correction rests on rebuilt values, three of them below certainty in his own table (384 to 0.99, 594 ut 0.86, 557 e
  0.86); 665 *autori* is attested twice on 00149 by his record. The codes as listed hold no group for *manque*, which
  supports him if the transcription of that line is right. Not checked on the image here.
- His note that the Salé code of Wulf and Wenström (leads 2314, 2366) is a different system is right (`targets/wulf1765`).

Outcome so far: **read from existing decipherment** (every letter has a glossed copy), key rebuilt (partial); class not
read here until the glosses are filed as readings and counted.

## Round 31 (9 Dec 2026): replay and the image check

- **Replay with the null rule, own code** (`replay/replay_nulls.py`, output `replay/replay_nulls.out`; his
  `tunis_1765.py` not run). Codes start with 1-6, so at each boundary a 0 or a 9 is a null and the next three digits
  are a code; the segmentation is then fixed, with no choice left. His key on his 19 files: 4,182 codes (his 3,108 are
  those in his aligned sub-blocks); on the glossed pages the decode against the gloss of the same page scores SequenceMatcher 0.87-0.97 (00062R
  0.971, 00133R 0.940, 00155R 0.942, his held-out 00172L/R 0.917 and 0.928, 00364L 0.851), lower on 00364R (0.749)
  and 00150L (0.414), where the gloss stops before the digits do (his line-lag finding). The bare duplicates 00138L,
  00153L, 00158L, 00366R score 0 (no gloss on them). Only 2-9 codes a page lack a value. His figures are reproduced
  in kind.
- **The correction of 7 July 1770 checked on the image** (00364R, IIIF region at full resolution): the last row ends
  `...275,0142,673,123,331,155,517,384,594,557,617,665,364,275`, exactly his digits (the 0 before 142 a null). With his
  values that is *et que le Bey a toute l'autorité*; the gloss above the cipher ends *et que le Bey manque d'autorité*.
  The row itself is not glossed (the gloss runs ahead of the cipher), so the clerk's *manque d'autorité* is his
  rendering of this row. 00366R (the duplicate) was not opened here. The values 384 *to*, 594 *ut*, 557 *e* are
  rebuilt (his confidence 0.99, 0.86, 0.86), so the correction rests on his key, not on a key of the time.
- **Not done this round:** the glosses of the glossed pages he did not transcribe (11-12, 64, 70-71, 107, 109-114,
  116-119, 132, 139-141, by the vetting list) and the count of the glosses he did transcribe. The target therefore
  stays in progress.

## Round 37 (10 Dec 2026): the duplicate of the corrected row, and the first glosses filed as a reading

- **00366R row 10 checked on the image** (the chancery duplicate of 7 July 1770; IIIF region 2800,2140,1800,140 at full
  resolution): `3141372765572750142673123331155517384594557617665364902757860.`, exactly his digits. So
  `...142 673 123 331 155 517 384 594 557 617 665 364 [9 0] 275 [7860]`: the three rebuilt groups of the correction
  (384, 594, 557) stand on both copies, and the duplicate is not a second, different text. Confirmed.
- **The gloss of 00011-00012 transcribed** (`reading/glosses_00011_00012.txt`: 00011 left foot, 00011 right, 00012 left;
  28 gloss lines). The passage: the Dey, out of regard for the Sultan's mediation, has ordered his corsairs to treat
  Swedish ships as friends, will free the 7 Swedish slaves and renounce further claims, hoping the King will remember
  his sacrifice and the presents once promised; Molinari calls him extremely avaricious, all to satisfy the Algerians'
  greed for gold; replies to the Porte, to the envoy and to the King are agreed. Two doubtful words (00012L line 5,
  *[traiter?] en [païs?] cy haut à la main*). The bare last rows of 00011R and 00012L are the end of the glossed text
  (his line-lag finding), not checked here.
- **The glosses counted as the reading** (`reading/count_glosses.py`, output `reading/gloss_counts.json`; a word is a
  run of letters, an elided *qu'*, *l'*, *d'* counts as a word): his 15 glossed pages (column *klartext* of his files)
  and the three here give **2,009 gloss words, all read** (none marked illegible in either source). The 7 July 1770
  gloss of 00364R counts as written, with the clerk's *manque d'autorité* where the cipher has *a toute l'autorité*.
  This is a count by glossed page, not yet by letter: the glosses of 64, 70-71, 107, 109-110, 116-119, 132 and 139-141
  are still to be transcribed (111-114, docketed as the duplicate, repeat the letter of 107-110 from the same opening
  and are not needed for the count). The target stays **in progress**.

## Round 38 (13 Dec 2026): the remaining glosses transcribed and the reading counted by letter

Contributed by William L. L. Williams V (GitHub willwilliams111), transcription with Google Gemini, checked with Claude.

- **Glosses transcribed** from the lbiiif images: 00070L-00071L, 00107R, 00109L-00110R, 00116L-00119L, 00139R-00141L,
  and one gloss line at the foot of 00363R not in his files (*Il avoit eloigné tout le monde, Ses deux beaux fils
  seulement etant*, running on into his 00364L line 1). Files `reading/glosses_00070_00071.txt`,
  `glosses_00107_00109_00110.txt`, `glosses_00116_00117.txt`, `glosses_00118_00119.txt`, `glosses_00139_00141.txt`,
  `glosses_00363.txt`.
- **00064R** is a glossed duplicate of 00062R (22 Jan 1765, same nine lines), filed as `reading/duplicate_00064.txt` and
  not counted. Its line 8 has *à 8000* where his 00062R has *3000*; on the image of 00064R the figure is 8000 (00062R not
  re-opened here).
- **00132R** carries no gloss: clear text ending in Molinari's lead-in and one unglossed digit row; the gloss of that
  letter starts on 00133L.
- **Grouped by letter**, 11 cipher letters (6 Sept 1764 to 8 July 1765, and 7 July 1770), from the dates on the opening
  and closing folios (`LETTERS` in `reading/count_glosses.py`); the vetting note's "nine letters" undercounts.
- **Count** (`python3 reading/count_glosses.py`, output `reading/gloss_counts.json`; same word rule as round 37):
  **4,383 gloss words on 38 glossed pages, all read** (2,009 before). Not counted: the bare duplicates 00138L, 00153L,
  00158L, 00366R and the glossed duplicates 00064R and 00111-00114.
- **Checked on the image here** (IIIF at 3000 px): 00363R foot (the new line, exact), 00070L lines 1-7, 00064R lines 3-9
  (*8000* confirmed), 00110L lines 1-7, 00118L lines 9-14 (*[Isma?] Bey*: the clerk wrote *Isma*), 00116L lines 1-5,
  00140L lines 5-13 (*ni en permettre à*, *en* above the line, as transcribed), 00107R lines 1-3: every line checked
  agrees word for word, and each new gloss file has at least one page checked. The other new lines were not re-read here. The new glosses were not checked against his key (no digits transcribed for these pages).

## Next steps

- Compiled all 11 letters (38 glossed pages, 4,383/4,383 words) verbatim into flowing French prose (`reading/reading.md`, `_check_reading.py` clean share `0.886`, 310/350 sentences) and full English translation (`reading/translation_en.md`), 22 Dec 2026; `reading_review` left open for maintainer grading.
- Optional: decode the cipher rows of the new pages with his key as a second check of the transcribed glosses.

## Remaining gaps

None. The digit row at the foot of 00132_R was listed here as unglossed. Its gloss is the line written above it, *Ce qui donne, Monseigneur, un peu plus à penser* (read on the image in the review of PR #3134, 22 Dec 2026; the key gives the same words). It opens Letter 6. With it: 4,392 gloss words, 5 of them then doubtful in brackets; all five were settled at the write-up of 22 Dec 2026 (below). `reading/count_glosses.py` does not count these 9 words.

## Escalation

- [x] siblings: the duplicate copies of each letter are in the volume; 00364R/00366R compared by him.
- [x] clear-pages: the glossed copies are the decipherment.
- [x] known-keys: none needed, the glosses give the text; the tables of wulf1765 and stauden1775 are different systems.
- [x] print: web search of 22 Dec 2026: no edition of the letters found. Mehdi Jerad has an article (2023, Qatar University repository, https://qspace.qu.edu.qa/handle/10576/42159) on the Swedish right to fly the flag at Tunis, 1764-1778, based mainly on Molinari's correspondence; not read here, so whether it quotes these letters is not known.
- [n/a] key-rebuild: the glosses give the text; his rebuilt key is replayed (round 31) and used only for the correction.
- [x] retry: the corrected row checked on the image of 00364R (round 31) and of the duplicate 00366R (round 37).

## Transcription doubts

- the 11 digit disagreements between his two readers (6 of 19 crops) - read: adjudicated; checked: image, decode, transcription; image by the contributor's two AI readers only
- 00364R line 10 (the *autorité* line) - read: as transcribed by him; checked: image (round 31, full-resolution region: the digits agree), decode, transcription (the duplicate 00366R: digits agree on the image, round 37)
- 00012L gloss line 5, *[traiter?] en [païs?]* - read: *traiter en ce païs cy*; checked: image, decode, transcription; the key gives *tr ai t er ce pa y s ci* (22 Dec 2026)
- 00070L gloss line 8, *[secrient?]* - read: *ici crient*; checked: image, decode, transcription; the ink has *icicrient*; the key gives *i y c ri ent cont re la p ro di ga li te* (155 = y, a weak value), so *ici* rests on the ink, not on the key (22 Dec 2026)
- 00110L gloss line 9, *demeuré au [Carcan?]* (place name) - read: *Carouan* (Kairouan), the clerk wrote *Carcan*; checked: image, decode, transcription; the key gives *c ar ou an* (22 Dec 2026)
- 00118L gloss line 13, *[Isma?] Bey* - read: *Isma Bey*; checked: image, decode, transcription; the key gives *qu is ma be y* (22 Dec 2026)
- 00118R line 14 / 00119L line 1, *n'argentant* / *n'argenta-* - read: *n'ayant point* / *n'y a point*, the clerk's text is wrong; checked: image, decode, transcription; the key gives *n a a y ant point* and *n a y a point* (22 Dec 2026)
- 00140L line 9, *ni en permettre à* (*en* inserted above) - read: *ni permettre*; checked: image, decode, transcription; the cipher has no group for *en*, the clerk added it (22 Dec 2026)
- 00064R line 8, *8000* against *3000* in his 00062R - read: 3000; checked: image, decode, transcription; a small 3 stands above the 8 on 00064R, a correction by the clerk; the groups 395 445 have no sure value (22 Dec 2026)

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of 19 crops, the key rebuilt from the glosses, the 0/9 nulls, the
correction of the gloss of 7 July 1770. William L. L. Williams V (willwilliams111), with Google Gemini and Claude: the
remaining glosses (round 38), the 00363R foot line, the 00064R duplicate, the grouping into 11 letters and the count. Lead 2260 comes from the project's Riksarkivet Turcica sweep of Nov 2026.

## Sources

- Riksarkivet R0003585: `https://lbiiif.riksarkivet.se/arkis!R0003585_00364/full/max/0/default.jpg` (and _00366, _00172)
- Viktor Kvant, *Consul J. A. Molinari's Unsegmented French Cipher from Tunis (1765-1770)*, Zenodo, 9 Dec 2026,
  doi:10.5281/zenodo.25002876.
- Issue #1560: https://github.com/dbourdeau/cyphersolver/issues/1560

## 22 Dec 2026: write-up, the doubtful words settled and two more slips of the clerk

An AI agent working for the maintainers (not Viktor Kvant or William L. L. Williams V) opened the images of the seven doubtful places at full resolution, read the digit rows there and applied Kvant's key
(`replay/doubts_2026-12-22.txt`). All five words in brackets are settled: *traiter*, *païs*, *ici crient*, *Carouan*, *Isma*. So **4,392 of
4,392 gloss words** are read. Three more places where the clerk's text differs from the cipher: *Carcan* for *Carouan* (Kairouan),
*n'argentant* for *n'ayant* and *n'argenta* for *n'y a*. `reading/reading.md` and `reading/translation_en.md` carry the corrections, the clerk's
words kept in ⟨⟩; the gloss files keep his text. One reader read the digits.
