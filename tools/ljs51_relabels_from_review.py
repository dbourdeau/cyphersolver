"""Turn reviewed catalogue findings into targets/ljs51corpus/sign_relabels.json fixes.

    python tools/ljs51_relabels_from_review.py findings1.jsonl findings2.jsonl ... [--min medium] [--round 1]

A finding names a catalogue instance as it appears on a chain sheet (tools/ljs51_token_catalogue.py): sheet, label,
instance number n. It is resolved to (image, line, k) through targets/ljs51corpus/sign_catalogue.json, so run this
against the catalogue the reviewers saw. "belongs:Sx" moves the instance to label Sx; "not-a-sign" and
"unknown-shape" remove its letter. Fixes are added to the file (an existing fix for the same instance is replaced).
"""
import argparse, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "targets" / "ljs51corpus"
RANK = {"low": 0, "medium": 1, "high": 2}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("findings", nargs="+", type=Path)
    ap.add_argument("--min", default="medium")
    ap.add_argument("--round", type=int, default=1)
    a = ap.parse_args()
    cat = json.loads((CORPUS / "sign_catalogue.json").read_text(encoding="utf-8"))["chains"]
    sheet_chain = {}
    for chain in cat:
        sheet_chain["chain_" + chain.replace("+", "_") + ".jpg"] = chain
    path = CORPUS / "sign_relabels.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {
        "_note": ("Reviewed corrections of the LJS 51 sign catalogue (tools/ljs51_token_catalogue.py): each fix names one "
                  "sign box (image, line, k counted from the right) of a chain; 'to' is the label it really is, null when the box "
                  "is no sign of the chain (a divider, fragment, two signs, a shape the key lacks). Applied by "
                  "build_ljs51_viewer_analysis.py; the letter shown becomes that label's key letter."), "fixes": []}
    have = {(f["image"], f["line"], f["k"]): i for i, f in enumerate(data["fixes"])}
    n_add = n_skip = n_miss = 0
    for fp in a.findings:
        for line in fp.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            f = json.loads(line)
            if RANK.get(f.get("confidence", "low"), 0) < RANK[a.min]:
                n_skip += 1; continue
            chain = sheet_chain.get(f["sheet"])
            lab = cat.get(chain, {}).get(f["label"])
            inst = next((i for i in (lab or {}).get("instances", []) if i.get("n") == f["n"]), None)
            if not inst:
                n_miss += 1; print("not found:", f); continue
            m = re.match(r"belongs:\s*([^\s,;]+)", f["verdict"])
            to = m.group(1) if m else None
            if to and to not in cat[chain]:
                n_miss += 1; print("no such label:", f); continue
            fix = dict(chain=chain, image=inst["image"], line=inst["line"], k=inst["k"], label=f["label"], to=to,
                       why=f["verdict"] + (": " + f["note"] if f.get("note") else ""), confidence=f.get("confidence"), round=a.round)
            key = (fix["image"], fix["line"], fix["k"])
            if key in have:
                data["fixes"][have[key]] = fix
            else:
                have[key] = len(data["fixes"]); data["fixes"].append(fix)
            n_add += 1
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{n_add} fixes written ({len(data['fixes'])} in file), {n_skip} below --min {a.min}, {n_miss} not resolved")


if __name__ == "__main__":
    main()
