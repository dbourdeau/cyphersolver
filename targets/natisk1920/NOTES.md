# Six Soviet NATISK field radiograms, July–August 1920

Pairs of digits represent Russian letters. The operator regrouped the stream into five-digit fields. Contemporary Polish interlinear glosses on catalogue 6978 and the opening of 6980 supply the table. The latter adds 64 = щ. Pair boundaries may restart after a transmitted stop or zero padding.

| Catalogue | Date | Correspondents | Exact words | Contents |
|---|---|---|---:|---|
| 6980 | 14–15 Jul 1920 | 12th Army chief of staff Seda[chev], 8 NQ → TVUE | 16 | The writer tells Golikov to pursue the enemy toward Kovel and asks where the 71st Brigade is. |
| 6991 | 16–17 Jul 1920 | 8 NQ → 5 LS, personal names unknown | 43 | The staff is to leave equipment in Olevsk to maintain contact with army headquarters, then depart for Sarny on 17 July and arrive by midnight on 18 July. |
| 6993 | 17–18 Jul 1920 | 8 NQ → 7 OV, relayed from Lwów | 6 | The 19th Brigade of the 7th Division attempted a river crossing under machine-gun fire. A change of pair alignment suggests the attempt near Novoselky failed. |
| 7000 | 2–3 Aug 1920 | 1 OZ → 3 RU, political chief of the Western Front, copy to its Revolutionary Military Council | 6 | A request for political staff for the corps tribunal and special department warns of a serious struggle ahead. |
| 7001 | 11–12 Aug 1920 | 3rd Cavalry Corps, commissar Paverman, 1 TK → 3 LN | 27 | Paverman’s report places the 15th Division’s second brigade in action on 11 August, mentions an enemy movement [toward Sierpc] and places [the third brigade] in reserve. |
| 7078 | 31 Jul 1920 | Radio chief and military commissar, 8 NQ → TOV | 7 | Radio station number six [one] six has opened at Kolki. The notice is dated 31 July. |

The annotated pair correspondences for the antecedent table are transcribed from pp. 72–74 of CAW I.301.8.670/2. The replay derives the table from these annotations before testing it on 6980. [WBH source](https://web.archive.org/web/20200704021115id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_670_2.pdf#page=72).

## Verification

The table from 6978 predicts 37 of 38 letters on the 6980 gloss, including all 37 it covers. In 1,000 within-line shuffles, the best match is 15. On independent copies of 6991, 6993, 7000 and 7001 the previously fixed key beat 500 randomized keys on Russian trigram gain. Both pair phases were available to every key. 7078 was read with the same table and its independently copied body agrees in all 39 tokens.

Run `python3 targets/natisk1920/replay.py` from the repository root. Run `python3 targets/shklyar1922/check_blind.py` to compare the independent numerical transcriptions with random keys. The local freeze has no external timestamp.

For 6993 the edition covers p. 132, and for 7001 it covers pp. 23–24, the full portions specified by the catalogue. No reading of the surrounding glossed sheets is claimed. For 6991 only позднее is credited in the group of letters непозднее.

## Transcription doubts

- 6980, p. 31, lines 9–15 — read: 1 / 53623, 46518, 162320; checked: image, decode, independent transcription; The independently copied strips omit the isolated 1, give 45318 and read 62320. They restore направлении and preserve pair phase. The alignment shows the isolated 1 and extra leading 1 as possible edge marks. The primary transcript retains them.
- 6991, pp. 27–30 — read: ? for the lost digits; checked: image, decode, independent transcription; Short fields receive question marks only for five-place alignment. Stops delimit four runs.
- 6993, p. 132 — read: 31??? and 6200; checked: image, decode, independent transcription; A clipped group and short field mark boundaries. Reading the alternate pair phase in the fourth run produces the tentative Novoselky clause.
- 7000, p. 10 — read: ? where crossed out; checked: image, decode, independent transcription; Pencil, a red reading and the coloured service stroke obscure the lower groups. The count uses the earlier table alone.
- 7001, pp. 23–24 — read: overlong field retained; checked: image, decode, independent transcription; Pairs restart at each manuscript row. The last group continues the signature Паверман across the page boundary.
- 7078, p. 6 — read: zero pads retained; checked: image, decode, independent transcription; Independent transcription agrees on all 37 number groups and both stops. Unknown homophones in the station number and opening verb remain bracketed.

## Remaining gaps

- Unassigned homophones, clipped groups, uncertain villages and personnel names. See the question marks in the transcription and brackets in the parallel readings. (blocker: illegible)

## Escalation

- [x] siblings — The same pair table transfers to six intercepts.
- [x] clear-pages — Compared printed and pencilled interlinear text with unglossed strips and with the adjacent dispatches.
- [x] known-keys — Applied the historical table reconstructed from 6978 and the first strips of 6980.
- [x] print — Compared Gai and the July directives with the separate messages listed in PRIOR_ART.md.
- [x] key-rebuild — On 6980 the prior table predicts every covered letter before one entry is added from the gloss.
- [x] retry — Replayed both independent and primary copies. Alternate phases and inferred homophones are excluded from the exact count.

## Source

The archive, shelfmarks, scan links, page ranges and PDF digests are listed in [sources.tsv](sources.tsv). The Russian editions and English translations are under [telegrams](telegrams/). Brackets mark conjectural letters, words and expansions. A bare ellipsis marks damage of unknown extent.
