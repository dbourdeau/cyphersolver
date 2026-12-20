# Blind reader E: README

Reader: Claude Opus 5.5 (model id claude-opus-5-5), working as blind reader "E". Date: 20 December 2026.
Sources used: only the page images in `blind2/images/` and `blind2/TARGETS.txt`. No other project file was opened (in particular not `targets_internal.tsv`, and nothing under other readers' folders). No web requests. Nothing was decoded; no number or character was chosen for what it would "mean".

Outputs:
- `blind2/E_groups.tsv` (Job 1, 26 four-digit groups)
- `blind2/E_item129.txt` (Job 2, item 129, part06 p012-p017)
- working crops and the small scripts that made them: `blind2/work/`

## Method

Images are 2360 x 3307 px greyscale halftone scans. PIL (Python 3.9 user site; `python3 -E`, because `-I` hides the user-site PIL) was used only to crop, enlarge (LANCZOS), auto-contrast, gamma-stretch, lightly blur (Gaussian r 0.5-1.5, to suppress the halftone screen) and, for a few faint digits, threshold.

Job 1. For each form: half-size page view (1180 x 1653) to fix the line count; a full line at 1.1-2x; the target group at 4-6x (crops about 160-280 x 80-110 px of the original); single digits at 8-12x (crops about 40-80 px). Every doubtful digit was compared with the same digit elsewhere on the same form in the same hand (the hands differ between forms: e.g. the u-form and d-form 4s, the ')'-form 2 without middle cusp vs the 3 with cusp). Line 1 = first handwritten number line, which on part06 p008 and part01 p011 begins with the address word ("peking"/"Pekingyu"). Line 1 on part06 p043 has only four groups. No line/group count was ambiguous enough to change a target; notes in the TSV say where a neighbour is struck through or faint.

Job 2. Grid lines were located by projecting dark pixels (cells about 167 x 81 px). Each page was read from 2-column strips at 1.4x, then every uncertain cell was re-read in labelled cell montages at 2-2.2x (cell crop about 175 x 90 px -> about 380 x 200 px) and, for a few, single cells at 3-4x. Columns are counted from the right among handwritten columns only: the printed form headers (督院電報 自來, 宣統 年 月 日 刻) are skipped, so on p013, p014 and p017 the column numbers run across the header gap (p013: c01-c02 right block, c03-c07 left block; p014: c01-c05, c06-c07; p017: c01-c02, c03-c05). Letter forms were compared across the six pages (montages of recurring glyphs) and doubtful forms left as alternatives rather than settled by sense.

Counts: 43 columns, 849 written cells (p017 c05 has 8 characters, one empty cell, then 馬 in row 10; p017 c05 rows 11-20 and the columns further left are empty), 181 cells doubtful.

Marks and fills worth noting:
- p014 c03 r4 is a handwritten circle ○ (punctuation/space mark) occupying a cell.
- p015 c01 r11, c03 r2, c08 r16: the glyph is shaped exactly like an Arabic numeral "5". Given as [與/5] (與 in the cursive 与 form is the reading I prefer; the shape itself is a "5").
- p017 far-left printed date line 宣統 年 月 日 刻 has 元, 正, 二十一 filled in. 正 is thinner and smaller (hand); 元 and 二十一 are as heavy as the printed type and may be stamped or printed fills. Given as one extra line `p017 date`.
- p012 c02 r9 has a small speck group to the right of the character (not counted as a mark).
- p012: the printed header line has a dot between 電報 and 自; not transcribed.

Recurring doubtful glyph classes (the same written form each time; alternatives in order of preference):
- [矣/無]: dot + two short strokes + a long stroke sweeping down-left. The hand's clear 無 (p016 c06 r16) is a different form (𠂉 + 业 + long horizontal), and 乞 (p017 c04 r20) ends in an upward hook, so 矣 is preferred.
- [無/出]: two small 'ㄩ' over a long horizontal (p016 c01 r10, c05 r2); close to the clear 無 but without the top 𠂉.
- [兆/北]: two 'ノし' strokes with small dots, unlike the regular-script 北 of p012 c01 r1.
- [此/皆]: 'ㄓヒ' with a tail; clear 皆 (p012 c08 r15, p014 c01 r12) and clear 此 (p012 c02 r12, p014 c02 r19) both resemble it.
- [各/多]: 'ク' + loop + tail.
- [如/始]: 'め' + loop with a long descender.
- [法/佐]: single vertical + 'ナ' + loop.
- [難/確] / [碼/確] / [能/難]: 'ヌ'+隹, 石+'ろ', and 'ム夕'+'ミ' respectively; kept apart because the strokes differ.
- [包/色]: 'ㄈ' over 'ㄷ' with a hooked base.
- [甚/去]: '十' + 'ㄐ' + loop.
- [今/令], [將/的], [章/幸], [宮/富], [省/有], [行/約]: as written.

## Every doubtful cell (page, column, row)
- [矣/無]: p012 c05 r2; p012 c08 r7; p012 c08 r16; p013 c01 r9; p013 c04 r20; p013 c05 r6; p013 c05 r20; p013 c06 r20; p014 c02 r4; p014 c04 r12; p015 c01 r14; p015 c04 r12; p015 c04 r20; p015 c08 r7; p017 c04 r8
- [各/多]: p012 c03 r7; p013 c01 r15; p013 c06 r5; p014 c04 r10; p014 c06 r17; p015 c03 r1; p015 c03 r10; p015 c05 r17; p016 c07 r15
- [兆/北]: p012 c03 r13; p012 c07 r19; p014 c01 r4; p014 c02 r5; p015 c07 r8; p015 c07 r19; p017 c01 r12
- [此/皆]: p014 c02 r3; p014 c04 r15; p015 c02 r4; p015 c06 r7; p016 c02 r11; p017 c01 r19
- [法/佐]: p012 c03 r12; p014 c04 r2; p015 c01 r9; p016 c01 r18; p016 c03 r11
- [今/令]: p012 c08 r14; p013 c01 r14; p014 c07 r7; p015 c02 r20; p016 c05 r10
- [如/始]: p012 c03 r11; p014 c04 r1; p015 c01 r8; p016 c01 r17
- [宮/富]: p012 c02 r10; p012 c07 r8; p017 c04 r5
- [將/的]: p012 c06 r8; p014 c03 r14; p015 c05 r16
- [難/確]: p013 c01 r10; p014 c01 r13; p014 c04 r14
- [其/共]: p013 c03 r7; p017 c02 r16; p017 c03 r7
- [與/5]: p015 c01 r11; p015 c03 r2; p015 c08 r16
- [包/色]: p015 c01 r12; p015 c07 r17; p016 c01 r11
- [海/滿]: p012 c04 r18; p017 c02 r7
- [處/慮]: p012 c05 r8; p016 c03 r16
- [院/既]: p012 c06 r1; p015 c04 r6
- [交/文]: p012 c06 r12; p013 c05 r12
- [報/扱]: p013 c01 r18; p013 c03 r3
- [按/接]: p013 c02 r20; p016 c05 r1
- [行/約]: p014 c01 r10; p017 c02 r2
- [章/幸]: p014 c06 r16; p015 c07 r4
- [省/有]: p015 c02 r6; p015 c02 r17
- [碼/確]: p015 c02 r18; p015 c04 r13
- [亦/示]: p015 c04 r14; p017 c01 r1
- [無/出]: p016 c01 r10; p016 c05 r2
- [能/難]: p016 c02 r14; p016 c06 r13
- [甚/去]: p016 c04 r17; p017 c05 r8
- [東/稟]: p012 c02 r9
- [規/視/現]: p012 c02 r11
- [誘/謗]: p012 c03 r1
- [了/予]: p012 c03 r4
- [僅/債]: p012 c03 r14
- [備/傷]: p012 c04 r19
- [盡/畫]: p012 c05 r9
- [務/多]: p012 c06 r2
- [係/價]: p012 c07 r7
- [国/由]: p012 c07 r20
- [宜/宣]: p012 c08 r1
- [課/謀]: p012 c08 r9
- [族/旅]: p012 c08 r18
- [蓋/盡]: p012 c08 r19
- [抵/搜]: p013 c02 r4
- [攤/排]: p013 c02 r9
- [被/核]: p013 c02 r19
- [因/內]: p013 c04 r1
- [為/?]: p013 c04 r2
- [迴/通]: p013 c04 r6
- [因/日]: p013 c04 r11
- [難/殖]: p013 c04 r12
- [倍/佰]: p013 c04 r14
- [流/疏]: p013 c06 r11
- [爪/瓜]: p013 c06 r14
- [苟/芍]: p013 c06 r18
- [象/豢]: p013 c06 r19
- [訂/記]: p013 c07 r19
- [見/兄]: p014 c01 r16
- [頒/頗]: p014 c02 r7
- [解/能]: p014 c02 r14
- [演/寅]: p014 c03 r11
- [與/去]: p014 c03 r15
- [在/至]: p014 c04 r8
- [員/見]: p014 c04 r11
- [辯/辦]: p014 c04 r13
- [超/趁]: p014 c04 r18
- [擬/?]: p014 c05 r1
- [家/處]: p014 c05 r4
- [每/無]: p014 c05 r14
- [辦/亦]: p014 c06 r20
- [捐/指]: p014 c07 r2
- [英/莫]: p014 c07 r3
- [言/?]: p014 c07 r18
- [出/去]: p014 c07 r19
- [異/莫]: p015 c01 r15
- [求/永]: p015 c02 r12
- [寓/害]: p015 c02 r13
- [千/干]: p015 c03 r11
- [夜/衣]: p015 c03 r16
- [自/有]: p015 c03 r20
- [列/別]: p015 c04 r1
- [涉/陟]: p015 c05 r1
- [藉/籍]: p015 c05 r8
- [而/兩]: p015 c06 r3
- [准/淮]: p015 c06 r4
- [實/美]: p015 c06 r19
- [傷/仍]: p015 c08 r9
- [惟/准]: p015 c08 r10
- [決/次]: p015 c08 r15
- [明/略]: p015 c08 r18
- [仍/似]: p015 c08 r19
- [速/運]: p016 c02 r7
- [幣/市]: p016 c02 r8
- [果/采]: p016 c02 r13
- [則/罰]: p016 c02 r17
- [蘇/?]: p016 c02 r20
- [令/今]: p016 c03 r4
- [並/其]: p016 c03 r5
- [皆/此]: p016 c03 r12
- [經/繳]: p016 c06 r9
- [至/玉]: p016 c06 r17
- [出/生]: p016 c07 r12
- [與/乃]: p016 c07 r13
- [成/威]: p016 c08 r9
- [撓/挽]: p016 c08 r20
- [當/富]: p017 c01 r2
- [後/復]: p017 c03 r14
- [恩/思]: p017 c04 r6
- [德/復]: p017 c04 r7
- [縷/續]: p017 c04 r17
- [載/裁]: p017 c05 r1
- [鈞/約]: p017 c05 r2
- [乃/及]: p017 c05 r4
