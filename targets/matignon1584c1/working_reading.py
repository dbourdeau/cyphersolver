"""Replay all 70 lines. Run without arguments to check, or --audit for TSV."""
import argparse
import csv
import hashlib
import sys

import comiac_report
from page_turn import ROOT, table


def require(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", action="store_true", help="emit one TSV row per filed position")
    args = parser.parse_args()
    t = ROOT / "texts"
    for path, digest in [
        (t/"transcription.txt", "bb596fcd0bc5d4ccf9415b6bac8e8c3c17216eec5ea082b8566c48e3c585534b"),
        (ROOT/"key.tsv", "eb00fd85de7f22d406b642779de93929ae4696301aef496cdf3538e9fee43404"),
    ]:
        raw = path.read_bytes().replace(b"\r\n", b"\n")
        require(hashlib.sha256(raw).hexdigest() == digest, f"Recheck against changed source {path}")
    key = table(ROOT/"key.tsv")
    labels = ([f"R{i:02}" for i in range(1, 34)] + [f"V{i:02}" for i in range(1, 31)]
              + [f"H{i}" for i in range(1, 8)])
    source = [s.split() for s in (t/"transcription.txt").read_text(encoding="utf8").splitlines()]
    require([s[0] for s in source] == [r+":" for r in labels], "Source rows changed")
    blocks = (t/"working_reading.md").read_text(encoding="utf8").split("~~~")
    require(len(blocks) % 2 == 1, "Unclosed reading block")
    rows = [line.split(maxsplit=1) for block in blocks[1::2] for line in block.strip().splitlines()]
    require([r for r, text in rows] == labels, "Missing, duplicate or reordered reading")
    changes = {}
    with (t/"working_changes.tsv").open(encoding="utf8", newline="") as f:
        reader = csv.reader(f, delimiter="\t")
        require(next(reader) == ["line", "position", "filed_sign", "trial_value"], "Bad header")
        for r, pos, token, value in reader:
            site = (r, int(pos))
            require(site not in changes and value, f"Duplicate or blank at {site}")
            changes[site] = (token, "" if value == "-" else value)
    audit = []
    trial = {}
    for (r, text), (_, *tokens) in zip(rows, source):
        values = []
        for i, token in enumerate(tokens, 1):
            old = key.get(token, "?")
            expected, value = changes.pop((r, i), (token, old))
            require(expected == token, f"{r}.{i} expected {expected}, found {token}")
            values.append(value)
            audit.append((r, i, token, old or "-", value or "-", int(old != value)))
        trial[r] = values
        target = text.translate(str.maketrans("", "", " ‹›'"))
        require("".join(values) == target, f"{r} replay {''.join(values)} differs from {target}")
    require(not changes and len(audit) == 2998, f"Unapplied changes {changes}")
    report = (t/"comiac_report.tsv").read_text(encoding="utf8")
    require(report == comiac_report.render(), "Comiac comparison changed")
    for group in csv.DictReader(report.splitlines(), delimiter="\t"):
        values = trial[group["line"]][int(group["first"])-1:int(group["last"])]
        require("".join(values) == group["trial"].replace(" ", ""), f"Comiac mismatch {group}")
    if args.audit:
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(["line", "position", "filed_sign", "key_value", "trial_value", "changed"])
        writer.writerows(audit)
    else:
        print(len(rows), "lines,", len(audit), "positions,", sum(a[-1] for a in audit),
              "local changes,", sum(a[-1] and a[4] == "-" for a in audit), "omissions")
        print("Reading and Comiac alignment agree. This checks consistency only.")


if __name__ == "__main__":
    main()
