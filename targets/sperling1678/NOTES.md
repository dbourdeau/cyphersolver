# Göran Sperling (Malmö) to Charles XI, July 1678: Carl Bonde's 1676 number table shifted (Riksarkivet R0003391; catalogue 5517, 5518, 5519)

Status: in progress

Catalogue 5517, 5518, 5519.

Stockholm, Riksarkivet, *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t, Skåne,
Halland och Blekinge*, SE/RA/1134/12/1/9 (image series R0003391, public domain mark; manifest
`https://lbiiif.riksarkivet.se/arkis!R0003391/manifest`). Göran Sperling, commandant of Malmö, to Charles XI with the army.
Three letters with short numerical cipher passages, all bare:

| catalogue | date | images | cipher tokens (counted here) |
|---|---|---|---|
| 5519 | Malmö, 4 July 1678 | 00007R-00008L (copy headed "Copia Malmö 4 Julÿ 1678"; cipher on 8L) | 61 |
| 5517 | Malmö, 11 July 1678 | 00013R-00014L (cipher on 13R) | 93 |
| 5518 | Malmö, 13 July 1678 | 00015R-00016L (doublet; cipher on 16L) | 212 |

This is Sperling's **System 2B** in the contributor's numbering, between his three-block table of 1677-June 1678
(`targets/sperling1677`) and his alphabetical syllabary of Nov 1678-June 1679 (`targets/sperling1679`); each has its own
folder. Fabian von Fersen's 1677 dispatches (issue #1566) are filed separately. No images are published here.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1568, 9 Dec 2026**, with the Zenodo deposit
**10.5281/zenodo.25002800** (9 Dec 2026, CC BY 4.0), which covers all four Malmö systems. Files as downloaded on 9 Dec 2026
and checked against the deposit's SHA-256 list are in `contributor_kvant/` (his System 2B file `sys2b_sperling_jul1678.md`,
the four keys, the locked plan, his statistics). PDF and scripts not kept; his gist
(`Precatio/5a3e3352f1f1feaefb5dc04631b29544`) is not reachable from this review.

## What the contributor reports (his figures, not re-run)

- Key: numbers 6-179, one number a letter, in rows that run through the alphabet forwards and backwards; 58, 86, 113 st,
  157-165 å ä ö (three each), 170 ll, 171 mm, 172 nn, 174 rr, 175 and 179 ch. It is Carl Bonde's Paris table of 1674-1676 (his
  own reconstruction, Zenodo 10.5281/zenodo.24869545) with the numbers lowered by 13 (rows 1-3 and the first half of row 4), 12
  (the rest of row 4) and 11 (rows 5-6). The raw shifted Bonde table, with nothing taken from Malmö, beats 1,000 shuffles on
  all three letters (z +9.60, +12.43, +13.42); the glossed dispatches 00019L (17 July 1678) and 00020R (24 July 1678) of the
  same volume confirm the shifts.
- Final sv17 scores against 1,000 shuffles: 5519 z +14.72, 5517 z +18.95, 5518 z +23.45.
- His counts: 5519 10 of 10 words; 5517 15 of 15; 5518 43 of 45 (codes 189 and 207 before "2000 tunnor miöl" unread).
- Content: 5519, that the enemy say Bohus has surrendered from hunger, "contrarium hoppas och önskas"; 5517, that the enemy's
  parties watch the roads so that letters get through only with difficulty; 5518, why the 2,000 barrels of flour could not be
  milled (no wind, the King's letter not received), the harvest beginning in fourteen days, and the priests not to be trusted.

## Checked here (own code, `replay/replay_malmo.py`, output `replay/replay_malmo.out`)

- **Decode replayed.** Every cipher line of his transcription (366 tokens), decoded with his key, gives his decode line. Three
  tokens have no value: the codes 189 and 207 and the figure 2000.
- **The Bonde shift holds against an independent key.** Malcolm McBratney's Bonde key v3 in `targets/bonde1676/key.tsv` (built
  from the chancery's 1675 gloss in Bonde's own volume, R0003797, with no knowledge of Malmö) gives, under the contributor's
  shift, the same value as his Malmö table for **101 of 116** numbers both have. Of the 15 others, three are s / ss or t / st
  variants; the rest are places where one of the two keys is uncertain. So the July 1678 Malmö table is Bonde's table moved
  down by 11-13: a finding that does not rest on the Malmö letters themselves.
- **Recount by the read bar** (words of his coherent reading that stand for cipher; holes = his marks and unmarked departures
  from the decode):

