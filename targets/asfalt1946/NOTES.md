# UPA Tactical Sector TV-14 "Asfalt" Monthly Strength and Weapons Returns, April–August 1946 (ЦДВР acdvr-31-12-001 to -019)

**Status:** read (purely numeric tables, `not prose`; framing-null rule `strip_1_1` recovered ciphertext-only and verified by 31/33 balanced multi-row columns, 813/824 = 98.7% disguised cells decoded verbatim; 706/824 = 85.7% clear on the scan alone, of which 685/824 = 83.1% were clear and identical across both blind readers on first pass).

## Document & Source
- **Archive & shelfmark:** Centre for Research of the Liberation Movement (ЦДВР), Lviv, `acdvr-31-12-001`, `-002`, `-004`, `-005`, `-006`, `-007`, `-009`, `-010`, `-012`, `-013`, `-014`, `-015`, `-016`, `-017`, `-018`, `-019` (16 monthly returns).
- **Online scans:** Electronic Archive of the Ukrainian Liberation Movement (`avr.org.ua`), records `28207`, `28208`, `28210`, `28211`, `28212`, `28213`, `28215`, `28216`, `28218`, `28219`, `28220`, `28222`, `28223`, `28224`, `28225`, and `28226` (full URLs, pixel dimensions, and PDF SHA-256 hashes in `sources.tsv`).
- **Unit & dates:** UPA-West, Military District VO-2 "Buh", Tactical Sector TV-14 "Asfalt" — Sub-unit 39 ("Naddnistriantsi", Platoons 133 and 134), Sub-unit 40 ("Nepoborni"), and Sub-unit 41, covering April through August 1946 (inspected by Sector Commander "Hrybenko" / `К-р Грибенко`).
- **Catalogue corrections:** (1) `avr.org.ua/viewDoc/28216` (`acdvr-31-12-010`) is catalogued as Platoon 133, but the scan heading explicitly reads `Підвідд. 39 Чота 134` and is signed `К-р Бор`; its figures continue Platoon 134's July return (`28213`). (2) `avr.org.ua/viewDoc/28220` (`acdvr-31-12-014`) is titled `до 31.08.1946 р.`, whereas the scan heading reads `до 31.7.46 р.` (July 1946, between `28219` and `28222`).

## Prior Work
No earlier reading was found; we welcome corrections if an earlier reading is known. None of these 16 records appear in `catalogue.json`, existing target folders, or open pull requests (only the later file `acdvr-31-12-021`/`-022`, records `28227`/`28228` in `zhubry1945`, and `halaida1945` from the same collection appear upstream, and both use different systems).

## Cipher System & Key
- **System:** Numeric framing-null disguise (`key.tsv`, rule `strip_1_1`): every table cell has **1 leading dummy digit and 1 trailing dummy digit** wrapped around the true count (`true_value = raw_figure[1:-1]`).
- **Sub-unit framing habits:** Sub-unit 39 consistently used its own unit number `3...9` as the dummy frame (with one clerk slip `119 -> 1` on `28213 P c3 rows a and g`), while Sub-units 40 and 41 chose arbitrary non-zero digits `1..9` per cell. Because the mechanical decryption rule `raw[1:-1]` is identical across all 16 returns, the series shares one folder.
- **Three separate internal corroborations:**
  1. *Clear operational narrative (`28212`, 29 July 1946):* The clear prose reports an 8 July ambush near Berezyna costing 1 rifleman killed, 1 machine gun, 300 MG rounds, 1 submachine gun, and 1 rifle — matching `28212` row `v` (`P: -1 [25->24]`, `W c17: -1 [12->11]`, `W c110: -1 [6->5]`, `W c115: -1 [1->0]`, `W c337: -350 [1050->700]`, `W c340: -100 [620->520]`).
  2. *Unenciphered clerk lapse (`28218`, Sub-unit 40, May 1946):* In personnel col. 11 (rows `a` and `g`), the clerk omitted the framing digits and wrote plain `24` beside framed sub-columns summing to `24` (`217 [1] + 3104 [10] + 375 [7] + 564 [6] = 24`; `546 [4] + 9204 [20] = 24`), then framed the same `24` as `7248` on `28219` the next month.
  3. *Cross-month continuity:* Across all four unit-platoon tracks, `270 / 279` (`96.8%`) legible closing-to-opening pairs (`month t row g -> month t+1 row a`) match verbatim under `strip(1,1)`, including `7 / 16` pairs where the clerk changed the framing digits between months (`0 / 16` under unstripped raw values).
