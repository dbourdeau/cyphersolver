# Blind sign check of the words moved to probable (26 Dec 2026)

The strict count of 1 December moved 69 words from sure to probable (strict_count.md), mostly on the choice between L (d) and I (b). This is the blind shape test named as the open route in NOTES. The photographs are private and no image is in this repository. The criteria, the answer key with the controls, the readers' answers, the location check and a script that counts them again are in blind_sign_check/.

**Status of the result.** All readers here are models. By the rule of the README the read share moves only when a person answers blind, and no person has answered this sheet. So the read share stays at the strict count, 549 of 633 (`fraction_read` 0.867), and the figures below are given beside it as the count after the model check.

**Test 1, single signs** (criterion written before the test by our own record, not published before it; blind_sign_check/criterion_1_single_signs.md, SHA-256 900afc1cca7f1cdc9091ef74c9461efe4056c6ce2c6fa9c080556c603b1e7d3b). Two model readers (Claude Opus, Claude Sonnet) got one example image per sign class and 130 crops of one sign each, in random order, without text, word images or key: the disputed positions and 56 controls where both passes agree. Both had 56/56 controls, 32/32 on L and I. A moved word passed only if both chose, at every disputed position, the sign the frozen key turns into the letter of the reading: 53 words passed. A separate model agent, neither builder nor reader, checked the location of the 74 target crops on the photographs and found all of them at the right place.

**Test 2, whole words** (added after the results of test 1 and written before this test; it can only remove words; blind_sign_check/criterion_2_whole_words.md, SHA-256 6e5af07f49dd224b132d562c9b5769503237ba2b407041fe6a52606efdfcc0a2). A single-sign crop does not show how many signs a word has. The eight passed words where one blind pass read a different number of signs were shown whole to two new readers, who listed the signs: words W25, W47 and X09 did not match exactly (one reader did not recognise a sign in W25; both saw one more sign than the reading in W47 and X09). They stay probable.

**Result: 50 of the 69 words pass the model check** (43 in letter 1, 7 in letter 2). The other 19 do not: six have a letter with no sign on the page, ten show another sign than the reading needs in test 1, three were removed by test 2.

| letter | words | sure, strict count (read share) | after the model check |
|---|---|---|---|
| 1 | 545 | 473 (86.8 %) | 516 (94.7 %) |
| 2 | 88 | 76 (86.4 %) | 83 (94.3 %) |
| both | 633 | 549 (86.7 %) | 599 (94.6 %) |

On either count both letters are under 95 %: `read in part`.

## Words that pass the model check

| id (strict_count.md order: W letter 1, X letter 2) | word | line |
|---|---|---|
| W01 | Lieber | r01 |
| W02 | geschriben | r01 |
| W03 | habe | r02 |
| W04 | bliben | r03 |
| W05 | bedurften | r04 |
| W06 | gehabt | r05 |
| W07 | obe | r08 |
| W08 | geben | r09 |
| W09 | geben | r10 |
| W10 | geben | r11 |
| W12 | schriben | r14 |
| W13 | selbes | r14 |
| W14 | vorder | r15 |
| W15 | uber | r16 |
| W16 | velt | r16 |
| W18 | verdragen | r17 |
| W19 | wurden | r17 |
| W21 | dienen | r19 |
| W22 | geschriben | r20 |
| W23 | bestellen | r20 |
| W24 | bi | r20 |
| W27 | geben | r27 |
| W28 | niemt | r27 |
| W30 | umb | r27 |
| W33 | oder | r29 |
| W34 | Korfursten | r30 |
| W36 | disz | r33 |
| W37 | vorgeschriben | r33 |
| W41 | zit | v01 |
| W43 | abe | v02 |
| W44 | besich | v02 |
| W45 | gearbeiden | v03 |
| W48 | gudem | v04 |
| W49 | an | v04 |
| W50 | stan | v04 |
| W51 | gescheiden | v05 |
| W52 | wiszen | v05 |
| W53 | haben | v06 |
| W54 | Godart | v07 |
| W56 | geschriben | v08 |
| W57 | schribe | v08 |
| W58 | geschriben | v10 |
| W59 | zit | v10 |
| X01 | Lieber | L01 |
| X03 | abent | L02 |
| X04 | haben | L04 |
| X05 | sage | L05 |
| X06 | haben | L07 |
| X07 | bestellent | L08 |
| X08 | Heinsberg | L08 |
