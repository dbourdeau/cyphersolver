# crawford1813: four readings of the groups compared (22 Dec 2026)

The folder's two open steps were a group-by-group comparison of WAINUT's and our transcriptions, and a second full reading of the frames. Both are done here. **WAINUT's transcription, decryption and reading are not changed**, and neither are ours: this is a list for whoever revises them.

Two blind readers (sub-agents, Claude Opus 5.6) read frames 0027R, 0028 and 0029 in full from the images: numbers only, no code table, no transcription, no list of doubtful places. The rule (`RULE.md`, section R7, in French, SHA-256 `6ca1201f3d31c581a834740dec57ddb102be6df0f9f36d19604a9f16c19f1371`) was hashed before they were started, by our record: a group is settled when at least three of the four readings give the same number. Otherwise it stays doubtful.

| 1,368 groups of WAINUT's transcription | |
|---|---|
| all four readings agree | 1,261 |
| three of four agree, with WAINUT | 20 |
| three of four agree, against WAINUT | 54 |
| not settled | 33 |

1,335 of 1,368 groups are settled (97.6%). Three of four go against our own transcription at 18 places. `collation.tsv` lists the 107 places without full agreement, with the value of the settled number (`../../../jqa/code_table.tsv` and our `../overlay.tsv`).

- **Against WAINUT**: mostly a tick-topped 8 read as 0, the slip Andrew Beling reported in issue #203 (1106 for 1186 *will*, 104 for 184 *his*, 332 for 352 *no*, 102 for 182 *him*). The table value then gives the word that the reading had from the sense, or fills a hole.
- **Against ours**: for example 28R06 283 *event(s)* of the Campaign, not 203; 28L22 1176 1006 *which can* offend, not 1476 1086; 28L10 1510 *act*, not 1318; 29L10 1045 *copy*, not 1043.
- **Not settled**: at 26 of the 33 places both older transcriptions give one number and both new readers another. The rule leaves these open. Seen afterwards, and by our own judgement only, the new readers' number usually has a table value that fits: 29L12 1181 *whom* (the persons to whom I before alluded), 28R12 1158 *post*(poning), 29L04 180 *high*(ly), 28R16 1548 *among* (the papers), 27R21 1458 *lat*(ter). The readers did not have the table. A person looking at these places on the frames would settle them.

Limits: both new readers are the same model, and WAINUT's transcription and ours are also AI readings. Their errors may be correlated. No person has checked these groups. `read_share` was not recomputed.
