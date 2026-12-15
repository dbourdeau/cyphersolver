"""consequences.py <out.md>: per call and section, the words resting on the call and the section figure without them.
Section totals and the word counts are copied from each section's frozen NOTES / sens output (source column); '*' = no
section record for that call, the count is this check's enumeration (WORDS_ON_CALLS_v1.0)."""
import sys, math
TOT = {"D": (993, 971), "E": (747, 724), "F": (830, 796), "G": (857, 813), "H": (928, 898), "I": (1133, 1073), "J": (1206, 1142),
       "M": (416, 403), "N": (893, 852), "P1": (959, 918), "P2": (992, 963), "P3": (969, 940), "P4": (890, 864), "P5": (523, 504)}
REC = [  # call, section, words, source
 ("z", "D", 38, "NOTES_D 'without the 38 words that rest on the z call'"), ("z", "E", 36, "NOTES_E 'dagger = z (36 read words)'"),
 ("z", "P3", 0, "* the one changed sign's word ('melzet' 151.02) is a hole"),
 ("y", "E", 5, "NOTES_E 'Roman II = y call ... 5'"),
 ("q", "F", 18, "NOTES_F 'barred 3 = q call 18'"), ("q", "H", 20, "NOTES_H 'q call 20'"),
 ("k", "F", 21, "NOTES_F 'o-with-arm = k 21'"), ("k", "G", 2, "* enumeration"), ("k", "H", 7, "NOTES_H 'k call 7'"),
 ("k", "I", 17, "NOTES_I 'k call 17'"), ("k", "J", 24, "NOTES_J 'o-with-hook = k 24'"), ("k", "M", 3, "NOTES_M 'k call 3'"),
 ("k", "N", 11, "NOTES_N 'k call 11'"), ("k", "P1", 26, "sens_P1 'k call (OAR) 26'"), ("k", "P2", 10, "sens_P2 'k call 10'"),
 ("k", "P3", 3, "sens_P3 'k call 3'"), ("k", "P4", 1, "sens_P4 'k call 1'"),
 ("x", "F", 10, "NOTES_F 'curled 4 = x 10'"), ("x", "G", 6, "* enumeration (NOTES_G lists 6 changes)"), ("x", "H", 7, "NOTES_H 'x call 7'"),
 ("x", "I", 7, "NOTES_I 'x call 7'"), ("x", "J", 4, "* enumeration"), ("x", "P2", 1, "sens_P2 '4L>4X 1'"), ("x", "P3", 4, "sens_P3 'x call 4'"),
 ("x", "P4", 2, "NOTES_P4 'x call 2'"),
 ("u", "D", 3, "NOTES_D 'closed printed 4 = u: dunne, thue, mercurium 24.18'"), ("u", "E", 1, "* enumeration"),
 ("u", "M", 32, "NOTES_M 'u call 32'"), ("u", "N", 72, "NOTES_N 'u call 72'"), ("u", "P1", 156, "sens_P1 'u call 156'"),
 ("u", "P2", 93, "sens_P2 'u call 93'"), ("u", "P3", 20, "sens_P3 'u call 20'"), ("u", "P4", 18, "sens_P4 'u call 18'"),
 ("u", "P5", 3, "sens_P5 'u call 3'"),
 ("p", "M", 8, "NOTES_M 'p call 8'"), ("p", "N", 3, "NOTES_N 'p call 3'"), ("p", "P1", 2, "sens_P1 'SEVEN>SEVENX 2'"),
 ("p", "P2", 3, "sens_P2 'SEVEN>SEVENX 3'"), ("p", "P3", 3, "sens_P3 'SEVEN>SEVENX 3'"),
 ("s", "M", 5, "NOTES_M 'S3 for # 5'"), ("s", "P1", 8, "sens_P1 'MM>S3 8'"), ("s", "P2", 18, "sens_P2 'MM>S3 18'"),
 ("s", "P4", 20, "sens_P4 's call 20' (MM>S3 18 + 2 other S3)"), ("s", "P5", 21, "sens_P5 's call 21'"),
]
L = ["| call | section | words / read now | need = ceil(0.95 x words) | read words on the call | without them | share | against need | source |",
     "|---|---|---|---|---|---|---|---|---|"]
for c, s, n, src in REC:
    T, R = TOT[s]; need = math.ceil(0.95 * T - 1e-9); w = R - n
    L.append(f"| {c} | {s} | {T} / {R} | ceil({0.95 * T:.2f}) = {need} | {n} | {R} - {n} = {w} | {w} / {T} = {100 * w / T:.2f}% | "
             + (f"passes by {w - need}" if w >= need else f"fails by {need - w}") + f" | {src} |")
open(sys.argv[1], "w").write("\n".join(L) + "\n"); print("\n".join(L))
