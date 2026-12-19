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
