# Protocol for the front of despatch 001, written 25 Dec 2026 before the clear copy (ZbPop 421 item 088) was opened in this session

Why the front: PR #3642 (Brice Dudout) already aligned groups 626-2201 with ZbPop 421 item 039. Groups 0-625 were left; item 088 (k. 301-301v) is
said in our note of 24 Dec to hold their clear text. An earlier session of ours had that image open to match the two; no reading of it was kept.
Seen before writing: NOTES.md, PR #3555 and its reviews, Dudout's README and list of 20 values, the evidence column of key_additions_019.tsv (one place
below 626: 001:284 "wazny punkt"). Not opened: groups_001.txt, zbpop5_001-003.txt, the decode of 001.

Cipher: blind_transcription_001.txt (img 0002-0003, hashed), unchanged. Clear: our copy of item 088, hashed before any decode or alignment.
Keys: A = commonest code-A value of align/pairs_all.tsv; K4 = deboli1788/key_K4.tsv; N = our 20 values of key_additions_019.tsv;
D = for each group the commonest letters in Dudout's alignment of 626-2201 where the status is key or framed (001 itself, but other pages).
Normalisation, aligner and score as in verification_dudout_001 (PROTOCOL.md, align_dp.c, rewritten in Python): share of valued letter groups whose span of clear
letters is exactly the value. The cipher end is free (our pages go beyond the end of item 088), start fixed, the clear is used whole.

F1 key A alone. F2 key A + K4 + N as merged ("the key as it stands"). F3 D alone. Each once; control 500 shuffles of the values among the groups.
PASS for each: score >= 0.60 and >= best shuffle + 0.30. All three are reported whatever they give.
F4 (descriptive): for each of Dudout's 20 values and for 483 = kra, 1490 = tz: places in the front where the new value and the older one fit.
Only after F1-F4: alignment with all keys, corrected by hand, new values with count and places. That is a product, not a measurement.
