"""Verification sheets for reviewed sign-catalogue findings: each finding's snippet beside its own row and the row
it is said to belong to, numbered, for a second reader to confirm or reject.

    python tools/ljs51_relabel_verify.py --images output/ljs51 findings*.jsonl --out output/ljs51/token-verify

Writes <out>/verify_<nn>.jpg and <out>/verify.json (the numbered findings, resolved to image/line/k).
"""
import argparse, json, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "targets" / "ljs51corpus"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("findings", nargs="+", type=Path)
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--signs", default="signs_v3")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for f in a.out.glob("verify_*.jpg"):
        f.unlink()
    cat = json.loads((CORPUS / "sign_catalogue.json").read_text(encoding="utf-8"))["chains"]
    sheet_chain = {"chain_" + c.replace("+", "_") + ".jpg": c for c in cat}
    idx = {}

    def crop(image, line, k):
        if image not in idx:
            recs = json.loads((a.images / a.signs / image[-4:] / "index.json").read_text(encoding="utf-8"))
            idx[image] = {(r["line"], r["pos"]): r["file"] for r in recs if r["kind"] == "sign"}
        fn = idx[image].get((line, k + 1))
        return Image.open(a.images / a.signs / image[-4:] / fn).convert("RGB") if fn else Image.new("RGB", (64, 64), "white")
    items = []
    for fp in a.findings:
        for line in fp.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            f = json.loads(line)
            chain = sheet_chain.get(f["sheet"])
            if not chain or f.get("n", 0) == 0:
                continue
            row = cat[chain].get(f["label"])
            inst = next((i for i in (row or {}).get("instances", []) if i["n"] == f["n"]), None)
            if not inst:
                continue
            m = re.match(r"belongs:\s*([^\s,;]+)", f["verdict"])
            items.append(dict(f, chain=chain, image=inst["image"], line=inst["line"], k=inst["k"], to=m.group(1) if m else None))
    try:
        font = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        font = ImageFont.load_default()
    T, PER = 58, 8

    def others(chain, lab, skip, n=6):
        lst = [i for i in cat[chain].get(lab, {}).get("instances", []) if (i["image"], i["line"], i["k"]) != skip]
        return lst[:n]
    for s in range(0, len(items), PER):
        part = items[s:s + PER]
        sh = Image.new("RGB", (1260, len(part) * (T + 40) + 10), "white"); d = ImageDraw.Draw(sh)
        y = 6
        for n, it in enumerate(part):
            num = s + n + 1
            it["num"] = num
            claim = f"is {it['to']}" if it["to"] else it["verdict"]
            d.text((4, y), f"#{num}  {it['chain']} row {it['label']} #{it['n']}  claim: {claim}", fill="black", font=font)
            yy = y + 18
            sh.paste(crop(it["image"], it["line"], it["k"]).resize((T, T)), (4, yy))
            d.rectangle([2, yy - 2, T + 5, yy + T + 1], outline=(220, 0, 0), width=3)
            x = T + 24
            d.text((x, yy + T // 2 - 8), it["label"] + ":", fill="black", font=font)
            for j, i in enumerate(others(it["chain"], it["label"], (it["image"], it["line"], it["k"]))):
                sh.paste(crop(i["image"], i["line"], i["k"]).resize((T - 8, T - 8)), (x + 44 + j * (T - 4), yy + 4))
            if it["to"]:
                x2 = 720
                d.text((x2, yy + T // 2 - 8), it["to"] + ":", fill=(0, 90, 200), font=font)
                for j, i in enumerate(others(it["chain"], it["to"], None)):
                    sh.paste(crop(i["image"], i["line"], i["k"]).resize((T - 8, T - 8)), (x2 + 44 + j * (T - 4), yy + 4))
            y += T + 40
        sh.save(a.out / f"verify_{s // PER + 1:03d}.jpg", quality=82)
    (a.out / "verify.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(items), "findings on", (len(items) + PER - 1) // PER, "sheets in", a.out)


if __name__ == "__main__":
    main()
