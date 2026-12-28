"""Recount of the second reading (attempt_fauxnatty/) by the README word rule, 28 Dec 2026 (this project).

    python targets/jeannin1607/recount/recount.py --strict   -> the count of record (holes.tsv, decryption.txt, reading_*.md, counts.txt)
    python targets/jeannin1607/recount/recount.py            -> the alternative figure, values seen once counted (counts_if_singles.txt,
                                                                 holes_if_singles.tsv)

--strict (28 Dec 2026, claims review): values seen once stay holes, as both contributors who set them marked them
provisional (attempt_fauxnatty/NOTES.md, key_added.tsv header "single = one place only (a hole in the count)";
rest/REST.md; key_additions.md for barred 90), and the order-of-the-code check is inferred, so a word resting on it is a
hole. Change 1 below is then not made (key_project.tsv is added but its value is marked single, so it counts as a hole);
changes 2 and 3 stand. Without --strict the script gives the figure "if values seen once were counted".

The contributor's own count (attempt_fauxnatty/tools/count.py) makes a word a hole when one of its signs has a key
value seen at one place only; --strict keeps that rule. This script reruns the contributor's tools, unchanged, on a
temporary copy of attempt_fauxnatty/ with these changes (1 only without --strict):

1. values marked `single` in key_added.tsv (and the provisional chart value of barred 90) count as key values;
2. one value added by this project from the order of the code (key_project.tsv: dotted 68 = *amis*, in the a-block
   of the dotted numbers, see structure.py);
3. the doubts settled on the image on 28 Dec 2026 (SETTLED below, see NOTES.md, Transcription doubts) lose their `?`.

Everything else stays a hole as before: clerk's slips, letters not given, second values of a sign (gComma for
*comm-*), signs with no value, signs still in doubt and words left out. attempt_fauxnatty/ itself is not changed.
Outputs here: holes.tsv, decryption.txt, reading_villeroy.md, reading_henri.md, counts.txt (--strict); counts_if_singles.txt,
holes_if_singles.tsv (without it).
"""
import pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / "attempt_fauxnatty"
SETTLED = {"148.10.4": ("yFour?", "yFour")}     # place view.row.sign: (as transcribed, as settled)


def main():
    strict = "--strict" in sys.argv[1:]
    with tempfile.TemporaryDirectory() as td:
        t = pathlib.Path(td) / "a"
        shutil.copytree(SRC, t)
        # 1. single values count as key values
        if not strict:
            c = (t / "tools" / "count.py").read_text(encoding="utf-8")
            c = c.replace('if (name == "key_added.tsv" and f[3] == "single") or "?>" in f[1]:', 'if False:')
            (t / "tools" / "count.py").write_text(c, encoding="utf-8")
            k = (t / "key_chart.tsv").read_text(encoding="utf-8").replace("90^\t<nauire?>", "90^\tnauire")
            (t / "key_chart.tsv").write_text(k, encoding="utf-8")
        # 2. this project's key additions
        add = [l for l in (HERE / "key_project.tsv").read_text(encoding="utf-8").splitlines() if l and not l.startswith(("#", "label"))]
        with open(t / "key_added.tsv", "a", encoding="utf-8") as fh:
            fh.write("\n".join(add) + "\n")
        # 3. settled doubts
        lines = (t / "signs.txt").read_text(encoding="utf-8").splitlines()
        for place, (old, new) in SETTLED.items():
            v, r, s = place.split(".")
            for i, l in enumerate(lines):
                if l.startswith(f"{v}.{r} | "):
                    ref, body = l.split(" | ", 1)
                    toks = re.findall(r"\{[^}]*\}|\[[^\]]*\]\??|\S+", body)
                    assert toks[int(s) - 1] == old, (place, toks[int(s) - 1])
                    toks[int(s) - 1] = new
                    lines[i] = f"{ref} | " + " ".join(toks)
        (t / "signs.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
        out = subprocess.run([sys.executable, "tools/count.py"], cwd=t, capture_output=True, text=True, check=True).stdout
        if not strict:
            shutil.copy(t / "holes.tsv", HERE / "holes_if_singles.tsv")
            (HERE / "counts_if_singles.txt").write_text("# Alternative figure, not the count of record: values seen once counted as key values "
                                                         "(recount.py without --strict). The count of record is counts.txt.\n" + out, encoding="utf-8")
            print(out)
            return
        for L in ("villeroy", "henri"):
            subprocess.run([sys.executable, "tools/build_reading.py", L], cwd=t, check=True, capture_output=True)
            r = (t / f"reading_{L}.md").read_text(encoding="utf-8")
            r = r.replace("a slip of the clerk, a sign seen only once, a sign in doubt, or a word he left out. The reason for each is in `holes.tsv`.",
                          "a slip of the clerk, a sign seen only once, a second value of a sign, a sign with no value, a sign in doubt, or a word he left out. "
                          "The reason for each is in `holes.tsv` (this folder). Recount of 28 Dec 2026 by this project (`recount.py --strict`): as the contributor's own count, "
                          "key values seen at one place stay holes; added here are the sign 148.10.4 settled on the image and dotted 68 (placed by the order of the code, marked single: its words are holes); "
                          "the contributor's file is `../attempt_fauxnatty/reading_" + L + ".md`.")
            r = r.replace("French reading, made from `signs.txt` with `key_chart.tsv` (George Lasry's chart; additions by EscalatorStudios marked E) and `key_added.tsv`. The key applied sign by sign, unedited, is in\n`decryption.txt`.",
                          "French reading, made from `../attempt_fauxnatty/signs.txt` (sign 148.10.4 settled as yFour, see `recount.py`) with `../attempt_fauxnatty/key_chart.tsv` (George Lasry's chart; additions by EscalatorStudios marked E), "
                          "`../attempt_fauxnatty/key_added.tsv` and `key_project.tsv`. The key applied sign by sign, unedited, is in `decryption.txt` (this folder).")
            r = r.replace("(`translation_", "(`../attempt_fauxnatty/translation_").replace("`translation_", "`../attempt_fauxnatty/translation_")
            r = r.replace("`cover_names.md`", "`../attempt_fauxnatty/cover_names.md`")
            (HERE / f"reading_{L}.md").write_text(r, encoding="utf-8")
        shutil.copy(t / "holes.tsv", HERE / "holes.tsv")
        (HERE / "decryption.txt").write_text("# Recount copy (recount/recount.py --strict, 28 Dec 2026): the key files of ../attempt_fauxnatty/ with recount/key_project.tsv added (barred 90 stays <nauire?>), "
                                             "on ../attempt_fauxnatty/signs.txt with 148.10.4 settled as yFour.\n" + (t / "decryption.txt").read_text(encoding="utf-8"), encoding="utf-8")
        (HERE / "counts.txt").write_text(out, encoding="utf-8")
        print(out)


if __name__ == "__main__":
    main()
