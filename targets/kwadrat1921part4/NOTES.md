# kwadrat1921part4: five Kwadrat radiograms of November and December 1921 (CAW-WBH I.301.8.664 part 4, PDF pp. 31, 33 to 36)

Status: in progress. Decoded, not read: 85 of 185 words by the strict count. Whole clauses can be read in radio 599 and radio 835.
Method: read after matching with key from external sources (the table of `targets/kwadrat1921`, with twelve values from the pencil notes of the Polish bureau).

## The documents

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.664, part 4: typed strips of Polish listening stations. Scans are linked in each transcription, not copied.

| Text | Sheet | Heading | Groups | Pairs with a value | Words |
|---|---|---|---|---|---|
| [radio599](radio599.txt) | p. 31, f. 449 | RAK to 5 SS, radio 599, last part; no. 1448/ch; relayed 22 November 1921 | 107 | 197 of 206 | 31 of 48 (64.6%) |
| [radio835](radio835.txt) | pp. 33-34, ff. 451-452 | 8 MV from 0 VK, radio 835; no. 1186/ch; 9 December 1921 | 191 | 356 of 376 | 37 of 79 (46.8%) |
| [wire_0925](wire_0925.txt) | p. 35, f. 453, upper | fragment without a station, 20 November 1921, 09.25 | 25 | 44 of 44 | 2 of 8 (25.0%) |
| [radio1453](radio1453.txt) | p. 35, f. 453, lower | RAK to 5 VR; no. 1453/ch; 20 November 1921, 10.30 | 43 | 81 of 84 | 5 of 16 (31.2%) |
| [radio49](radio49.txt) | p. 36, f. 454 | 3 BV to 5 SN, radio 49, 24 November 1921 | 100 | 168 of 174 | 10 of 34 (29.4%) |

Radio 835 announces 288 groups and has 191; radio 49 announces 344 and has 100 places, three of them gaps marked qrm or dotted. "Pairs with a value" leaves out the groups that are not six clear figures. A word counts only when every letter comes from the key and the transcription; [words.tsv](words.tsv) lists each one, and `python decode.py` checks them against the output. Holes in broken stretches are estimates.

[Key](key.tsv) · [reading](reading.md) · [translation](translation.md) · output: [599](decryption_radio599.txt), [835](decryption_radio835.txt), [09.25](decryption_wire_0925.txt), [1453](decryption_radio1453.txt), [49](decryption_radio49.txt)

## Key

In a group abcdef the two pairs are (b-a)(c-f) and (d-a)(e-f), each figure modulo 10. This is the bureau's rule (I.301.8.664/3 p. 53).

`key.tsv` has 74 values. 62 are those of `targets/kwadrat1921/key.tsv`, unchanged. Twelve (grade P) come from the bureau's pencil letters by the rule of that folder, a strict majority with at least two votes: 13 н, 31 ф, 34 = 6, 39 = dash, 43 = 9, 47 ь, 50 = 5, 55 х, 62 = 4, 73 ц, 84 д, 97 к. The votes are counted over three files: `gloss.txt` of `kwadrat1921`, `gloss_607_600.txt` of `kwadrat1921no1445`, and [gloss_p33.txt](gloss_p33.txt) here. 31, 47, 50, 55, 62 and 73 rest on two votes each. 97 is a dash on 664/3 p. 140.

**43 is the figure 9.** The published table had it as a figure of unknown value. The bureau wrote 9 for it three times on p. 33, in 9-12 21 года and к 9 часам 9-12-21, and the wire is dated 9 December 1921.

Still open: 75 (the bureau wrote 3, у, в and 1, once each; 3 fits the number of the division, 23), 80, 20, 05, 11, 37, 88, 92, 95, 96, 98, 00.

## Pencil of the bureau

- p. 33: letters under strips 1 to 9 of radio 835, 90 groups (`gloss_p33.txt`). They agree with the published table at 129 of 136 places. The bureau read this part itself in 1921. Strips 10 to 20 have no pencil.
- p. 35: letters under wire_0925 up to довл. The bureau read немедленно; the group typed 4335345 has a figure too many.
- p. 31: the first strip and the second up to the middle of 313212.
- p. 36: eight groups, наштагубучас- without the first group, and под-.

