# Collation of the blind second copy, 28 December 2026

**The two copies.** The first copy, `../../transcription.txt`, was made on 3 Nov 2026 by the AI agent that Brice Dudout
ran for this sheet, from the two Ball State images, one word per token, and frozen with its SHA-256 before any
calculation (`../../frozen/PROTOCOL.md`: "only a visual reading of the piece was made to transcribe it"). By that record
the copyist did not know the route or the decryption; the Official Records text was found before the route was tried,
and the profile logs its search after the transcription, so the copy was probably made without it too. That order rests
on the contributor's record only (the frozen working files are not in the repository). The same transcription was
compared with the image on 14 Nov 2026 by the integration check (an AI agent that knew the reading): all 107 words
agreed. No person has read the sheet for this project.

The second copy (the files beside this one: `p2070.txt` telegram, `p2071.txt` docket, `letters.md` letter-shape notes,
`README.txt`) was made on 28 Dec 2026 by an AI agent with no access to the repository, the key, the route or the
reading, from the Ball State IIIF images (fetched once each). Those files are not edited. `collate.py` aligns the two
copies token by token (output: `result_collation.txt`).

**Rule** (as servin1923 and trevino1878): in a route cipher the body words are the ciphertext. A cipher word (a cell of
the two grids; the 17 nulls and the commencement word are outside the 90) is sure only if it was sure in the first
count, both copies have the same word there, and neither copy doubts it. The first copy lists no doubts in its own
file; the six words NOTES.md names under "Transcription doubts" (rig., both T., or, me, I) were raised after the decode
and are treated as doubted by it. A doubt of the blind copy makes its word a hole when its alternative is another word
or another letter. Three kinds of entry in `letters.md` do not, and are listed here: I or J (one form in this hand;
reading.md states the convention, so either gives the same word), a capital only ("Know"), and the place of the dot of
an i ("this / thi's"). Read literally, with those counted as holes too, the share is 66 of 90 (73.3%). Nothing was
settled by a look at the image after the collation: this session could not open dmr.bsu.edu.

## Heading, foot and docket (outside the count)

| Place | First copy | Blind copy | Note |
|---|---|---|---|
| H1 | Knoxville, Sept. 29 '64 | Knoxville, Sept. 29" 64 | same date; the mark stands after 29 in the blind copy (doubt: 64 / '64) |
| H2 | Brig Gen Ammen | Brig Gen Ammen | same |
| H3 | Comdg Dist. E. Tenn. | Comdg Dist. E. Tenn: | stop or colon |
| Interlinear above L10 | newer | never | differs; a null either way, same place (the blind copy sees a caret after "the") |
| Foot | 54 | 54 | same (blind doubt: 54 / S4) |
| Docket | Knoxville Sept 29 '64 / No signature / To Brig Gen Ammen / Dispatch in cypher | Knoxville Sep 29" 64 / No Signature / to / Brig Gen Ammen / Dispatch in cypher | Sept / Sep; "to" interlinear; blind doubts the mark after 29 and No / M |

Both copies give 13 body lines (the commencement line and 12 more) and 107 words with the interlinear one, in the same
order: the route of `../../key.json` applies to either.

## Body: 107 tokens

| | Tokens |
|---|---|
| Same in both | 101 |
| Capital only (know / Know, token 94) | 1 |
| Differ | 5 (two of them nulls) |
| Tokens the blind copy doubts | 28 (23 counted as doubts on the word; 5 are I/J, i-dot or capital only) |

### Differences (5)

| Token | Cell | First copy | Blind copy | Note |
|---|---|---|---|---|
| 9 | grid 1, row 1, col. 6 | following | follwing | blind doubts it too (no clear o); new hole |
| 38 | grid 1, row 7, col. 4 | rig. | sig. | blind doubts sig. / rig.; already a hole (probable Sig.): the blind reading is the one the grid wants |
| 99 | null (column 4 of grid 2) | newer | never | a null: no effect on the count |
| 106 | grid 2, row 7, col. 3 | me | M | blind doubts M / me / Mr; already a hole (emended M.): the blind reading is the one the signature wants |
| 107 | null (end of grid 2) | are | are. | a null: no effect |

### Doubts of the blind copy on cipher words that were sure in the first count (11 new holes besides token 9)

| Token | Word | Doubt | In the reading |
|---|---|---|---|
| 3 | T. | T / J | W. **T.** Sherman |
| 7 | G | G / 4 | Capt. Dickson, A. A. **G.** |
| 22 | the | the / tre | to **the** nearest |
| 30 | Capt | C / L | To **Capt.** Dickson |
| 44 | recd | recd / reed | I have just **recd** |
| 53 | D | D / to | J. **D.** Webster |
| 58 | he | he / be | that **he** has this cypher |
| 66 | acknowledge | n or m | and **acknowledge** receipt |
| 74 | a | all a / alla | A. **A.** [G.] (token 73 "all" is a null) |
| 82 | will | will / well | You **will** forward |
| 88 | G | G / 4 | **G.** M. Bascom |

### Doubts on words already holes, and doubts on nulls

- Already holes: ink (12; ink / inh), or (17; or / n, the blind copy's alternative is the N. the grid wants),
  T. (21; T / J), rig. (38), me (106).
- On nulls (no effect): G (71), Odd (72), all (73), hell (81), I (89, I / J), well (91), are (107).
- Not counted as doubts on the word: I (11 and, through the same form, 35; I / J), this (32, 87; i-dot), Know (94;
  capital).

## The six hard words and the emended initials

| Word | Token | First copy | Blind copy | Settled? |
|---|---|---|---|---|
| rig. | 38 | rig. | sig. (doubted) | no: copies differ; hole (the blind reading supports Sig.) |
| T. (Sherman's) | 3 | T. | T. (T / J?) | no: blind doubts; was sure, now a hole |
| T. (= L.) | 21 | T. | T. (T / J?) | no: blind doubts; hole as before |
| or (= N.) | 17 | or | or (or / n?) | no: blind doubts; hole as before (the blind alternative supports N.) |
| me (= M.) | 106 | me | M (M / me / Mr?) | no: copies differ; hole as before (the blind reading supports M.) |
| I (= J.) | 35 | I | I | yes: same, and the only question either copy raises is I or J, the stated convention |

## Count

90 cipher words; **70 sure (77.8%)** by the two-copy rule, 20 holes: the 8 of the first count (ink, muscle, maxim, was,
rig., T. = L., or = N., me = M.) and 12 new (tokens 3, 7, 9, 22, 30, 44, 53, 58, 66, 74, 82, 88). Before the collation:
82 of 90 (91.1%). No word of the reading changes: the two differences on cipher words fall on words already holes, and
there the blind copy reads what the grid and the printed text want (sig., M) or offers it as its alternative (n for
"or"). The 12 new holes are workable: a third blind copy of those places or a person reading the Ball State images can
settle them; the scan is not said to be illegible at any of them.