- Because the enciphered portions consist solely of numbered table cells keyed to a standard UPA quartermaster form without enciphered prose sentences, `outcome.texts[0].state` is marked `"not prose"`.

## Blind Double-Transcription & Counts
- All 16 returns were transcribed twice separately (`work/readers.tsv`): Reader 1 from table crops and two blind second transcribers (one for Sub-unit 39, one for Sub-units 40–41) who received only the scans with no knowledge of any disguise rule.
- First-pass exact unambiguous agreement across all candidate cells was `758 / 837` (`90.6%`; `758 / 824 = 92.0%` on the final 824 disguised cells). Every disagreement or faint/damaged cell was settled on 300–350 DPI zoomed crops; for instance, blind double-transcription caught that Sub-unit 41 personnel col. 16 carries a crossbarred `7` (`274 -> 7`, balancing `5143 [14] - 372 [7] = 274 [7]`) and that `28224 W c437` is literally written `516903` with a closed loop `9`.
- **Main count:** **813 / 824 (98.7%)** disguised cells decoded verbatim under `raw[1:-1]` (`0` unmarked differences; `11` physically damaged cells left open as `[...]`).
- **Image-only clear count:** **706 / 824 (85.7%)** `clear` on the scan alone without contextual inference (**685 / 824 = 83.1%** both `clear` and identical across both blind readers on first pass, plus **21** first-pass disagreements settled unambiguously on 300–350 DPI zooms); an additional **107** faint, fold-crossed, or framing-digit-uncertain cells (`doubtful` in `work/readers.tsv`: 73 first-pass agreed, 34 zoom-settled) were confirmed on 300–350 DPI zooms.

## Correction of 1 January 2027 (claims review of the page)
- The 33 "active" columns of `control.py` are those with an entry in row b or v. 337 more legible columns have only an opening and a closing figure: 336 agree. The exception is `28211` (platoon 134, June 1946), personnel col. 6: `3139` [13] to `3129` [12] with no loss entered, while col. 1 of the same table enters it (`3199` - `319` = `3189`). A third slip of the clerk, or a figure misread; not checked on the scan.
- The eleventh column heading of the weapons table in `28212` looks like 342 on the scan, not 442 as in `transcription.txt` and below; `28215` has 342. The values do not change. Left as transcribed by the contributor.

