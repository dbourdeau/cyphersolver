# poniatowski1712: Stanisław Poniatowski at the Porte, 1712 (Riksarkivet, Diplomatica Turcica I/5/8), key of the number code in French

Status: solved at the time (French decipherment written over the cipher runs); no new reading. Key rebuilt from the glosses and
validated once on a held-out page (Brice Dudout, 22 Dec 2026: 0.909 of characters against 0.233 for the best shuffled key).

Contributed by Brice Dudout, with Claude Opus 5.6 agents. Lead 2256 (Riksarkivet Turcica sweep, 5 Nov 2026), closed `partly_read`.

## Documents

Stockholm, Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/5/8, *Generalmajoren Stanislaus Poniatowski, Brev till Kungl.
Maj:t och hovkanslern von Müllern*, 1710-1714 (image series 40006063, 437 images). Images consulted online at the Riksarkivet,
in its public viewer. The viewer shows no rights statement for this volume; no image is included here.

| view | role here |
|---|---|
| 254, 274, 314 (left) | training: 68 glossed runs, 854 groups (`frozen/train_pairs.txt`) |
| 310, right page | held out: 360 groups, measured once |
| 253 | check of the rows with no gloss above them, descriptive |
| 266, 306 | looked at for bare rows; not transcribed in full |

The leaf facing 314 is a letter dated 1 October 1712, received at Bender on 17 October. The other dates were not fixed here.

## The bare rows are not unread

Lead 2256 counts 10-15 lines without decipherment. On the views opened there is none. The gloss is written more compactly than
the cipher, so it ends some rows higher; the last rows carry the end of the text already glossed above:

- 253, last three rows: "[dan]s tout ce qui nous regarde et il voit apparemment sans oser decouvrir que les", the end of the gloss of that page, continued on 254
- 254, last row of the right page: "[to]ute l'assurance necessai[re]"
- 266, left page, the bare row: "[mê]me tems, les obstacles", glossed in the line above
- 306 and 314 are glossed throughout

## The code, and `targets/funck_perman1711`

It is the code of the Bender field chancery already tabulated in `targets/funck_perman1711` by Viktor Kvant (Precatio, PR #2204), used
here for French. Our key was built from the French glosses alone and compared with his table after the measurement:
`comparison_funck_perman.tsv` has 137 codes, 84 of them in both tables, 67 with the same value and 17 written differently.
**The structure (alternating alphabetical blocks) and the shared values are his; that folder is not changed here.**

- New against his table: 53 codes, 45 seen in these letters and 8 inferred from the syllable grid (98, 108, 110, 117, 118, 130, 142, 181).
- Most of the 17 differences are spelling or the same sense: fa/fah, ca/ka, bi/bij, v/w, ju/juli, fu/fun, Turcs/turk, grand vizir/storvizier,
  envoye/extraordinarie (envoyé extraordinaire).
- Real conflicts: 175 is `to` here (ffa there), 28 is `q` (sk there), 95 is `ni` (i there), 187 is 5 (femb there), 191 (below).
- Syllables run in blocks: b to n downwards (107 la, 106 le, 105 li, 104 lo, 103 lu), p to v upwards (157 sa ... 161 su).

## Validation (`validation.txt`, `frozen/`)

Key, protocol and script were hashed before view 310 was opened at reading size (`FREEZE1.sha256`); its cipher groups were hashed before any decode
(`FREEZE2.sha256`). One measurement: 0.9093 against 0.2325 for the best of 200 shuffled keys (mean 0.1807), 353 of 360 groups
covered; thresholds fixed in advance, 0.85 and best control + 0.30. **The freeze is local only: no commit, timestamp or
comment left the machine before the measurement, so it does not meet the repository's off-machine rule.** The gloss was visible while
the groups were transcribed (declared bias). `frozen/key_v1.tsv` is the measured key; the later rows of `key.tsv` are marked
"after the measurement" and are not tested.

## Transcription doubts

One AI reader (Claude Opus 5.6); no person compared the figures with the images.

- 56 - read: b (brulames, comble); checked: image; c is expected at four places of view 310 (declaration, craignoit, ecrire, accepte), where 57 = c would fit. Slip of the writer or two values: open.
- 191 (view 314) - read: 191; checked: image; the 9 is overwritten. The gloss has "[le] Vizir": 891 (grand vizir) expected.
- 4 (view 274) - read: "87 4" or "874"; checked: image; gloss "quelque prise", an e expected. No value given.
- 101 and 107 - read by the shape of the last figure, which is often the same; in the training pairs the gloss decided.

## Prior art

- 5 Nov 2026, DECODE, Cryptiana, Lasry: the vetting pass of the Turcica sweep reports no decipherment, edition or key. DECODE was not searched again by us.
- 22 Dec 2026, Cryptiana: one site-restricted web search (Poniatowski, Funck, Bender) gave no result; the site was not read page by page.
- 22 Dec 2026, HCPortal register (2,184 records): nothing for Poniatowski, Grothus/Grotthus, Turcica, the shelfmark or 40006063.
- 22 Dec 2026, `research/leads.json`: lead 2256 only for this volume. No target or open pull request on it.
- 22 Dec 2026, web: two searches, no edition found. Swedish printed editions were not checked.

## Remaining gaps

- the second cipher, "par le chiffre de Mr de Grothus" (views 261, 322) - blocker: workable; not opened here
- the other glossed letters of views 253-335 and the left page of 310 - blocker: workable; they would add vocabulary codes
- code 92 (view 266) and code 4 (view 274) without a value - blocker: too-short
- the 8 grid values never seen - blocker: no-key-material
