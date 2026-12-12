# Frozen held-out test, round 2: the same rule, new held-out items

Written 12 Dec 2026 by an AI agent (Claude Opus 5.5) before any gloss of a round-2 item was read.

## Round 1 (reported first)
heldout/PLAN.md (sha256 276d88b4f2345176e9a3dea256c127a461d194f16cc4e907c939cb4c2caee9a2, DigiCert RFC 3161 time
12 Dec 2026 02:51:28 GMT) was run on H1 (173.104.24-2) and H2 (173.106.03): MISS, because only 4 items were scorable and
the pass mark needs at least 5; 3 of the 4 hit, null 0 of 12 (heldout/RESULT.txt).

## Round 2
Unchanged: the claim, the prediction rule (pages from labels 29-39, 49-58, 00-09; windows of 23 entries from index-14 to
index+8; heldout/predict.py, sha256 as recorded in heldout/PLAN.md), the scoring (medium or high blind-helper glosses on
in-domain groups; hit if the word's headword lies in the window), the null (off-diagonal pairs) and the pass mark (at
least 5 scorable items, hit rate at least 50%, at least 5 times the null rate). The build anchors are unchanged
(codebook/anchors_build.tsv as hashed in round 1); round-1 held-out items are not added to the build.

New held-out items: telegrams in Benaki folder 173.103 (1928, Epirus and Thrace governors-general and others) that carry
code groups and glosses, as triaged by the blind helper in heldout2/triage.tsv. I selected the folder's images from
220-pixel contact sheets only and have not opened any of them at reading size. The helper wrote groups and glosses to
separate files; I read only heldout2/groups.tsv before this freeze.

Round 2 is scored on its own items. For information the pooled figure (round 1 + round 2) is also reported, but the
verdict is round 2's.

## Predicted windows (from heldout2/groups.tsv, computed by heldout/predict.py)

Items transcribed (code groups with glosses): 173.103.10, 11, 12, 34, 38, 39, 40, 41, 46, 47, 48 (heldout2/triage.tsv).
Groups in the rule's domain: 182. The full window list is heldout2/windows.tsv (hashed below); it is part of this freeze.

Input file hashes:
    5ff89f822d8efa872866b7792985eaca6eb520ef0e931595264ceb82eedf1848  groups.tsv
    332b912792b1944dc6eacf24e5a3e1d35cab5f653e8f487abe1fb1f58b140b5a  groups_for_predict.tsv
    bd0689243670389383a56df1b0aed388e44939f410d33533b2a8f98d39daf7ef  windows.tsv
    ecec29456799b88d0f282c2c4bf77d7cff0dc613619dcbe704d077704b2869e0  triage.tsv
    293f561b1c8dece2f0e9968a5a9ec5e3543216fe2d442d7692f065287322cccd  ../heldout/predict.py
    276d88b4f2345176e9a3dea256c127a461d194f16cc4e907c939cb4c2caee9a2  ../heldout/PLAN.md
    71e80248b49663e12aae17b4271b7c7ae387aabfc688af4d4fed86d857f6c7b5  ../codebook/anchors_build.tsv

Frozen 2026-12-12 04:12:04 UTC. heldout2/glosses.tsv not yet opened by the main agent.
