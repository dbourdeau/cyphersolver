# Consul J. A. Molinari's letters from Tunis, 1764-1770: a French 3-digit code run together with nulls 0 and 9 (Riksarkivet R0003585, lead 2260)

Status: in progress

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

## Next steps

- File the glosses as the reading of each letter (they are in his D files, one column per line) and count them.
- Check 00364R line 10 and 00366R line 10 on the image, and the gloss line above, for the *a toute l'autorité* correction.
- Replay his key with the 0/9 null rule on one glossed page and report the agreement.

## Remaining gaps

- glosses not filed as counted readings; the correction of 7 July 1770 not checked on the image - blocker: not-attempted

## Escalation

- [x] siblings: the duplicate copies of each letter are in the volume; 00364R/00366R compared by him.
- [x] clear-pages: the glossed copies are the decipherment.
- [ ] known-keys: none looked for.
- [ ] print: not searched.
- [ ] key-rebuild: n/a while the glosses give the text.
- [ ] retry: the correction on the image.

## Transcription doubts

- the 11 digit disagreements between his two readers (6 of 19 crops) - read: adjudicated; checked: transcription (two readers); not checked on the image here
- 00364R line 10 (the *autorité* line) - read: as transcribed by him; checked: decode, transcription (the duplicate 00366R, his comparison); not checked on the image here

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of 19 crops, the key rebuilt from the glosses, the 0/9 nulls, the
correction of the gloss of 7 July 1770. Lead 2260 comes from the project's Riksarkivet Turcica sweep of Nov 2026.

## Sources

- Riksarkivet R0003585: `https://lbiiif.riksarkivet.se/arkis!R0003585_00364/full/max/0/default.jpg` (and _00366, _00172)
- Viktor Kvant, *Consul J. A. Molinari's Unsegmented French Cipher from Tunis (1765-1770)*, Zenodo, 9 Dec 2026,
  doi:10.5281/zenodo.25002876.
- Issue #1560: https://github.com/dbourdeau/cyphersolver/issues/1560