## Test

`python control.py` (review, 27 December 2026). The values of the table dealt anew over the same pairs 2,000 times never score as well as the table, in any of the five texts (z 9.2, 12.2, 6.5, 6.5, 9.9 with a Russian three-letter model). No other order of the six figures scores as well (0 of 719 for each text). The key fits all five.

## Transcription doubts

An AI agent compared all five transcriptions with the scans at 1,500 pixels across. Radio 599, radio 835 and both wires of p. 35 agree in every figure. Radio 49 is badly struck; two of its groups are changed here.

- 152950 (radio 49, strip 4, group 4) - read: 152950; checked: image; the contributor had 152730. The fourth figure has a middle stroke, the fifth is a 5 without its top. It gives св, and so сведениям.
- 100011 (radio 49, strip 6, group 4) - read: 100011; checked: image; the contributor had 100?71. It gives не, and so неизвес[т]ной.
- 128542 (radio 49, strip 10, group 4) - read: 128542; checked: image; the third figure can be 0, 6 or 8 and the fourth looks more like 3. 120542 would give ьс, as Ольгопольский needs. The word is a hole.
- 109?39, 12?341, ?3000, 1520330, 1030?4, 1?4575 (radio 49) - read: open; checked: image. 12?341 seems to repeat 128341, the next group. 133000 and 150330 would give ре and пр, as переправился needs.
- 28843, 73512, 34614, 1023526 (radio 599) - read: as typed; checked: image. The contributor's repairs: 288443 or 628843 чк, 737512 чо, 102352 ер.
- 26418, 61195, 37864 (radio 835) - read: as typed; checked: image. The bureau wrote ар under the first. The contributor's repairs: 262418 ар, 611915 ее, 378764 ас.
- 238432 (radio 835, strip 2) - read: 238432; checked: image. The bureau counted 17 21, тк, as if it were 239432.

## Prior art

No reading in print is known to the contributor, who searched this repository and its issues on 27 December 2026. The bureau's own pencil is described above. The earlier parts of radio 599 are on 664/3 pp. 57, 76 and 92 with pencil (`research/audit_2026-12-13_wbh664_kwadrat`).

## Remaining gaps

- Radio 599, the rest of the message on 664/3 pp. 57, 76 and 92 - blocker: workable; not joined to this last part yet. Its pencil may give more values.
- Pairs 75, 80, 20, 05, 11, 37, 88, 92, 95, 96, 98 and 00, and the words around them - blocker: workable; more pencil letters may stand on pp. 1 to 30 of part 4.
- Damaged groups of radio 49 - blocker: illegible; the struck figures cannot be told apart on the scan.
- Missing groups of radio 835 (97) and radio 49 (about 240), and the beginning of wire_0925 - blocker: needs-physical-access; another copy of each wire.
- The four-figure groups before radio 1453 and radio 49 - blocker: no-key-material; an address code.

## Escalation

- [ ] siblings - the parts of radio 599 in part 3, and the sheets pp. 21 to 24, 26 to 28, 37 and 38 of part 4, are not decoded.
- [x] clear-pages - the pencil on pp. 31, 33, 35 and 36 read by the review.
- [x] known-keys - the Kwadrat table fits all five.
- [ ] print - no Russian or Polish edition was searched for these wires.
- [x] key-rebuild - twelve values added from the bureau's pencil.
- [ ] retry - not done after the new values, apart from this count.

## Credit

Tarruck Wheeler (Tarrucks), with Claude (Anthropic), issues #4455, #4459 and #4470, CC BY 4.0: the find, the transcriptions, the match of the key and the readings. Table: Craig Vander Galien, `targets/kwadrat1921`, from the work of the Polish cipher bureau of 1921. Pencil letters of p. 33, the twelve added values and the two changed groups: review of 27 December 2026 (AI agent). No person has checked the figures or the reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station 3 bv to Station 5 sn, 24 November 1921](https://www.ww1ciphers.com/m/15202) (his count: 87 of 127 (partially deciphered)). 88% of his words stand without brackets; our key on our transcription gives 42% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
