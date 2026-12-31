# 革密 rule against four more fair copies: 0049-058, -059, -060, -062 (30 December 2026)

**What this is.** The 革密 rule of #5423 (frozen, not touched), applied to the groups of digits of four more draft telegrams, and compared with their fair copies of the same day in the same register: 0049-058 with 0048-009, 0049-059 with 0048-018, 0049-060 with 0048-027, 0049-062 with 0048-021 (all 龔浩 or 賀國光, 30 August 1927, Academia Historica, Taipei). Each fair copy was transcribed from the captures by an agent that did not know the cipher or our readings (it knew the date, and for two of them the code name). Each draft was copied twice, independently, by two agents (0049-062: copies A and B, with a third as referee); a group is **established** if both copies agree without doubt. For each piece the protocol, the program and the report were hashed before the one run on the real data. These are measures with no success criterion. Nothing is called read or solved here, no person has read any of these pieces, and every step was done by models of the same family.

**Decisive sentence for each piece, written beforehand:** n confirmed, m contradicted out of c comparable, among the established groups of the body.

| draft | fair copy | confirmed | contradicted | comparable | rate | Wilson 95 % | random counterpart (mean, max) | shuffled fair copy (mean, max) |
|---|---|---|---|---|---|---|---|---|
| 0049-058 | 0048-009 | 37 | 1 | 38 | 97.4 % | 86.5 to 99.5 | 0.79, 3 (of 38) | 3.65, 12 |
| 0049-059 | 0048-018 | 159 | 15 | 174 | 91.4 % | 86.3 to 94.7 | 1.03 %, 3.45 % | 12.57 %, 21.32 % |
| 0049-060 | 0048-027 | 92 | 10 | 102 | 90.2 % | 82.9 to 94.6 | 0.94, 4 | 3.92, 11 |
| 0049-062 | 0048-021 | 429 | 32 | 461 | 93.1 % | 90.4 to 95.0 | at most 1.95 % | at most 12.62 % |

Nothing in the controls (200 draws each, seed 3012) comes near the observed counts. The public table alone, without the rule, confirms 1 of 99 on 0049-060, and the public-code groups (address, closing, signature) are confirmed apart from these figures (0049-058: address 14 of 14, closing 7 of 7).

**Counts, two ways, side by side.** The strict count is the positions decoded by the rule and confirmed by the fair copy. The count by the rule of #4889 adds the positions that the fair copy gives (sure characters, then with the probable ones), without counting a contradicted position; it is **nearly circular** (the total minus the contradicted) and is a count, not a validation of the rule or of a reading. Two denominators are given where the programs gave both: the positions of the fair copy and the groups of the body of the cipher.

| piece | denominator (bar of 95 %) | strict | #4889, sure characters | #4889, with probable ones |
|---|---|---|---|---|
| 0049-058 | 57 positions of the fair copy (55) | 44 (77.2 %) | 54 (94.7 %) | 56 (98.2 %) |
| 0049-058 | 62 groups outside the address (59) | 44 | 54 | 56 (90.3 %) |
| 0049-059 | 216 positions (206) | 159 (73.6 %) | 200 (92.6 %) | 201 (93.1 %) |
| 0049-059 | 220 groups (209) | 159 (72.3 %) | 199 (90.5 %) | 200 (90.9 %) |
| 0049-060 | 118 positions (113) | 92 (95 with the address) | 107 | 108 |
| 0049-060 | 113 groups of the body (108) | 92 (81.4 %) | 103 (91.2 %) | 103 (91.2 %) |
| 0049-062 | 604 positions (574) | 429 | 557 | 567 (93.9 %) |
| 0049-062 | 625 groups (594) | 429 | 548 | 558 (89.3 %) |

**The bar of 95 % is reached in one cell only, and it is a weak one:** 0049-058 counted on the 57 positions of the fair copy, with the probable characters (56 of 57). On the 62 groups of the cipher it is not reached (56 of 62, 90.3 %), and the fair copy there is abridged. We do not say "95 % reached" for any of these pieces; the result for 0049-061 is in `../check_061_clear/README.md` (160 strict, 218 to 228 by #4889). Without the probable characters of the fair copies, the strict counts fall to 38 (0049-058), 154 confirmed of 168 (0049-059) and 86 of 95 (0049-060); the conclusion is unchanged.

**Contradictions.** 0049-058: one, the group 9070 (the rule gives 令, the fair copy 命, sure); the group expected for 命 would be 2096, three digits away, so a one-digit copying error does not explain it; not settled. 0049-060: ten, positions 19 節/报, 42 撲/擊, 46 當/尚, 71 朴/柴, 74 監/塩, 89 巵/增, 90 緩/援, 98 敢/感, 101 其/重 and 118 祫/龔 (the signature seems to be in the public code, and the alignment is probably off by one cell there); 71 and 89 are one digit from the expected group; 42, 98 and 101 make sense on the cipher side. 0049-059: fifteen, six one digit off, five neighbouring sounds or forms, three unexplained (44 體/方, 129 傅/行, 189 核/十). 0049-062: thirty-two, 18 of them one digit off; where the brush characters written above the digits can be compared, the brush agrees with the fair copy 15 times, with the rule 4 times, with neither 13 times. All the lists, group by group, are kept locally with the signs of both pieces.

**"Same message or another version?"** Checked for each pair by agreement and order. 0049-058: the fair copy is abridged: 5 groups of the body have no counterpart, and the address omits a 主席. 0049-059: the same message by the order of the characters (81 unique characters in common; 22 inverted pairs out of 3,240, all due to two groups; no block missing or moved), not a copy word for word: two figures differ (約二萬人 against 約萬人, 近四十萬 against 近募四萬), to be checked on the image before any quotation; if it were another version, only the strict count holds. 0049-060: the cipher itself names the code (the groups 7245 1378 are 革密 in the public code); the fair copy does not; 3 extra groups are in the address. 0049-062: the same message with an abridged fair copy: of 107 unique characters in common, 104 are in the same order; 32 groups have no counterpart (among them the words 革密極秘, a passage of the body, and a closing formula), 11 positions of the fair copy have no group.

**Limits.** Copies of the digits and fair copies were made by models of the same family, with the brush characters visible on the same images (the copyists say they did not use them, but these are not blind copies of the brush); no person has controlled anything. The fair copies may themselves be wrong, and their transcribers knew the date. The captures are small (990×748 or 1080×760). **0049-062 gives no held-out test:** pages 1 to 4 fixed all the parameters of the rule, and pages 5 to 7 were used in two failed measures and then declared learning material (ADDENDUM-6); on 0049-062 the rate is 93.3 % on pages 1 to 4 and 92.7 % on pages 5 to 7, and 22 of 29 (75.9 %) where the pair is not in the learning files. 0049-058 and 0049-060 had already been tried against the brush of the neighbouring pieces in the notes of #5423, so these are not blind predictions; what is new is the comparison with an independent fair copy. In 0049-058 the agent of the decoding had seen the fair copy and the second copy before writing its protocol (said in it). The tables position by position contain the signs of both pieces and stay local; no image is included.

SHA-256 of the protocols: 0049-058 e8b67c2a85d5a244564ea5ab701c4377a1edd923df0d77c20ecf0208d6125bfc; 0049-059 65e223e2fe6326764c06a4d0a60d327c350d1fa75d2fa39d571d5cc76edff84b; 0049-060 f09af4b9f05917d5bc16138dca56bb080e76fbb4ae780ec26e65d5a579f2df51; 0049-062 ac38dedce614c4f6bf0e388b52dfc4854cd717aa431cc23c6be236eb9405857d.
