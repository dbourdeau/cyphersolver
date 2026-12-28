# Fuller reading of 8567, 8568, 8570, 8571 and 8573 (issue #4586)

cclodty with Claude, 28 December 2026. Claude (Anthropic) made the copies, the readings, the translations and the checks; cclodty commissioned the work and has not
checked it. No person has. [VERIFICATION.md](VERIFICATION.md) says how it was checked and what failed.

## Files

For each telegram: `transcription-<n>.txt`, `decryption-<n>.txt` (unedited output of `decode.py`), `reading-<n>.md`, `translation-<n>.md`; for 8567 and 8568 also the
printed clear text, `contemporary-<n>.txt`. `key.tsv` has the values used, with their source. `key_changes.tsv` has the proposed values with their basis; `decode.py` does
not read it. `plate.tsv` is the second blind reading of two figures of 8568. `python3 decode.py --check` compares the files.

## Counts

One code = one character = one word. **Sure**: a clear text stands beside the cipher (grade C of `../../key.tsv`, the merged pairs of PR #4461, or the print of 8568). Everything
else is a hole, also a value whose code has a doubtful figure (`C?` or `P?` in the decryptions). The states follow the README read bar and the remarks in `../../NOTES.md`.

| no. | received | characters | sure | probable | doubtful figure | by place and sense | doubtful | unread | sure share | state |
|---|---|---|---|---|---|---|---|---|---|---|
| 8567 | 21 May 1907 | 15 | 14 | 0 | 0 | 1 | 0 | 0 | 93.3 % | read (short-text floor) |
| 8568 | 23 May 1907 | 31 | 25 | 0 | 2 | 4 | 0 | 0 | 80.6 % | read in part |
| 8570 | 20 Oct 1909 | 163 | 133 | 3 | 0 | 25 | 2 | 0 | 81.6 % | read in part |
| 8571 | 23 Oct 1909 | 80 | 54 | 0 | 4 | 14 | 6 | 2 | 67.5 % | decoded, not read |
| 8573 | 6 Jan 1910 | 26 | 15 | 0 | 4 | 3 | 3 | 1 | 57.7 % | decoded, not read |

- 8570 is over 80 % and builds sentences from end to end, but many clauses still have a character that is known by place and sense only. The maintainers may grade it otherwise.
- 8571 is over 60 %, but it has a hole in most clauses and places where the sense is open; 8573 is under 60 %. Both stay "decoded, not read".
- Issue #4586 counted 136 sure characters in 8570 and called 8571 and 8573 "read in part". Both are corrected here: 必 (3502) and 地 (1730) are grade P in `../../key.tsv` and are
  holes by the rule of the target. 預 (7462) was counted as sure at first; since the second blind reading (`plate.tsv`) it is a hole too, because the last figure of its code is doubtful in 8568. 地 would become sure with the quotation of 7157 in issue #4568 (Vincent Johansson; `../../johansson_4568/`, not yet compared with the page). No other character depends on that issue alone.
- In 8567 今 餘 佳, and in 8568 又 預 敕 諭 頒 遲 陌, have no witness but the print of the same telegram. 8567 is read by the short-text floor, 8568 read in part. Both are printed in
  clear, so they are no test of the key.

## What the telegrams say

- **8570** (歌悉 … 祥魚, 19 Oct 1909). The Ministry wished to sign five more conventions of the Second Peace Conference and to send ratifications with
  them. Lu answers that the term for signature has passed: late signature is called accession (入約); it needs a note with the act of accession, no
  ratification; the land-war convention went the same way last time. Please send the ratifications of the three conventions signed last year;
  for the other five follow Article 93, second paragraph, of the convention on the pacific settlement of international disputes.
- **8571** (庚敬悉 … 祥佳, 22 Oct 1909). The Netherlands Foreign Ministry is now receiving only ratifications of conventions signed in the term; to hand
  over all eight at once would be irregular. Lu asked about what Beelaerts van Blokland (貝使) had said.
- **8573** (敬悉 … 祥迥, 5 Jan 1910). The Foreign Minister was not receiving; Lu has handed a note in person to the Deputy Minister.

These sentences rest in part on holes. In 8570: 必 ("no ratification"), 地 ("land-war"), most words in the names of the conventions, 條 ("Article") and 節 ("paragraph"). In 8571: 八 ("eight"), 去, 式, 貝,
言. In 8573: 客, 備 and 面 ("in person") by place and sense; 未 ("not"), 文 ("note") and 副 ("Deputy") have a doubtful figure.

## Evidence from outside the cipher

1. 大清宣統政紀, ch. 21, 宣統元年九月辛亥 (18 Oct 1909): memorial of the Waiwubu. The Netherlands minister 貝拉斯 has announced that ratifications will be received on
   27 November; three conventions were signed earlier (前業經畫押三約); five more are proposed for signature; eight texts (約本八分) go to Lu Zhengxiang.
   The day is the 5th of the month, the day (歌) of the telegram that 8570 answers.
   https://www.shidianguji.com/zh/book/LS0027/chapter/1kenx7m9atliq
2. Convention I of 1907, Article 93, second paragraph: written notification to the Netherlands Government with the act of adhesion.
   https://avalon.law.yale.edu/20th_century/pacific.asp
3. Final Act of 1907: the conventions could be signed at The Hague until 30 June 1908 (定有期限; 上年畫押 fits 1908). https://hrlibrary.umn.edu/instree/1907a.htm
   The treaty database prints 18-10-1907 for every signatory, so it does not give the day on which China signed.
4. Netherlands treaty database (depositary): China ratified I, X and XIV on 27 Nov 1909; acceded to II, III, V, IX and XIII on 15 Jan 1910; acceded to the
   land-war convention of 1899 on 12 June 1907. https://treatydatabase.overheid.nl/en/Treaty/Details/003316_p.html (I), 003317, 003318, 003320, 003324, 003325, 003328, 003329; 002338 (1899 II)
5. A printed clear telegram of Lu, 清宣統朝外交史料, ch. 12, leaves 21-22 (Commons `SSID-12911643_清宣統朝外交史料_第12冊.pdf`, PDF pp. 49-50),
   sent on the 5th of the 12th month (15 Jan 1910), ends 「和會加入五約今已備文送交祥」. It calls Beelaerts 貝使 and closes reported speech with 云.
6. In the same edition, item 274 (catalogue 8572): 批准本三件收到.

No printed clear text of 8570, 8571 or 8573 was found. Searched: 清代軍機處電報檔匯編 vols. 24 and 32 (contents pages: neither has 宣統元年), 清宣統朝外交史料 ch. 9-12
(contents pages). Not searched: the Waiwubu files at the Institute of Modern History, Academia Sinica, which may hold them.

## Corrections proposed for the target

- 8568 row 4 group 4 is **47463**, not 47468 (two copies made apart and two blind readers agree): 頒 = **7463**, not 7468.
- 8568 row 3 group 3 is not 67349. 6**2**349 is the best reading, but the figure is faint and stays doubtful (`plate.tsv`): 預 = 7462 is probable. No reader saw the 7 of 7467.
  In the book the two then stand in stroke order: 項 7457, 預 7462, 頒 7463, 頓 7464, 領 7466. 7462 also gives good sense in 8570 (預備).
- 8568 row 2 group 3 is 02241, not 02211: code 2419 for 洽. V3-206 has 2419 too, left out in #4387 as a slip for 2417 (V2-120, V5-025); twice the same figure may be more than a slip.
- 3659 is **not 感** (proposal of #2596): 感 is 3661 beside five clear texts.
- 0553: 備 (Jason Yao, from the quotation in 7157), not 催.
- 8573: code 8 cannot be settled (5[9/0][3/2][1/7]; repository 5031) and is left unread; code 5 is read 7234 (repository 7134), code 16 1339 (repository 1329).

## A rule of the book

The character that is itself a radical stands at a code ending in 1: 39 of the 45 radical characters with a fixed value (chance about 1 in 9 each). Where the
radical is not a common character its place is left before the first one: 尤 1462, 廷 1472, 川 1402. The rule supports 貝 6361, 言 6761, 曰 3481, 八 0211 and 面 7531, and
it speaks against reading 1411 as anything but the radical 彳, so that the 1411 of 8571 is probably a slip.

## Figures that differ from the transcriptions of the target

Groups that differ from the repository's transcriptions (`[ab]` = doubtful, first choice first):

- 8567, group 9: repository `76360`, here `7636?`
- 8568, group 7: repository `02211`, here `02241`
- 8568, group 11: repository `67349`, here `6[23]349`
- 8568, group 16: repository `47468`, here `47463`
- 8568, group 20: repository `30300`, here `[38]0305`
- 8568, group 22: repository `27900`, here `2[79]900`
- 8571, group 5: repository `34730`, here `[32]493[50]`
- 8571, group 8: repository `?????`, here `_745[27]`
- 8571, group 13: repository `35430`, here `35[47]30`
- 8571, group 27: repository `?3167`, here `[32]3167`
- 8571, group 36: repository `42421`, here `4[32]421`
- 8573, group 2: repository `89415`, here `894[21]5`
- 8573, group 3: repository `57671`, here `[85]7671`
- 8573, group 4: repository `87134`, here `[85]7[21]34`
- 8573, group 6: repository `35350`, here `353[53][90]`
- 8573, group 7: repository `31698`, here `[32][17]698`
- 8573, group 9: repository `?71??`, here `[0?]7141`
- 8573, group 10: repository `67165`, here `67265`
- 8573, group 12: repository `46611`, here `[49]6611`
- 8573, group 13: repository `13290`, here `13[32]90`
- 8573, group 16: repository `42298`, here `[43]229[18]`
- 8573, group 18: repository `67403`, here `6740[38]`

Slips on the forms (the figures are clear, the sense wants another code):

- 8568 code 1: 6845 (誥 in V5-025) for 7845 駐 (printed clear text; noted before in the target and in #4461); a hole of the key
- 8568 code 17: 2774 (probably 欲) where the printed clear text has 敕; the figures are clear, and the place of 敕 in the book is between 效 2882 and 敝 2892. A hole since 28 Dec 2026 (PR #4588)
- 8568 group 20: the target keeps 30300 as not decided on the image; here 0305 前 with #2596, because the printed clear text has 前
- 8570 code 70: 3972 for 2972 本 (the clerk underlined it)
- 8570 code 161: 7756 for 6756 辦
- 8571 row 3 group 1: only four figures, 745[2]; the clerk underlined it; one figure is missing (003[3] 事)
- 8571 code 52: 9715, beyond the last block of the book; 0715 云
- 8571 code 59: 1411, the place of the radical 彳; 大 1211 or 彼 (about 1414)
- 8571 code 62: 4821 for 4421 異, if the reading 詫異 is right
- 8573 code 11: ?714 for 0794 和

Conflicts of order that remain: 戰 1965 after 戴 1962 (V2-182); 詫 6817 beside 諾 6818 (V3-226, one witness, faint form).

## Remaining gaps

- 8571 codes 16 and 17, 3543 (or 3573) and 0759, after 和外部: probably the name or the rank of an official.
- 8571 codes 59-62: the sense is open (great surprise, or an error of the minister in Peking).
- 8573 codes 3, 5 and 8: figures under brush strokes.
- The answer may lie in the Waiwubu files (保和會) at the Institute of Modern History, Academia Sinica.

## Credit

The key is the work of Daniel Bourdeau, Andrew Beling, Craig Vander Galien, Luxia (#2596), Vincent Johansson (#4387, #4568) and Brice Dudout (#4461).
The witnesses of every value are in `key.tsv`. The sure value is not yet in `../../key.tsv`, and comes from the merged pairs of PR #4461 or the printed clear texts, for 3 characters of 8567, 7 characters of 8568, 20 characters of 8570, 10 characters of 8571, 1 character of 8573.
All 243 codes of `parallels.tsv` were compared with the values used here: no conflict.
In 8570 most values by place and sense were proposed first by Luxia (#2596) and Jason Yao (#2182): see the column "first proposed" in `key_changes.tsv`.
New here: 既 1923, 客 1339, 貝 6361, the slips 本, 辦 and 云, the corrections above, and the doubtful 鈔, 詫異, 惶悚.
