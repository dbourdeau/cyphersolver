# P151: Zabłocki No 151, Berlin 4 Dec 1790 (training pair)

Status: in progress (training pair for the Zabłocki key; not a finished target, no write-up). Read by one AI reader on 3 Dec 2026. No person has checked any group. Nothing here was sent, filed or posted.

## Headers (confirmed at full size on both sides)
- Cipher, AGAD ZbPop 14 scan 153, right page (leaf 141, old 235): "N.ro 151." and "Berlin ce 4 Decembre 1790." The left page of scan 153 is the clear end of No 150 (not used).
- Clear copy, ZbPop 372 scan 877 (leaf 1103): "Berlin ce 4. Decembre 1790." and "N.o 151." Number and date agree on both sides.
- Extent, cipher: s153 R 18 lines, s154 L 19 lines, s154 R 19 lines, s155 L 2 lines = 58 lines, 708 groups. Catchwords (2770, 436, 3017) are repeated at the top of the next page and counted once. On s155 L the cipher is followed by two paragraphs en clair and the signature. s155 R is No 152 (7 Dec 1790): not read.
- Extent, clear copy: s877 (one page), s878 (two pages); s879 is blank. The clear copy also carries the two en clair paragraphs.
- No barred scan was fetched or opened. Scans fetched: ZbPop 14 s153, s154, s155; ZbPop 372 s877, s878, s879.

## Method
- Line strips at 2x in two halves for all 58 lines (view/c*.jpg). Zooms at 3.5x to 4x only for a list of doubts (view/zf1, zf2, zf3: about 45 spots). Not every 3 and 5 was zoomed past 2x: this is the main limit of the transcription.
- 3 against 5 in this hand: 5 has one bowl and a detached tick at top right; 3 has two bowls. Before a 7 the tick of a 5 sits next to the hook of the 7 and the two are hard to tell apart at 2x (1037/1057, 1537/1557). Five such groups were changed after the zoom.
- key_v6_1.tsv was used to anchor the alignment. Where the digits were undecided on the image the group is X; a reading was not taken from the key against the image (2232 is kept as read although the key has 2252 Brandebourg).
- Automatic splitting of lines into groups failed (groups stand as close as digits), so zooms were cut by line fraction; scripts in ../scripts_P131_151/.

## Counts (by script: ../scripts_P131_151/stats.py align_No151.txt; output in work/stats.txt)
- 58 cipher lines, 708 groups: S 398, P 158, T 122, X 19, N 11 (398 + 158 + 122 + 19 + 11 = 708). 7 groups underlined (straight).
- 328 distinct codes; 99 are not in key_v6_1 by exact code (86 of them also absent as a bare number).
- First pass against final: 16 groups changed after the zooms (listed by the diff in the run; 14 of them are a 3/5 change, one is 3146 -> 346, one 341 -> 541).

## What the pair shows (to be tested, not claimed)
1. No preamble and no closing groups in this despatch: the first group is the first word (3014 en), the last is a stop.
2. 3371 before a new paragraph twice (s154 L10, L14); a third paragraph break has 2141 1350 3371 (s154 R05). 1350 was one of the three preamble groups of No 200.
3. Groups 200 away from the usual code, read clearly at 4x: 3345 for être (3145 on s153 R06), 3328 for est (3128), 3314 for Envoyé (3114 twice on s154 R07-R08), 3181 for the full stop (3381), 3178 for a comma (3378), and 3361 where the clear copy has "exemple" (3161 would be expected by the alphabet; 3361 is guerre on s154 R04). Whether these are slips of the cipher clerk, variants, or my misreading of the second digit is not settled. They are T or X in the alignment.
4. Underlining: seven groups under one straight line (s154 R17) match the words underlined in the clear copy ("et dont quelqu'un convient aussi"). The underline carries text; it is not a null mark. No wavy underline was seen.
5. Small letters under groups: 1616a, 2734c, 2473b (twice), 2451a, 2170a, 1536a, 2235a (twice), 1637a, 2471b, 538b, 1153b, 2060b (twice), 71c, 1623a, 1366c, 1150b, 484a, 436c, 3354b, 2035b, 1122b, 2271a, 1376d, 1213b, 2781a, 2222c, 2223a, 3010a, 2480c. 2734c has no counterpart in the clear copy.
6. 2002 = -an- in two words (Sp-an-da-u, Or-an-ge); key_v6_1 has 2002 Poto- (T).

## Disagreements between cipher and clear copy (X or N)
- s153 R06 2833 (dict-): third digit 3 or 5 not settled.
- s153 R07 260 where the clear copy has "lieu" (260 = leur four lines on; lieu = 267).
- s153 R12 256 (les) where the clear copy has "le".
- s154 L04 741 (pas) where the clear copy has "par" (714).
- s154 L06 3361 where the clear copy has "exemple".
- s154 L07 2232 for Brandebourg (key 2252).
- s154 L08 1703 where the clear copy has "rang".
- s154 L11 636 between "mander" and "-ble-ment" (clear: humblement); 1041 (qu'il) where the clear copy has "qui".
- s154 L13 346: first digit over a blot.
- s154 L16 1377 after "doi-": the clear copy has "doit" with a struck ending, perhaps "doive"; 1577 = -ve in the key. Not zoomed.
- s154 L19 and R17 1557 (un): third digit unsure. s154 L19 2361 where the clear copy has "autre".
- s154 R03 484 (ne) before "doit": not in the clear copy (N).
- s154 R05 3378 where the clear copy has a full stop; 2141 1350 without counterpart (N).
- s154 R08 43 (-ie-): 3 or 5 unsure. s154 R13 1037 where Re- stands (1057 elsewhere).
- s155 L01 3178 for a comma. s155 L02 3018 where the clear copy has "ma".
- Seven commas (3378) and one 2734c have no counterpart in the clear copy (N).

## New codes against key_v6_1 and value conflicts
See work/stats.txt (full list). Conflicts with S or P values of the key: 3063 (key encore/S; here emporté, read 3063 at 2x, encore is 3065 three times in this despatch); 1222 (key Russe/P; here Russie); 3377 (key ":"; here also for ";" and "."). 23 codes that are T in the key get a different value here (listed in work/stats.txt), among them 2002, 3133 (Etat), 1051 (qu'on), 3064 (encor), 63 (il est).

## Doubts left for a second reader
- Every group with a 3 or a 5 that was not zoomed past 2x (most of them). Priority: the x37/x57 groups (1237, 1337, 2137, 2337, 2737 were read with 3; 1057, 1557 with 5).
- The splits marked T (vo-eu, gra-ti-tu-de, W-oel-ner, é-mis-sa-ire, vraisemb-lance, Fin-ances).
- Clear copy s877 was read from the overview image, not from full-size crops.

## Files
- align_No151.txt (alignment, format of align_v6_1_pairs.txt), clear_No151.txt, NOTES.md, FREEZE.txt
- work/cipher_v0.txt (first pass with doubt marks), work/pages.cfg (line geometry), work/zoom1-3.txt, work/stats.txt; view/ (crops); raw/ (scans as downloaded).
