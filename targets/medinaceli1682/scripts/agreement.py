#!/usr/bin/env python3
"""Agreement of the frozen table with the Venice office text on the six held-out dispatches.

Coverage (scripts/decode.py) counts tokens that receive any value. This script counts, among
those, the tokens whose value agrees with the office's own Spanish text. The token-to-office
alignment is made by hand and kept in data/office_slots_heldout.tsv; this script only decodes
each token with the frozen table, compares it with its slot, and writes
data/agreement_heldout.tsv. Run from targets/medinaceli1682:

    python3 scripts/agreement.py           write the table and print the summary
    python3 scripts/agreement.py --check   exit 1 if the committed table differs

Verdicts:
  agree       value equals the slot (case and punctuation ignored; u/v and c/z are one letter,
              ss is s; letters in (..) are tried both written out and left out)
  disagree    value differs from the slot; a value where the office has nothing; a null where
              the office has text; or, for a ~span slot, a value found nowhere in the span
  unclear     slot is ?, lies wholly in [..], or is a ~span that contains the value
  unassigned  the frozen table gives no value (not part of agreement)
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402

TABLE = ROOT / "data" / "table_medinaceli_1682.tsv"
SLOTS = ROOT / "data" / "office_slots_heldout.tsv"
OUT = ROOT / "data" / "agreement_heldout.tsv"
LINE = re.compile(r"^(\d{3}[RL] L\d+):(.*)$")


def norm(s):
    s = re.sub(r"[^a-z]", "", s.lower().replace("ç", "c"))
    return s.replace("v", "u").replace("z", "c").replace("ss", "s")


def verdict(value, cls, slot):
    if slot == "?":
        return "unclear"
    if cls == "null":
        return "agree" if slot == "_" else "disagree"
    if slot == "_":
        return "disagree"
    v = norm(value)
    if slot.startswith("~"):
        return "unclear" if v in norm(slot) else "disagree"
    if not norm(re.sub(r"\[[^\]]*\]", "", slot)):
        return "unclear"
    forms = {norm(slot), norm(re.sub(r"\([^)]*\)", "", slot))}
    return "agree" if v in forms else "disagree"


def cipher_tokens(path):
    for raw in path.read_text(encoding="utf-8").splitlines():
        m = LINE.match(raw.strip())
        if not m:
            continue
        body = re.sub(r"<del:[^>]*>", "", m.group(2))
        toks = [p for p in re.findall(r"\{clear:[^}]*\}|\S+", body)
                if not p.startswith("{clear:") and p not in decode.SKIP_TOKENS]
        if toks:
            yield m.group(1), toks


def build():
    table, meta = decode.load_table(TABLE, "full")
    slots, notes = {}, {}
    with SLOTS.open(encoding="utf-8", newline="") as f:
        rows = csv.DictReader((r for r in f if not r.startswith("#")), delimiter="\t")
        for r in rows:
            key = (r["dispatch"], r["page_line"])
            slots[key] = r["slots"].split(" ")
            notes[key] = dict(n.split("=", 1) for n in re.split(r";\s*(?=\d+=)", r["notes"] or "") if n)
    out = [["dispatch", "page_line", "pos", "sign", "value", "status", "office", "verdict", "note"]]
    summary = []
    for d in sorted(p.name for p in (ROOT / "texts").iterdir() if p.is_dir()):
        n = {"tokens": 0, "assigned": 0, "agree": 0, "disagree": 0, "unclear": 0}
        for page_line, toks in cipher_tokens(ROOT / "texts" / d / "cipher.txt"):
            sl = slots.pop((d, page_line))
            if len(sl) != len(toks):
                sys.exit(f"{d} {page_line}: {len(toks)} tokens, {len(sl)} slots")
            for pos, (tok, slot) in enumerate(zip(toks, sl)):
                sign = decode.normalize_token(tok)
                n["tokens"] += 1
                if sign in table:
                    cls, status = meta[sign]
                    value, v = table[sign], verdict(table[sign], cls, slot)
                    n["assigned"] += 1
                    n[v] += 1
                else:
                    value, status, v = "", "", "unassigned"
                out.append([d, page_line, str(pos), tok, value, status, slot, v,
                            notes[(d, page_line)].get(str(pos), "")])
        summary.append((d, n))
    if slots:
        sys.exit(f"slots without a cipher line: {sorted(slots)}")
    return "".join("\t".join(r) + "\n" for r in out), summary


def main():
    text, summary = build()
    if "--check" in sys.argv[1:]:
        if OUT.read_text(encoding="utf-8") != text:
            sys.exit(f"{OUT.name} differs from what this script builds")
        print(f"{OUT.name} matches")
    else:
        OUT.write_bytes(text.encode("utf-8"))
    summary.append(("all six", {k: sum(n[k] for _, n in summary) for k in summary[0][1]}))
    print("dispatch\ttokens\tassigned\tagree\tdisagree\tunclear\tagree/checked\tagree/assigned")
    for d, n in summary:
        checked = n["agree"] + n["disagree"]
        print(f"{d}\t{n['tokens']}\t{n['assigned']}\t{n['agree']}\t{n['disagree']}\t{n['unclear']}\t"
              f"{100 * n['agree'] / checked:.2f}%\t{100 * n['agree'] / n['assigned']:.2f}%")


if __name__ == "__main__":
    main()
