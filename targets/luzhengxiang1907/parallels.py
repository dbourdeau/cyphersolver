"""Six clear/numeric pairs in the Hong (洪) book, from 晚清國際會議檔案 (First Historical Archives of China, 2008).
Found by Luxia (GitHub eighthball888), issue #2596 (17 Dec 2026); every form and clear copy below was checked
on the Wikimedia Commons facsimile on 17 Dec 2026 (see NOTES.md, "Parallel clear texts").

Each pair is one archival item: the receiving clear copy (電文) and the telegraph form (電碼). The figure stream
of the form is cut into four-figure codes from the first figure, as for Lu's own telegrams; code i is the i-th
character of the clear copy. Codes in EXCLUDE are slips on the form (see the comments) and give no value.

Run: python parallels.py  ->  writes parallels.tsv (witness, position, code, character, status)."""
import sys

PAIRS = [
    # vol. 2 part 03, item 74, PDF pp. 4 (clear) and 6 (form), Liang Cheng, Washington, 1907. 29 groups, "31" words.
    # 7447 for 處 (4747 in item 120: two figures swapped); 6763 for 茲 (form 67637 on the image; 茲 belongs in the 艸 zone): both left out.
    ("V2-074", "陸使電福士達赴會資費由敝處核擬茲駐會兩月一切費用約需萬兩請核匯另再報誠東",
     "71740 45469 81450 10981 67016 13334 93639 16380 44022 89274 47309 32225 67637 84534 93009 42841 "
     "00010 27463 80394 15134 69825 71000 94685 33093 01670 74003 63180 06832 30010",
     {7447: "two figures swapped (處 is 4747 in item 120)", 6763: "茲 belongs in the 艸 zone (萬 5710, 蒙 5718); the form reads 67637, first figure off"}),
    # vol. 2 part 08, item 106, PDF pp. 1 (clear) and 3 (form), Lu Zhengxiang, The Hague, 1907. 20 groups, "22" words.
    # Row 3 group 4 is read 43516 (紹 5167); it may be 43576: 5167 is kept probable (key.tsv).
    ("V2-106", "敬電悉駐使充副議員正合格施紹常川裝請墊千四百兩祥迥",
     "28946 98135 87784 50454 01500 31769 31081 22732 07533 07829 43516 71629 14024 89068 53182 30692 "
     "16934 25200 94449 96639", {}),
    # vol. 2 part 08, item 119, PDF pp. 22 (clear) and 24 (form), Lu Zhengxiang, The Hague, 1907. 32 groups.
    ("V2-119", "法律學生陳籙本係大部及法部調取之員因會務亟需法文佐譯已就近調來敬聞並請告法部祥霰",
     "23791 42210 11411 77182 59742 97204 69121 16500 01832 37965 00685 90186 00440 81216 95349 30628 "
     "07216 98223 79229 10427 69381 68214 64663 76859 04562 89454 92001 76853 07812 37965 00449 97008", {}),
    # vol. 2 part 08, item 120, PDF pp. 25 (clear) and 27 (form), Lu Zhengxiang and Qian Xun, The Hague, 1907. 40 groups.
    # Row 7 group 4 is written 0711 (four figures); one 0 is missing, so 00711 is used to keep the frame, and the
    # code 0711 (二, already grade C in t331) gives no new evidence here.
    ("V2-120", "研究國際法需有專家學部行走董鴻禕可否請大部商調來和至盼如蒙允請墊川裝二千兩在應撥恂處川裝下扣除祥恂洽",
     "43063 95317 09720 82379 69822 84210 28134 71011 65005 51161 31569 08004 45200 73807 65685 31211 "
     "65000 83968 59045 60794 54714 03110 74571 80144 68531 82314 02489 00711 06920 09417 25372 92193 "
     "35484 74714 02489 00006 19877 17144 99354 82417",
     {711: "group written with four figures (0711); frame kept with 00711"}),
    # vol. 2 part 09, item 137, PDF pp. 18 (clear) and 20 (form), Lu Zhengxiang and Qian Xun, The Hague, 1907.
    # 19 groups, "21" words; the form is faded, every group legible.
    ("V2-137", "咸敬悉會事需材請飭董鴻禕速來川裝仍請照發祥恂合",
     "08042 89435 87349 30033 69822 98668 53762 05690 80044 52066 73045 61402 48900 37868 53387 64014 "
     "44993 54807 53000", {}),
    # vol. 5 part 10, item 21, PDF pp. 20 (clear), 22 (form), 23 (Telegraph Bureau note), Lu Zhengxiang, 1907.
    # 23 groups, "25" words. Row 6 is written 6217 092894; the Bureau note on p. 23 corrects it to 62170 92894.
    # 0704 for 同 (row 5 group 1 94070): a slip, left out.
    ("V5-021", "紅十字會施醫船免稅約本日實行畫押存儲同蒞者十九國敬聞祥元",
     "51360 69109 97349 32943 65975 08101 53465 65134 29723 38113 76551 14430 20160 99605 94070 45722 "
     "48140 69100 62170 92894 54924 49901 43000", {704: "slip on the form for 同"}),
    # vol. 6 part 04, Rome Agriculture item 81, pp. 3007-3008, PDF pp. 32 (clear) and 33 (form), Qian Xun, 1909.
    # 8 groups, marked 洪密 with interlinear glosses. Group 8 is written 8697 (four figures, missing one figure --
    # either haplography 88697 -> 8697 or dropped final figure); 86970 keeps the frame and 6970 (豔) is excluded.
    ("V6-081", "本年農會款請即撥恂豔",
     "29721 25362 53349 32777 68530 34721 93354 86970",
     {6970: "group 8 written with four figures (8697); frame kept with 86970, 豔 excluded"}),
    # vol. 5 part 16, Rome Agriculture item 25, pp. 2855-2857, PDF pp. 17 (clear) and 19 (form), Huang Gao, 1907.
    # 21 groups (last group 1202, four figures). Row 1 group 2 (35024) has a closed-loop 3 matching row 2 group 1 (35876);
    # row 4 group 1 is written 48321, underlined by the clerk (one-figure slip for 4842 義, confirmed in V2-182).
    ("V5-025", "鈞鑒洽電敬悉農業會願列一等遵向義外部聲明甚為感謝誥巧",
     "72357 35024 17698 12894 35876 25331 90349 37488 02840 00158 78671 80760 48321 67265 00549 43397 "
     "41022 96536 61690 16845 1202",
     {4832: "underlined slip on the form (48321 for 4842 義; 4842 confirmed by V2-182)"}),
    # vol. 9 part 11, US Natural Resources item 5, pp. 5048-5050, PDF pp. 6 (clear) and 7-8 (form), Wu Tingfang, 1909.
    # 61 groups + clear English word "Portland" (glossed 波尔洞; clear copy 波爾洞) sitting between group 49 (78450)
    # and group 50 (38841), splitting code 62 (0388 代) as 0 | Portland | 388. Interlinear glosses overlap figures in
    # R4C1 (20107 招), R5C4 (66784/0 設), and R6C2 (81728/81128 然); R7C1 is literally 76364 (slip for 7620 飭).
    ("V9-005", "寢電悉美前總統於西二月在華盛頓招集各省總督倡議開設天然物產會飭由外部知照各國如蒙允許將來擬在海牙會議現未有期前准陽電已派駐代理領事梅伯顯屆期就近與會廷宥",
     "13716 98135 87483 30305 52895 19629 42504 20711 28411 72556 62470 37464 20107 04607 57403 35289 "
     "40680 51469 31708 66784 12123 81728 16411 33493 76364 40216 72650 04003 38760 75117 09107 45718 "
     "01446 78310 26045 62225 17252 44722 71349 36931 41522 97428 42285 20305 06647 19669 81168 22420 "
     "78450 38841 54746 60033 31010 41274 96187 72852 14646 63750 07349 31472 13420",
     {2010: "fourth figure of 20107 overlapped by interlinear gloss 招 (2010 vs 2018)",
      6784: "fifth figure of 66784 overlapped by interlinear glosses 設/會 (6784 vs 6780)",
      757: "second figure of 57403 (or 51403) overlapped by interlinear gloss 各; 0751 = 各 stands clear at position 37",
      3817: "third figure of 81728 faint under interlinear gloss 然 (3817 vs 3811)",
      7636: "two-figure slip on the form (76364 for 7620 飭, Grade C in V2-137)"}),
    # vol. 2 part 11, item 178, pp. 770-771, PDF pp. 22-23 (form); clear: 清代軍機處電報檔匯編 vol. 31 item 339,
    # p. 156, PDF p. 222, Lu Zhengxiang, The Hague, 1907. 29 groups. Clear print has 感冒 (pos 22) and 俟 (pos 31),
    # with 日 inserted in small ink beside 九法 (pos 11).
    ("V2-178", "祥原定廿四離和乘十九日法郵船行惟前日起因感冒觸發胃病勢須改期俟愈即行祥漾",
     "44990 23813 34186 21693 70620 79400 51069 10062 33812 37965 11508 15511 46250 30533 81613 41695 "
     "36610 36763 33401 45382 45520 63374 54287 42852 04813 64503 47551 14499 26200",
     {4625: "underlined slip on the form (46250 for 3625 惟)",
      367: "first figure of 36763 very faint on the form (0367 冒)",
      4552: "one-figure slip on the form (45520 for 4553 病, confirmed in V2-199 and V3-206)",
      633: "conflicts with t331 Grade C 0633=事 (though 0633 lies in the 力 zone after 0631 勞, whereas 事 is 0033)",
      7454: "fourth figure of 63374 blotted/overwritten on the form"}),
    # vol. 2 part 11, item 182, pp. 776-777, PDF pp. 28-29 (form); clear: 清代軍機處電報檔匯編 vol. 31 item 367,
    # p. 169, PDF p. 235, Lu Zhengxiang, The Hague, 1907. 33 groups. Clear print literally reads 未竟事, 施昭常
    # (clerical typo for 施紹常), and 轉詳祥三十 (dittography 詳 before 祥, and two-char 三十 for single code 0694 卅);
    # form R5C1 is 42760, underlined by the clerk. 4276, 5167, and 0694 are all excluded here; form 43516 71629
    # still settles the doubtful figure 1 in V2-106 (43516 vs 43576) for 5167 紹.
    ("V2-182", "准假感戴即日離和赴義酌帶王廣圻一員襄理未竟事施昭常陳籙先遣歸以後文電請由德館轉祥卅",
     "06640 52336 61196 20347 33817 06207 94613 34842 65641 63041 22131 21732 00010 81249 26415 42974 "
     "42760 03329 43516 71629 71825 97401 48671 12940 03921 42422 91698 16853 44021 44176 44630 84499 "
     "06940",
     {4276: "underlined on the form (42760; sits beside Grade-C 4277 竣 in the 立 zone, left out as clerk-marked)",
      5167: "print reads 施昭常 (clerical typo for 施紹常); form 43516 71629 cleanly confirms figure 1 of V2-106 43516",
      694: "print reads 轉詳祥三十 (dittography 詳 and two-char 三十 for 卅; 0694 卅 confirmed cleanly by V2-199)"}),
    # vol. 2 part 16, item 199, pp. 935-936, PDF pp. 1-2 (form); clear: 清代軍機處電報檔匯編 vol. 31 item 584,
    # p. 247, PDF p. 313, Lu Zhengxiang, Naples, 1908. 11 groups.
    ("V2-199", "病仍未健懇代奏續假一月祥卅",
     "45530 37829 74054 03730 03881 22753 18052 30001 28414 49906 94000",
     {523: "fifth figure of 18052 has a faded top stroke (0523 vs 0503; 0523 假 confirmed cleanly in V2-182 and V3-206)"}),
    # vol. 3 part 01, item 204, pp. 1023-1024, PDF pp. 5-6 (form); clear: 清代軍機處電報檔匯編 vol. 31 item 613,
    # p. 265, PDF p. 331, Lu Zhengxiang, Cairo, 1908. 16 groups.
    ("V3-204", "懇續撥兩月薪費約五千兩盼電滬道速匯祥蒸",
     "37305 31821 93009 42841 57996 38051 34071 40692 00944 03169 81257 36702 66730 16744 99572 40000",
     {}),
    # vol. 3 part 01, item 206, pp. 1026-1027, PDF pp. 8-9 (form); clear: 清代軍機處電報檔匯編 vol. 31 item 639,
    # p. 277, PDF p. 343, Lu Zhengxiang, 1908. 18 groups.
    ("V3-206", "祥久病積弱難求速健假滿懇代奏開缺以資調養祥洽",
     "44990 04545 53467 10965 70632 31566 73054 00523 25853 73003 88122 77086 50530 39363 91685 97627 "
     "44992 41900",
     {2315: "third figure of 31566 degraded/faint on the form (2315 vs 2310)",
      393: "one-figure slip on the form (39363 for 0392 以, Grade C in V2-119, V2-182, t331)",
      2419: "one-figure slip on the form (41900 for 2417 洽, Grade C in V2-120 and V5-025)"}),
]


def rows():
    for name, clear, groups, exclude in PAIRS:
        s = ''.join(groups.split())
        codes = [s[i:i + 4] for i in range(0, len(s), 4)]
        assert len(codes) >= len(clear), (name, len(codes), len(clear))
        assert all(c == '0' for c in s[4 * len(clear):]), (name, 'figures left after the clear text', s[4 * len(clear):])
        for i, (ch, c) in enumerate(zip(clear, codes), 1):
            yield name, i, c, ch, ('excluded: ' + exclude[int(c)]) if int(c) in exclude else 'value'


if __name__ == '__main__':
    out = list(rows())
    seen = {}
    for name, i, c, ch, st in out:
        if st == 'value':
            assert seen.setdefault(c, ch) == ch, ('two characters for one code', c, seen[c], ch)
    with open('parallels.tsv', 'w', encoding='utf-8', newline='\n') as f:
        f.write('witness\tposition\tcode\tchar\tstatus\n')
        for r in out:
            f.write('\t'.join(map(str, r)) + '\n')
    sys.stdout.reconfigure(encoding='utf-8')
    print(len(out), 'positions,', len(seen), 'codes with a value; written parallels.tsv')