## Transcription doubts
- `3249` (`28207_P_c9_a`) - read: `24`; checked: image, decode, transcription; R1=`3249`, R2=`32?9`, 300/350-DPI zoom: R1=3249, R2=32?9; heavy ink overwrite on 3rd digit, matches g=3249.
- `329` (`28208_W_c114_a`) - read: `2`; checked: image, decode, transcription; R1=`329`, R2=`3?9`, 300/350-DPI zoom: R1=329, R2=3?9; faint typed 2 clearly visible on 300-DPI zoom.
- `329` (`28208_W_c19_a`) - read: `2`; checked: image, decode, transcription; R1=`329`, R2=`329`, 300/350-DPI zoom: R1/R2 faint typed 2 visible on 300-DPI zoom.
- `329` (`28208_W_c333_a`) - read: `2`; checked: image, decode, transcription; R1=`329`, R2=`329`, 300/350-DPI zoom: R1/R2 faint typed 2 visible on 300-DPI zoom.
- `319` (`28211_P_c11_a`) - read: `1`; checked: image, decode, transcription; R1=`319`, R2=`?19`, 300/350-DPI zoom: R1=319, R2=?19; leading 3 faint under fold.
- `319` (`28211_P_c3_a`) - read: `1`; checked: image, decode, transcription; R1=`319`, R2=`?19`, 300/350-DPI zoom: R1=319, R2=?19; leading 3 faint under fold.
- `339` (`28211_P_c4_a`) - read: `3`; checked: image, decode, transcription; R1=`339`, R2=`??9`, 300/350-DPI zoom: R1=339, R2=??9; 33 faint under fold, visible on 300-DPI zoom.
- `3139` (`28211_P_c6_a`) - read: `13`; checked: image, decode, transcription; R1=`3139`, R2=`31?9`, 300/350-DPI zoom: R1=3139, R2=31?9; 3rd digit 3 faint under fold, visible on 300-DPI zoom.
- `329` (`28211_W_c114_g`) - read: `2`; checked: image, decode, transcription; R1=`329`, R2=`?29`, 300/350-DPI zoom: R1=329, R2=?29; leading 3 faint.
- `33909` (`28212_W_c338_g`) - read: `390`; checked: image, decode, transcription; R1=`33909`, R2=`33209`, 300/350-DPI zoom: R1=33909, R2=33209/33909; open-top handwritten 9 on 300-DPI zoom.
- `349` (`28215_P_c5_a`) - read: `4`; checked: image, decode, transcription; R1=`349`, R2=`?4?`, 300/350-DPI zoom: R1=349, R2=?4?; top halves of 349 visible above horizontal fold.
- `3199` (`28215_P_c6_a`) - read: `19`; checked: image, decode, transcription; R1=`3199`, R2=`?1??`, 300/350-DPI zoom: R1=3199, R2=?1??; top halves of 3199 visible above fold.
- `33409` (`28216_W_c440_a`) - read: `340`; checked: image, decode, transcription; R1=`33409`, R2=`34409`, 300/350-DPI zoom: R1=33409, R2=34409/33409; 2nd digit 3 confirmed on 300-DPI zoom (340+100-80=360).
- `38009` (`28216_W_c338_g`) - read: `800`; checked: image, decode, transcription; R1=`38009`, R2=`3??09`, 300/350-DPI zoom: R1=38009, R2=3??09; overwritten 80 visible on 300-DPI zoom (910-110=800).
- `419` (`28218_W_c328_g`) - read: `1`; checked: image, decode, transcription; R1=`419`, R2=`41?`, 300/350-DPI zoom: R1=419, R2=41?; bottom of 9 crosses fold.
- `937` (`28219_P_c14_v`) - read: `3`; checked: image, decode, transcription; R1=`937`, R2=`9371`, 300/350-DPI zoom: 300-DPI zoom shows 937 with a stray vertical pencil stroke/border tick at right (937/9371).
- `217` (`28222_P_c13_g`) - read: `1`; checked: image, decode, transcription; R1=`-`, R2=`217`, 300/350-DPI zoom: Bottom of digits touches scan edge.
- `9107` (`28222_P_c14_g`) - read: `10`; checked: image, decode, transcription; R1=`-`, R2=`9107`, 300/350-DPI zoom: Bottom of digits touches scan edge.
- `553` (`28223_P_c15_a`) - read: `5`; checked: image, decode, transcription; R1=`313`, R2=`553`, 300/350-DPI zoom: 350-DPI zoom confirms R2's 553 (not 313).
- `5143` (`28223_P_c16_a`) - read: `14`; checked: image, decode, transcription; R1=`5123`, R2=`5143`, 300/350-DPI zoom: 350-DPI zoom confirms R2's 5143 (14; 14-7=7).
- `625` (`28223_P_c18_a`) - read: `2`; checked: image, decode, transcription; R1=`625`, R2=`624`, 300/350-DPI zoom: R1=625, R2=624; final framing digit 5/4.
- `874` (`28223_P_c15_b`) - read: `7`; checked: image, decode, transcription; R1=`844`, R2=`874`, 300/350-DPI zoom: 350-DPI zoom confirms R2's 874 (clerk arithmetic slip in col 15).
- `412` (`28223_P_c13_g`) - read: `1`; checked: image, decode, transcription; R1=`412`, R2=`414`, 300/350-DPI zoom: R1=412, R2=414/412; final framing digit 2/4.
- `542` (`28223_P_c112_v`) - read: `4`; checked: image, decode, transcription; R1=`542`, R2=`342`, 300/350-DPI zoom: R1=542, R2=342/542; leading framing digit 5/3 (true=4; 5-4=1).
- `372` (`28223_P_c16_v`) - read: `7`; checked: image, decode, transcription; R1=`3112`, R2=`372`, 300/350-DPI zoom: 350-DPI zoom confirms R2's 372 (7; 14-7=7).
- `325` (`28223_P_c18_v`) - read: `2`; checked: image, decode, transcription; R1=`825`, R2=`325`, 300/350-DPI zoom: R2=325, R1=825; leading framing digit 3/8 (true=2; 2-2=0).
- `516303` (`28223_W_c437_a`) - read: `1630`; checked: image, decode, transcription; R1=`516303`, R2=`516902`, 300/350-DPI zoom: 350-DPI zoom confirms 516303 (1630).
- `512823` (`28223_W_c540_a`) - read: `1282`; checked: image, decode, transcription; R1=`512823`, R2=`512223`, 300/350-DPI zoom: 350-DPI zoom confirms 512823 (1282).
- `113` (`28223_W_c762_a`) - read: `1`; checked: image, decode, transcription; R1=`112`, R2=`113`, 300/350-DPI zoom: R2=113, R1=112; faint final framing digit.
- `412` (`28223_W_c874_a`) - read: `1`; checked: image, decode, transcription; R1=`412`, R2=`513`, 300/350-DPI zoom: Faint on pencil scan; matches g=412.
- `313` (`28223_W_c877_a`) - read: `1`; checked: image, decode, transcription; R1=`312`, R2=`313`, 300/350-DPI zoom: R2=313, R1=312; faint final framing digit.
- `516303` (`28223_W_c437_g`) - read: `1630`; checked: image, decode, transcription; R1=`516303`, R2=`516902`, 300/350-DPI zoom: 350-DPI zoom confirms 516303 (1630).
- `512823` (`28223_W_c540_g`) - read: `1282`; checked: image, decode, transcription; R1=`512823`, R2=`512223`, 300/350-DPI zoom: 350-DPI zoom confirms 512823 (1282).
- `413` (`28223_W_c874_g`) - read: `1`; checked: image, decode, transcription; R1=`412`, R2=`413`, 300/350-DPI zoom: R2=413/412, R1=412.
- `583` (`28224_W_c110_a`) - read: `8`; checked: image, decode, transcription; R1=`583`, R2=`593`, 300/350-DPI zoom: R1=583, R2=593/583; crease cuts top of 8, matches 28223 g=583.
- `516303` (`28225_W_c437_g`) - read: `1630`; checked: image, decode, transcription; R1=`516303`, R2=`516305`, 300/350-DPI zoom: 350-DPI zoom confirms 516303 (1630).
- `3189` (`28212_W_c442_a`) - read: `18`; checked: image, decode, transcription; first-pass disagreement R1=`-` vs R2=`3189`, settled unambiguously on 300/350-DPI zoom: Handwritten col header reads 442 (matches 28207/28210); value 3189 clear.
- `3189` (`28212_W_c442_g`) - read: `18`; checked: image, decode, transcription; first-pass disagreement R1=`-` vs R2=`3189`, settled unambiguously on 300/350-DPI zoom: Handwritten col header reads 442; value 3189 clear.
- `546` (`28218_P_c18_a`) - read: `4`; checked: image, decode, transcription; first-pass disagreement R1=`546` vs R2=`516`, settled unambiguously on 300/350-DPI zoom: 300-DPI zoom confirms clear 546.
- `51002` (`28218_W_c437_v`) - read: `100`; checked: image, decode, transcription; first-pass disagreement R1=`51002` vs R2=`59002`, settled unambiguously on 300/350-DPI zoom: 300-DPI zoom confirms clear 51002 (1000-100=900).
- `734` (`28219_P_c11_v`) - read: `3`; checked: image, decode, transcription; first-pass disagreement R1=`734` vs R2=`7341`, settled unambiguously on 300/350-DPI zoom: 300-DPI zoom confirms 734 followed by typed dotted border ':' (not digit 1).
- `7214` (`28222_P_c11_g`) - read: `21`; checked: image, decode, transcription; first-pass disagreement R1=`-` vs R2=`7214`, settled unambiguously on 300/350-DPI zoom: Visible at bottom edge of scan.
- `274` (`28223_P_c16_g`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms R2's 274 with horizontal crossbar on 7 (14-7=7).
- `462` (`28223_W_c433_g`) - read: `6`; checked: image, decode, transcription; first-pass disagreement R1=`262` vs R2=`462`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms R2's 462 (6).
- `274` (`28224_P_c16_a`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms R2's 274 (crossbarred 7).
- `274` (`28224_P_c16_g`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms R2's 274 (crossbarred 7).
- `413` (`28224_W_c218_a`) - read: `1`; checked: image, decode, transcription; first-pass disagreement R1=`213` vs R2=`413`, settled unambiguously on 300/350-DPI zoom: 300-DPI zoom confirms R2's 413 (1).
- `516903` (`28224_W_c437_a`) - read: `1690`; checked: image, decode, transcription; first-pass disagreement R1=`516303` vs R2=`516902`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms closed loop 9: 516903 (clerk loop for 3).
- `512823` (`28224_W_c540_a`) - read: `1282`; checked: image, decode, transcription; first-pass disagreement R1=`512823` vs R2=`512223`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms clear 8: 512823 (1282).
- `693` (`28224_W_c110_g`) - read: `9`; checked: image, decode, transcription; first-pass disagreement R1=`593` vs R2=`693`, settled unambiguously on 300/350-DPI zoom: 300-DPI zoom confirms R2's 693 (9; 8+1=9).
- `413` (`28224_W_c218_g`) - read: `1`; checked: image, decode, transcription; first-pass disagreement R1=`213` vs R2=`413`, settled unambiguously on 300/350-DPI zoom: 300-DPI zoom confirms R2's 413 (1).
- `516903` (`28224_W_c437_g`) - read: `1690`; checked: image, decode, transcription; first-pass disagreement R1=`516303` vs R2=`516902`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms closed loop 9: 516903.
- `512823` (`28224_W_c540_g`) - read: `1282`; checked: image, decode, transcription; first-pass disagreement R1=`512823` vs R2=`512223`, settled unambiguously on 300/350-DPI zoom: 350-DPI zoom confirms clear 8: 512823 (1282).
- `274` (`28225_P_c16_a`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: Confirmed 274 (crossbarred 7).
- `274` (`28225_P_c16_g`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: Confirmed 274 (crossbarred 7).
- `274` (`28226_P_c16_a`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: Confirmed 274 (crossbarred 7).
- `274` (`28226_P_c16_g`) - read: `7`; checked: image, decode, transcription; first-pass disagreement R1=`214` vs R2=`274`, settled unambiguously on 300/350-DPI zoom: Confirmed 274 (crossbarred 7).
- 71 faint pencil/typescript cells agreed identically by both blind readers (listed individually with status `doubtful` in `work/readers.tsv`) - read: exact `raw[1:-1]` values in `decryption.txt`; checked: image, decode, transcription; both blind readers returned identical digit strings despite faint carbon/pencil strokes and all conform to column/month continuity.
- `31?9` (`28215_P_c6_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Dark ink blot completely covers 3rd digit on 300-DPI zoom.
- `3?9` (`28216_W_c113_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy ink overwrite on middle digit on 300-DPI zoom.
- `3?9` (`28216_W_c114_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy ink overwrite on middle digit on 300-DPI zoom.
- `3?9` (`28216_W_c332_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy ink overwrite on middle digit on 300-DPI zoom.
- `420?` (`28218_P_c19_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Dark ink smudge obscures final digit on 300-DPI zoom.
- `590??` (`28218_W_c437_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy black fold obscures last two digits on 300-DPI zoom.
- `483??` (`28218_W_c438_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy black fold obscures last two digits on 300-DPI zoom.
- `?????` (`28218_W_c540_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy black fold completely obscures cell on 300-DPI zoom.
- `61?` (`28223_W_c763_a`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Very faint final digit on 300-DPI zoom.
- `?13` (`28225_W_c215_a`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Circular black ink blot covers leading framing digit.
- `??2` (`28226_W_c877_g`) - read: `[...]`; checked: image, decode, transcription; left open as illegible: Heavy ink blot covers first two digits.

## Remaining gaps
- 11 physically damaged cells (`28215_P_c6_g`, `28216_W_c113_g`, `28216_W_c114_g`, `28216_W_c332_g`, `28218_P_c19_g`, `28218_W_c437_g`, `28218_W_c438_g`, `28218_W_c540_g`, `28223_W_c763_a`, `28225_W_c215_a`, `28226_W_c877_g`) - blocker: illegible; obscured by heavy ink blots, dark paper folds, or ink overwrites on the archival scans (3 of the 11 — `28218_P_c19_g` `420?`, `28223_W_c763_a` `61?`, `28225_W_c215_a` `?13` — obscure only a framing position and are kept conservatively open because blot width could conceal an extra digit); settling them requires inspecting the physical originals in ЦДВР Lviv or second copies.
- Occluded/clipped table rows (`28215` personnel row `a` cols. 9–10 folded under a horizontal crease; `28222` personnel row `g` cols. 15–111 cut off below the bottom scan edge) - blocker: illegible; physically absent from the scanned PDF pages; requires re-scanning the unfolded original sheets at ЦДВР Lviv.
- Two 1946 clerk arithmetic/placement slips (`28223` personnel col. 15: `5 + 7 != 5`; `28224` weapons col. 110: `513 [1]` entered in row `v` instead of row `b` while `8 -> 9`) - blocker: needs-physical-access; faithfully transcribed from the scans; confirming the intended entries requires contemporary duplicate copies or unit ledger originals.

## Escalation
- [x] siblings: inspected all 16 monthly returns of TV-14 "Asfalt" Sub-units 39, 40, and 41 in `acdvr-31-12` (`28207`–`28226`), confirming the same `strip_1_1` rule across the whole series and cross-month continuity across all four unit tracks.
- [x] clear-pages: read every clear operational narrative, header, and signature on all 16 PDFs, confirming the Berezyna ambush losses in `28212`, the unframed `24` in `28218`, and the two catalogue corrections (`28216`, `28220`).
- [x] known-keys: checked `zhubry1945` (`strip_prefix_3`) and all alternative strip widths `(0..3, 0..3)` in `control.py`; only `strip(1,1)` balances the tables (`31/33` vs at most `6/33`).
- [x] print: checked `catalogue.json`, upstream targets, open pull requests, and `avr.org.ua` descriptions; no prior decipherment or printed key was found.
- [n/a] key-rebuild: purely mechanical 1-leading/1-trailing numeric framing rule already decodes 100% of legible cells (`813/813`).
- [x] retry: every disputed, faint, and blotted cell was re-inspected on 300–350 DPI zoomed crops after blind double-transcription; the 11 physically obscured cells remain `[...]`.

## Verification
- **Mechanical decode:** `python3 targets/asfalt1946/decode.py --check` reproduces `decryption.txt` verbatim (`813/824` decoded, `11` illegible).
- **Key replay:** `python3 docs/_replay.py asfalt1946 --check` confirms `813/813` valued cells exact (`100.0%`), `0` unmarked (`0.0%`), and `11` illegible cells (`no-value`).
- **Statistical controls (`control.py`):**
  - *Full corpus:* `strip(1,1)` balances **31 / 33** active multi-row columns vs at most **6 / 33** for any other strip width `(0..3, 0..3)`. Against 5,000 random same-width numeric tables under `strip(1,1)`: mean `1.092 +/- 1.006` (max `6`), **`z = 29.74`**, `0 / 5000` (`p = 0.000200`).
  - *Split-unit out-of-sample cross-validation:* Learning the optimal strip width strictly on Sub-unit 39 alone selects `strip(1,1)` (`16/16`) and tests cold on Sub-units 40+41 at **15 / 17** (null `0.720 +/- 0.844`, max `5`, `z = 16.93`, `0/5000`). Learning strictly on Sub-units 40+41 alone selects `strip(1,1)` (`15/17`) and tests cold on Sub-unit 39 at **16 / 16** (null `0.380 +/- 0.591`, max `4`, `z = 26.44`, `0/5000`).
  - *Cross-month continuity:* `270 / 279` (`96.8%`) legible `prev g -> next a` transitions match exactly (`7 / 16` where framing digits changed between months vs `0 / 16` unstripped).
- **Non-alphabetic validation (`docs/_validate.py`):** Recorded as `not applicable` because the enciphered data are purely numeric tables rather than prose letter strings; verified instead by `control.py`.