| catalogue | cipher words | holes | read | his count |
|---|---|---|---|---|
| 5519 | 10 | 0 | 10 = 100% | 10 of 10 |
| 5517 | 15 | 1 (`upå`, the cipher has `t` for the u) | 14 = 93.3% | 15 of 15 |
| 5518 | 45 | 3 (`conser{+v}era`, codes 189, 207) | 42 = 93.3% | 43 of 45 |
| all | 70 | 4 | 66 = 94.3% | |

  Under the 95% bar by four words in a short corpus; the letters build coherent Swedish sentences.
- Not checked: his sv17 figures, his transcription against the images, the glossed leaves 00019L and 00020R (their
  transcriptions are not in the deposit), his Bonde reconstruction on Zenodo (only McBratney's key in this repository was used).

## Prior art

Catalogue vetting of 8 Dec 2026 (DECODE, Tomokiyo, Lasry, editions): no reading of these letters found; the contributor
reports the same. Bonde's key itself is in `targets/bonde1676` (read in part, contributed by Malcolm McBratney).

## What stays open

See Remaining gaps and the round 30 section below (10 Dec 2026), which supersedes the list that stood here.

## Round 30 (10 Dec 2026): his reading files and glossed-leaf transcriptions (PR #1610)

Files: `contributor_kvant/r29_2026-12-09/` (reading_5517.tsv, reading_5518.tsv, reading_5519.tsv, sperling2_glossed_A/B.tsv
for 00019L and 00020R, README_r29.md, SHA256SUMS).

- **Replay.** The groups of the three reading files are, in order, the groups of his transcription (61, 93 and 212). No
  word marked sure differs from the key's output.
- **5517, `upå`.** His new division reads 00013R line 3 as "aletädes flitigt på vägarne": 114 *t* closes *flitigt* and 72
  160 is *på*, as the key gives them. The departure counted in round 28 disappears; 5517 is 15 of 15.
- **Count, per letter.** 5519: 10 of 10. 5517: 15 of 15. 5518: 45 words, 42 sure, 3 holes ([189], [207],
  `conser{+v}era`): **93.3%**, under the bar, and 45 words is too long for the short-text floor. All: 67 of 70 (95.7%), but
  the bar applies to each letter, so 5518 is read in part and the target with it.
- The glossed-leaf transcriptions (00019L, 00020R) are now here; not used for a new check in this round.

The target stays **in progress**: 5518 is under the bar, and the image comparison and the other letters are not done.


## Remaining gaps

- Codes 189 and 207 before "2000 tunnor miöl" (5518) - blocker: open-codes
- `conser{+v}era` in 5518 - blocker: illegible
- Transcription not compared with the images here - blocker: not-attempted
- Other Sperling letters of July-October 1678 in R0003391 in the same table - blocker: not-attempted

## Escalation

- [x] siblings: glossed dispatches 00019L and 00020R in the same volume (contributor); Sperling's other systems in `sperling1677` and `sperling1679`.
- [x] clear-pages: the clear Swedish around each passage is in his transcription; context only.
- [x] known-keys: Bonde's table (`targets/bonde1676/key.tsv`) compared under the shift: 101 of 116 values agree.
- [x] print: catalogue vetting of 8 Dec 2026, nothing found.
- [ ] key-rebuild: codes 189 and 207 might be filled from Bonde's word codes (his 1675-1678 despatches); not tried.
- [ ] retry: recount once marked reading files arrive.

## Transcription doubts

From his file, settled between his two readers; none checked on the image here:

- `147` vs `144` (5519, 00008L L05) - read: 147 (s in "önskas"); checked: decode, his two readers
- `130` vs `180` (5517, 00013R L02) - read: 130 (e in "fienden"); checked: decode, his two readers
- `10, 17` vs `60, 47` (5517, 00013R L03) - read: 10, 17 (e, l); checked: decode, his two readers
- `110` vs `120` (5517, 00013R L05) - read: 110 (s in "skilige"); checked: decode, his two readers
- `47` vs `44` (5518, 00016L L02) - read: 47 (m in "miöl"); checked: decode, his two readers
- `37` vs `97` (5518, 00016L L13) - read: 37 (d in "kunde"); checked: decode, his two readers
- `137` vs `134` (5518, 00016L L17) - read: 137 (a in "ostadige"); checked: decode, his two readers

## Credits

Viktor Kvant (Precatio), with AI agents (Google Gemini, his own Python scripts): transcription, the key and its match with
Bonde's table, the decode, readings and translations. Malcolm McBratney's Bonde key (`bonde1676`) is the independent check of
the shift.
