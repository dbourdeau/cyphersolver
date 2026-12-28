"""Four more clear/numeric pairs for the Hong (洪) book, by Vincent Johansson with Google Gemini (issue #4568, 28 Dec 2026, MIT licence).
Same format as ../parallels.py. Not taken into ../key.tsv. V9-Paris1058 was first transcribed and set beside its quotation by
Craig Vander Galien (PR #1873) and cut into codes by Jason Yao (issue #2184). V2-180 was kept out of the key as a test; keep it so.
Run: python pairs.py  ->  writes pairs.tsv (witness, position, code, character, status)."""
import pathlib

PAIRS_NEW = [
    # vol. 5 part 16, Rome Agriculture item 28, pp. 2862-2863, PDF pp. 24 (docket) and 25 (form);
    # printed clear text: 清代軍機處電報檔匯編 vol. 33 item 920, p. 471 (Commons SSID-13737668, PDF p. 541),
    # Huang Gao, Rome, 1907-10-14 (光緒三十三年九月初八日). 40 groups (R1C3 written with 4 figures 3319,
    # R1C2 62 underlined; R4C2 written with 4 figures 6333, R4C1 33 underlined; frames kept with 03319 and 63330).
    # Supplies the missing clear text noted in PR #4461 (clears-2712/NOTES.md) and fixes 4749 = 虞 (t331 open code).
    ("V5-028",
     "□□農業會批准約憑義外部來文詢及□日本此項約憑經國主批准徑寄該國公使轉交各國同此辦理謹電達祈示覆誥虞",
     "72357 38062 03319 03493 19910 66451 34372 44842 16726 50004 56229 16803 01833 63330 81297 22933 "
     "74525 13437 24570 91709 00241 99106 64142 61353 68111 70902 13045 46308 06740 75117 09075 42933 "
     "67561 37969 09708 16701 44784 47150 41684 54749",
     {7235: "unprinted opening address formula (鈞鑒; JJC Vol. 33 #920 opens with 查農業會...)",
      7380: "unprinted opening address formula, and 1-figure slip for 7350 鑒",
      6203: "R1C3 written with 4 figures (3319, R1C2 62 underlined); padded 03319 to keep frame, 農 excluded",
      3633: "R4C2 written with 4 figures (6333, R4C1 33 underlined); padded 63330 to keep frame, pos 17 excluded",
      3081: "R4C2 written with 4 figures (6333); padded 63330 to keep frame, pos 18 excluded (日 is 3381)",
      7452: "1-figure slip on R5C1 (74525 for 7457 項; 7452 is 頃 Grade C)",
      5709: "1-figure slip on R5C3 (24570 for 5120 經; 5709 sits in 艸 before 5710 萬)",
      674: "print reads 交 (confirming hong7150 after-test & PR #4461 V5-027; excluded to keep 0 conflicts with frozen hong7150 H1-B 外)",
      1379: "form 1379 (宀 zone) where print reads 理 (4154 Grade C); slip excluded",
      7081: "1-figure slip on R9C3 (09708 for 6981 電)",
      5041: "1-figure slip on R10C3 (41684) before 5042 西 (襾+0); 覆 (襾+12) belongs after 5043 要 (5045 in #7158)"}),
    # vol. 2 part 11, item 180, pp. 773-774, PDF pp. 25-26 (Cat #11402); printed clear text:
    # 清代軍機處電報檔匯編 vol. 31 item 360, p. 167 (Commons SSID-13737666, PDF p. 233), Lu Zhengxiang,
    # The Hague, 1907-11-04. 20 groups (found by Vincent Johansson with Google Gemini, #4387 comment 8112811469;
    # JJC #360 inserts editorial 請 before 賞假 for 26 printed chars vs 25 form codes).
    # Holdout note (catalogue.json #11402): "Kept out of the key of targets/luzhengxiang1907 as a check";
    # maintainers may omit V2-180 without affecting #7156 (29/34 = 85.3%) or the other 3 witnesses.
    ("V2-180",
     "病難速健擬暫赴義南境就醫懇代奏賞假兩月愈即回國祥儉",
     "45537 06366 73054 02225 24126 13248 42070 11829 14646 59737 20038 81227 64010 52300 94284 13645 "
     "03471 69217 09449 90584",
     {2412: "radical-order anomaly (JJC Vol. 31 #360 reads 暫 [日+11], whereas 2412 lies in 水+6)",
      6132: "1-figure slip on R2C2 (13248 for 6133 赴, Grade C in V2-074 and V2-182)",
      701: "print reads 南 (confirming hong7150 after-test; excluded to keep 0 conflicts with frozen hong7150 H1-B 飭)",
      3720: "1-figure slip on R3C2-3 (59737 20038 for 3730 懇, Grade C in V2-199, V3-204, V3-206)"}),
    # vol. 9 part 15, pp. 5219-5221, PDF pp. 20-22 (Cat #7157, Paris 1058), Liu Shixun, 1909-06-02;
    # prior-art: Craig Vander Galien (#1873, wires1909/7157/ + paris_quotation.txt) and Jason Yao (#2184).
    # Contemporary 農工商部 verbatim quotation on p. 5221 (ruled valid Grade-C parallel evidence in
    # targets/qing1909t331/NOTES.md, Maintainer decisions 20 Dec 2026). 56 five-digit + 1 four-digit group
    # = 71 codes (p. 5221 omits 酌奪 before 電示 and stops at 示, leaving signature 訓 and date rhyme 願 unquoted).
    # Scan-audit diffs vs wires1909/7157/transcription.tsv: R3C1 62531 vs 62521 (6253 農 already Grade C on main
    # and confirmed at R11C1 62531); R12C3 23500 vs 235?0 (5008 興 between 5007 與 and 5009 舉).
    ("V9-Paris1058",
     "法外部文稱萬國植民地農學公會明年在比京舉行現定本年西六月在巴黎會集籌備應議事宜切盼貴國派員與會等情查農學會宗旨在闢荒興利應否派員乞□□電示□□",
     "23791 67265 00229 14661 57101 70931 58228 31730 62531 01102 13349 33397 12531 72527 31667 85009 "
     "55114 15213 34297 21253 50420 21228 41172 51684 46643 49370 46596 70553 37296 93100 32133 80274 "
     "40316 37117 09243 00812 50073 49358 78169 53053 62531 01134 93133 33383 17257 12756 23500 80281 "
     "37290 76542 20081 20063 65641 24569 81447 16772 7488",
     {3158: "sits in 木+8 (between 3150 森 and 3190 業), matching live wires1909/paris_quotation.txt 植民地 (PR #1873); conservatively excluded pending second-reader facsimile check of p. 5221 植 vs 殖",
      2731: "quotation reads 比 (3rd independent witness alongside PR #4461 V8-015 & V4-021; excluded to keep 0 conflicts with t331 Grade C 止)",
      6678: "R4C3 31667 fourth figure curled/ambiguous 0/6 (京 is 0078 in PR #4461 V4-021 & V8-015)",
      553: "quotation reads 備 (heavy clerk dash beside R7C4 70553; excluded to keep 0 conflicts with frozen hong7150 H1-B 催)",
      32: "R8C3 32133 second figure ambiguous 2/3 (事 is 0033 Grade C)",
      2430: "1-figure slip on R9C3 (09243 for 2420 派, Grade C in V9-005 & item122)",
      1695: "contemporary quotation paraphrases 等情 for form 1695 因 (等因; 1695 因 Grade C in V2-119, V2-178, t331)",
      4220: "2-figure transposition slip on R13C2 (76542 for 2420 派)",
      6564: "omitted by the p. 5221 quotation before 電示 (6564=酌 Grade C in V2-182)",
      1245: "omitted by the p. 5221 quotation before 電示 (1245=奪 in PR #4461 V5-027)",
      6772: "after the end of the p. 5221 quotation (sender signature 訓)",
      7488: "after the end of the p. 5221 quotation (14th-day rhyme 願, Grade C in V5-025)"}),
    # vol. 7 part 04, item 108, p. 3745, PDF p. 46, rows 8-9 (Cat #7150, Sheng Xuanhuai, 1909-01-28);
    # printed clear text: 愚齋存稿 卷23 附電奏補遺 (Peking Univ. Library IA 02106510.cn, p. 88).
    # Independent primary-scan audit of the 16-group stretch containing 0419 = 但 (#7156 pos 9; after-test in hong7150).
    ("V7-108-r8r9",
     "二五□亦允行但欲邀齊各國會議實行",
     "0711 0714 0441 0676 0144 5511 0419 2774 6726 8091 0751 1709 3493 6931 1376 5511",
     {441: "print reads 德法 (2 chars) for single raw group 0441 (open in hong7150)",
      676: "print reads 亦 (confirming hong7150 after-test; excluded to keep 0 conflicts with frozen hong7150 H1-B 法)",
      2774: "excluded to keep 0 conflicts with frozen hong7150 H1-B 但 and PR #4461 8568 敕",
      6726: "excluded to keep 0 conflicts with frozen hong7150 H1-B 欲",
      8091: "excluded to keep 0 conflicts with frozen hong7150 H1-B 邀"}),
]

if __name__ == '__main__':
    out = ['witness\tposition\tcode\tchar\tstatus']
    for name, clear, groups, ex in PAIRS_NEW:
        f = groups.replace(' ', '')
        codes = [f[i:i + 4] for i in range(0, len(f), 4)]
        assert len(codes) == len(clear), name
        for i, (c, ch) in enumerate(zip(codes, clear), 1):
            out.append(f"{name}\t{i}\t{c}\t{ch}\t" + ('excluded: ' + ex[int(c)] if int(c) in ex else 'value'))
    pathlib.Path(__file__).with_name('pairs.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
