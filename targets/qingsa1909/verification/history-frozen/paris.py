"""Reuse the already-published Paris 7157 witness as a separate Sa comparator."""
from collections import defaultdict
import importlib.util
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("baseline", HERE / "replay.py")
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)
PROPOSED = {"6253": "農", "1201": "工", "6500": "部"}


def files():
    source = json.loads((baseline.INPUT / "pr1873_files.json").read_text(encoding="utf-8"))
    return {r["filename"].split("targets/qing1909wires/", 1)[1]: r for r in source
            if r["filename"].startswith("targets/qing1909wires/")}


def additions(file):
    return [line[1:] for line in file["patch"].splitlines()
            if line.startswith("+") and not line.startswith("+++")]


def main():
    prior_pr = files()
    quote, = additions(prior_pr["paris_quotation.txt"])
    rows = {}
    for line in additions(prior_pr["7157/decryption.tsv"]):
        if re.match(r"^\d+\t", line):
            i, code, _ = line.split("\t")
            rows[int(i)] = code
    assert len(quote) == 67 and len(rows) == 71
    aligned = [(rows[i], char) for i, char in enumerate(quote, 1)]
    print("Paris quotation check of frozen Sa ministry candidates:")
    for trial, guess in PROPOSED.items():
        observed = [(i, char) for i, (code, char) in enumerate(aligned, 1) if code == trial]
        print(trial, guess, observed or "no occurrence",
              "agrees" if observed and all(char == guess for _, char in observed) else "")
    assert all(char == PROPOSED[code] for code, char in aligned if code in PROPOSED)

    sa2199 = baseline.groups("2199")
    period = (baseline.INPUT / "sa_2199_clear.txt").read_text(encoding="utf-8").strip().replace("楊", "彬")
    sa2199[8] = "4275"
    strict = {code: char for code, (char, _) in baseline.fixed_map()[0].items()}
    known = {**strict, **dict(zip(sa2199, period))}
    blocked = {rows[18], rows[49]}
    print("Paris documented incompatible code types:", sorted(blocked))
    evidence = defaultdict(set)
    for code, char in aligned:
        if code not in blocked:
            evidence[code].add(char)

    paris = {}
    for code, options in sorted(evidence.items()):
        if len(options) != 1:
            print("Paris within-quotation conflict:", code, "".join(sorted(options)))
            continue
        (char,) = options
        if code in known and known[code] != char:
            print("Paris conflict with prior maps:", code, char, "vs", known[code])
            continue
        paris[code] = char
    raw2199 = [(i, code, char) for i, (code, char) in enumerate(zip(sa2199, period), 1)
               if i > 1 and code in paris]
    raw_transfer = sum(paris[code] == char for _, code, char in raw2199)
    print("Paris and Sa 2199 accepted overlap:", raw_transfer, "of", len(raw2199), "body occurrences", raw2199)
    code2049 = baseline.groups("2049")
    print("Sa 2049 additions from the previously published Paris quotation:")
    for pos, code in enumerate(code2049, 1):
        if code in paris and code not in known:
            i = next(i for i, (c, _) in enumerate(aligned, 1) if c == code)
            print(pos, code, paris[code], f"Paris position {i}", sep="\t")
    final = {**paris, **known}
    output = baseline.render(final, code2049)
    print(f"Projection {sum(code in final for code in code2049)}/56:", output)


if __name__ == "__main__":
    main()
