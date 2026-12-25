"""Count the sure words. A cipher word is sure only when the key's output for its signs is the word itself.

    python tools/count.py            -> decryption.txt, holes.tsv, work/draft_<letter>.txt and the counts on stdout
Key: key_chart.tsv (Lasry's chart, L; EscalatorStudios' additions, E) and key_added.tsv. A sign makes its word a hole when it has no value,
when its value rests on one place only (status single, provisional in the additions file), or when its label is still doubtful ("?").
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from align import ROOT, norm
from decode import load, rows, values

FOLIO = {148: "86r", 149: "86v", 150: "87r", 151: "87v", 152: "88r", 192: "112r", 193: "112v", 194: "113r", 195: "113v", 196: "114r",
         197: "114v", 198: "115r", 199: "115v", 200: "116r", 201: "116v"}
LETTERS = {"villeroy": [148, 149, 150, 151, 152], "henri": list(range(192, 202))}


def weak_labels():
    """labels whose value is not established by two places"""
    out = set()
    for name in ("key_chart.tsv", "key_added.tsv"):
        for l in (ROOT / name).read_text(encoding="utf-8").splitlines():
            f = l.split("\t")
            if l.startswith("#") or len(f) < 4:
                continue
            lab = f[0].rstrip("*")
            if (name == "key_added.tsv" and f[3] == "single") or "?>" in f[1]:
                out.add(lab)
            else:
                out.discard(lab)
    return out


def second_values():
    """labels with two attested values: {first value: second}"""
    out = {}
    for l in (ROOT / "key_added.tsv").read_text(encoding="utf-8").splitlines():
        f = l.split("\t")
        if len(f) > 1 and "|" in f[1]:
            out[f[0]] = f[1].split("|")
    return out


def main():
    two = second_values()
    key, weak = load([ROOT / "key_chart.tsv", ROOT / "key_added.tsv"]), weak_labels()
    sig = dict(rows(ROOT / "signs.txt"))
    refs = list(sig)
    flat = []
    for vs in LETTERS.values():                       # repeats and cancel marks run on over row ends, not over letters
        rr = [r for r in refs if int(r[:3]) in vs]
        vals = values([t for r in rr for t in sig[r]], key)
        i = 0
        for r in rr:
            flat.append((r, sig[r], vals[i:i + len(sig[r])])); i += len(sig[r])
    dec = ["# Key applied sign by sign: key_chart.tsv + key_added.tsv on signs.txt. Not edited. {clear text}; [label] = sign with no value;",
           "# <..> = provisional value. Signs cancelled by the scribe's own marks are left out. Words are run together as written."]
    for r, toks, vals in flat:
        dec.append(f"{r} | " + " ".join(t if v is None else v for t, v in zip(toks, vals) if v != ""))
    (ROOT / "decryption.txt").write_text("\n".join(dec) + "\n", encoding="utf-8")

    holes, per, draft, problems = [], {}, {k: [] for k in LETTERS}, []
    toklist = {k: [] for k in LETTERS}                  # (place, kind, word, hole?) in order, for build_reading.py
    carry = None                                       # a word cut by the row end: (ref, word, output, reasons)
    for r, toks, vals in flat:
        v = int(r[:3])
        letter = next(k for k, vs in LETTERS.items() if v in vs)
        n_words = per.setdefault(v, [0, 0])
        f = {}
        for l in (ROOT / "words" / f"v{v}.txt").read_text(encoding="utf-8").splitlines():
            m = re.match(r"v(\d+\.\d+)\s*\|\s*(.*)", l)
            if m:
                f[m[1]] = m[2]
        line, pos = [], 1
        for part in f.get(r, "").split():
            if part.startswith("+="):                  # a word the scribe left out: supplied, so a hole
                w = part[2:]
                n_words[0] += 1; n_words[1] += 1
                holes.append((f"{r}.{pos}", w, "", "left out by the scribe")); line.append(f"[{w}]")
                toklist[letter].append((f"{r}.{pos}", "cipher", w, "hole")); continue
            m = re.fullmatch(r"(\d+)(?:-(\d+))?=(.+)", part)
            if not m:
                problems.append(f"{r}: cannot read {part!r}"); continue
            a, b, w = int(m[1]), int(m[2] or m[1]), m[3]
            if a != pos or b > len(toks):
                problems.append(f"{r}: range {a}-{b} does not follow {pos - 1} (row has {len(toks)} signs)")
            pos = b + 1
            T, V = toks[a - 1:b], vals[a - 1:b]
            if w == "clear":
                line.append(" ".join(T)); toklist[letter].append((f"{r}.{a}", "clear", " ".join(T), "")); continue
            if w == "0?":
                print(f"NOTE {r}.{a}: unresolved boundary mark, no word assigned ({V})")
                continue
            if w == "0":
                if any(x for x in V):
                    problems.append(f"{r}: signs {a}-{b} write {V} but are entered as nothing")
                continue
            why = []
            for t, x in zip(T, V):
                lab = t.rstrip("?") if not t.startswith("[") else t
                if x is None:
                    why.append("clear text inside a cipher word"); continue
                if x == "":
                    continue
                if "[" in x:
                    why.append(f"{lab}: no value")
                elif lab in weak or "<" in x:
                    why.append(f"{lab}: value rests on one place")
                elif t.endswith("?"):
                    why.append(f"{lab}: shape in doubt")
            core = w.strip("~")
            out = "".join(norm(x) if x and "[" not in x else "?" if x else "" for x in V)
            if out != norm(core):                      # a sign with two attested values: try the second
                alt = "".join(norm(two[t][1]) if t in two else norm(x) if x and "[" not in x else "?" if x else "" for t, x in zip(T, V))
                if alt == norm(core):
                    why.append("alternate key value needed; primary decode gives " + out)
                    out = alt
            if carry:
                if not w.startswith("~"):
                    problems.append(f"{r}: {carry[1]}~ is not carried on")
                else:
                    core, out, why = carry[1] + core, carry[2] + out, carry[3] + why
                    ref = carry[0]
            elif w.startswith("~"):
                problems.append(f"{r}: {w} has no beginning")
            ref = carry[0] if carry and w.startswith("~") else f"{r}.{a}"
            carry = None
            if w.endswith("~"):
                carry = (ref, core, out, why); continue
            want = norm(core)
            if "?" in core:
                why.append("letter not determined")
            if out != want and not why:
                why.append(f"signs give {out}")
            elif out != want and "?" not in out:
                why.append(f"signs give {out}")
            k = core.count("_") + 1
            pv = per.setdefault(int(ref[:3]), [0, 0])
            pv[0] += k
            toklist[letter].append((ref, "cipher", core, "hole" if why else "sure"))
            if why:
                pv[1] += k
                holes.append((ref, core, out, "; ".join(dict.fromkeys(why))))
            line.append((f"[{core}]" if why else core).replace("_", " "))
        while pos <= len(toks) and toks[pos - 1] == "{-}":        # line filler at the end of a row
            pos += 1
        if pos != len(toks) + 1:
            problems.append(f"{r}: words file covers {pos - 1} of {len(toks)} signs")
        draft[letter].append(f"{r} | " + " ".join(line))
    (ROOT / "holes.tsv").write_text("place\tword\tsigns give\twhy it does not count\n" + "\n".join("\t".join(h) for h in holes) + "\n", encoding="utf-8")
    (ROOT / "work").mkdir(exist_ok=True)
    for k, d in draft.items():
        (ROOT / "work" / f"draft_{k}.txt").write_text("\n".join(d) + "\n", encoding="utf-8")
    for k, t in toklist.items():
        (ROOT / "work" / f"tokens_{k}.tsv").write_text("\n".join("\t".join(x) for x in t) + "\n", encoding="utf-8")
    for p in problems:
        print("PROBLEM", p)
    print("folio  cipher words  sure  share")
    for k, vs in LETTERS.items():
        for v in vs:
            n, h = per[v]
            print(f"{FOLIO[v]:>5}  {n:>12}  {n - h:>4}  {(n - h) / n:.3f}")
        n, h = (sum(per[v][q] for v in vs) for q in (0, 1))
        print(f"{k:>8} {n:>9}  {n - h:>4}  {(n - h) / n:.3f}\n")


if __name__ == "__main__":
    main()
