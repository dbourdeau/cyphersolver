"""Word count of R9660: python count_r9660.py [--check]

Counts the words inside the marks of R9660_reading.md. A word with ? or with a bracket is a hole; so is each [..] and each
open group. Two kinds of gaps are not marked in the text and come from R9660_interlinear.txt: places where groups with a
key value are missing from the text ("key, not aligned"; neighbouring groups = one place), and the 12 groups of f. 143v
lines 1-3, which have no reading. Each such place or group is one hole.
"""
import re, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
txt = (HERE / "R9660_reading.md").read_text(encoding="utf-8")
words = [w for s in re.findall("\u27e6([^\u27e7]*)\u27e7", txt) for w in s.split() if re.search(r"\w|\[", w)]
sure = [w for w in words if not re.search(r"[\[\]?]", w)]
inter = (HERE / "R9660_interlinear.txt").read_text(encoding="utf-8")
body = inter[inter.index("== 141r.1"):inter.index("== Group status counts")]
lost = body.count("{key, not aligned}")
PLACES = len(re.findall(r"(?:\S+ \{key, not aligned\}\s*)+", body))
NO_READING = 12                       # [not in posted text], f. 143v.1-3
total = len(words) + PLACES + NO_READING
print(f"words in the text: {len(words)}, sure: {len(sure)}, holes: {len(words) - len(sure)}")
print(f"groups with a key value and no word in the text: {lost}, at {PLACES} places; f. 143v.1-3: {NO_READING} groups without a reading")
print(f"read: {len(sure)} of {total} = {100 * len(sure) / total:.1f}%")
if "--check" in sys.argv:
    ok = (len(sure), total, lost) == (1702, 1990, 192)
    print("result:", "ok" if ok else "DIFFERS"); sys.exit(not ok)
