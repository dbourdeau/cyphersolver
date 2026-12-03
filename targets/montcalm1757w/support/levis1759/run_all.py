"""Rebuild every result in support/levis1759/ from the transcriptions (standard library only).

Run from this folder:  python3 -I run_all.py
Writes into results/ and transcriptions/figures_settled.tsv; a rerun on unchanged inputs gives identical files
(git diff shows nothing). Takes a few minutes (1000 shuffled controls for the held-out score).

Steps
1. transcriptions/figures_settled.tsv from reader A's figures and the settlements made on the image (settle.py).
   It differs from transcriptions/figures_settled_heldout_2026-12-03.tsv (the frozen input of the registered run)
   in one group, 309.3.6, marked uncertain after the run (757 or 737).
2. The registered held-out score (pp. 308-318, page by page, 1000 controls; on the frozen file): results/heldout_rerun.json. It must
   equal heldout_2026-12-03/RESULT_heldout.json (the one registered run; FAILED, see NOTES).
3. Post hoc whole-text score (pp. 308-318 as one text, 200 controls; on the frozen file): results/posthoc_whole_text.json.
4. Whole-letter alignment with the 1757 index, the passage the gloss does not render (308.14-310.4) left out:
   results/alignment/ (alignment.tsv, new_groups.tsv, known_check.tsv, summary.json).
5. Grading (grade_w2.py) and selection (select_v2.py): results/W_v2_additions.tsv, results/W_v2_unsettled.tsv.
6. Code W v2 additions merged with key/W_sibling_values.tsv: ../../key/W_v2_levis1759.tsv; and the decode of the
   passage 308.12-310.7 with that table: results/passage_308-310_decode.txt.
7. The passage on the ANOM original, decoded with the same table: original_2026-12-03/decode_original.tsv and .txt.
   (The table was frozen and stamped before the original was read: original_2026-12-03/freeze/.)
"""
import subprocess, sys, os, json, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
PY = [sys.executable, "-I"]
KEY = "../../key/W_1757_attestations.tsv"
SIB = "../../key/W_sibling_values.tsv"
FIG = "transcriptions/figures_settled.tsv"
FIG_HELD = "transcriptions/figures_settled_heldout_2026-12-03.tsv"  # the frozen input of the registered run
GLOSS = "transcriptions/gloss_A_frozen.tsv"
HELD = "308,309,310,311,312,313,314,315,316,317,318"


def run(args, out=None):
    r = subprocess.run(PY + args, capture_output=True, text=True, check=True)
    if out:
        with open(out, "w", encoding="utf-8", newline="") as f:
            f.write(r.stdout)
    return r.stdout


os.makedirs("results/alignment", exist_ok=True)
run(["scripts/settle.py", "transcriptions/figures_reader_A.tsv", FIG])
run(["scripts/measure_w.py", KEY, FIG_HELD, GLOSS, HELD, "1000", "17591110"], "results/heldout_rerun.json")
reg = json.load(open("results/heldout_rerun.json", encoding="utf-8"))
with open("heldout_2026-12-03/RESULT_heldout.json", encoding="utf-8") as f:
    # the registered file ends with the date line written after the run; compare the JSON part only
    registered = json.loads(f.read().rsplit("}", 1)[0] + "}")
assert registered == reg, "held-out rerun differs from the registered result"

# post hoc: all held-out pages as one text
os.makedirs("results/tmp_whole", exist_ok=True)
for src, dst in ((FIG_HELD, "results/tmp_whole/figs.tsv"), (GLOSS, "results/tmp_whole/gloss.tsv")):
    with open(src, encoding="utf-8") as fi, open(dst, "w", encoding="utf-8", newline="") as fo:
        for line in fi:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\n").split("\t")
            if int(p[0]) >= 308:
                fo.write(f"X\t{p[0]}.{p[1]}\t{p[2]}\n")
run(["scripts/measure_w.py", KEY, "results/tmp_whole/figs.tsv", "results/tmp_whole/gloss.tsv", "X", "200",
     "17591110"], "results/posthoc_whole_text.json")
shutil.rmtree("results/tmp_whole")

run(["scripts/align_w2.py", KEY, FIG, GLOSS, "results/alignment", "308.14-310.4"])
run(["scripts/grade_w2.py", KEY, "results/alignment/alignment.tsv", "results/alignment/new_groups_graded.tsv"])
run(["scripts/select_v2.py", "results/alignment/new_groups_graded.tsv", "results"])
os.makedirs("results/v2", exist_ok=True)
run(["scripts/build_v2.py", KEY, SIB, "results/W_v2_additions.tsv", FIG, "results/v2", "308.12", "310.7"],
    "results/passage_308-310_decode.txt")
shutil.copyfile("results/v2/W_v2_table_additions.tsv", "../../key/W_v2_levis1759.tsv")
shutil.rmtree("results/v2")
run(["original_2026-12-03/decode_original.py", "../../key", "original_2026-12-03/figures_original_settled.tsv",
     "original_2026-12-03/decode_original.tsv"], "original_2026-12-03/decode_original.txt")
print("done:", json.load(open("results/heldout_rerun.json"))["score"], "(registered, FAILED vs 0.55);",
      json.load(open("results/posthoc_whole_text.json"))["score"], "(post hoc)")
