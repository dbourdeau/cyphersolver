"""Contact sheets for checking the LJS 51 viewer's cipher boxes by eye.

    python tools/ljs51_box_review.py --out output/ljs51/box-review [--all] [--pages 0084_0035,0084_0036]

Each page is drawn as the viewer boxes it (the same rule as chainBoxes() in docs/ljs51-book/tools.js):
  solid green   a chain's cipher lines (the lines its transcription names, else the segmenter's cipher lines in
                the chain's recorded range), labelled with the chain id;
  dashed blue   a range with no cipher line: the chain's plaintext or the compiler's answer running on;
  orange        a line the segmenter calls cipher that no box covers (outside every chain range, or inside a
                range but not named by the transcription): a missed cipher line or a naskh line misread;
  grey numbers  every line the segmenter found, by its index (the manuscript line number used in chains.json).
Without --all only pages with a fallback chain or an orange line are drawn. A wrong call is fixed in
targets/ljs51corpus/viewer_overrides.json ({"lines": {"0084_0035": {"7": "arabic"}}}), a wrong chain range in the
corpus records; then rerun build_ljs51_viewer_analysis.py.
"""
import argparse, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "docs" / "ljs51-book"


def chain_boxes(pid, rows, chains, named):
    """The viewer's rule (chainBoxes() in docs/ljs51-book/tools.js)."""
    out = []
    rows = [r for r in rows if r[1] != "void"]

    def runs_of(lines):
        runs = []
        for r in lines:
            if runs and r[0] - runs[-1][-1][0] == 1:
                runs[-1].append(r)
            else:
                runs.append([r])
        return runs

    def push(ch, run, plain):
        out.append(dict(chain=ch["id"], plain=plain, lines=[r[0] for r in run],
                        box=[min(r[2][0] for r in run), min(r[2][1] for r in run),
                             max(r[2][2] for r in run), max(r[2][3] for r in run)]))
    for ch in chains.get(pid, []):
        mine = [r for r in rows if r[0] in named[ch["id"]]] if ch["id"] in named else None
        for run in runs_of(mine or []):
            push(ch, run, False)
        for a, z in ch["ranges"]:
            if a is None:
                continue
            taken = {l for c, ls in named.items() if c != ch["id"] for l in ls}
            in_range = [r for r in rows if a <= r[0] <= z and r[0] not in taken]
            cipher = [r for r in in_range if r[1] == "cipher"]
            if mine is not None and any(r[0] in named[ch["id"]] for r in in_range):
                continue
            if not cipher:
                for run in runs_of(in_range):
                    push(ch, run, True)
            elif mine is None:
                for run in runs_of(cipher):
                    push(ch, run, False)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--pages")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for old in a.out.glob("sheet_*.jpg"):
        old.unlink()
    chains = json.loads((BOOK / "chains.json").read_text(encoding="utf-8"))
    signs = json.loads((BOOK / "signs.json").read_text(encoding="utf-8"))
    dec = json.loads((BOOK / "decipher.json").read_text(encoding="utf-8"))["pages"]
    labels = {p["id"]: p["label"] for p in json.loads((BOOK / "pages.json").read_text(encoding="utf-8"))}
    try:
        font = ImageFont.truetype("arial.ttf", 18); small = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        font = small = ImageFont.load_default()
    only = set(a.pages.split(",")) if a.pages else None
    tiles, index = [], []
    for pid in sorted(signs):
        if only and pid not in only:
            continue
        rows = signs[pid]
        named = dec.get(pid, {}).get("chainLines", {})
        boxes = chain_boxes(pid, rows, chains, named)
        covered = {l for b in boxes if not b["plain"] for l in b["lines"]}
        orange = [r for r in rows if r[1] == "cipher" and r[0] not in covered and len(r[3]) >= 3]
        fallback = [ch["id"] for ch in chains.get(pid, []) if ch["id"] not in named]
        if not (a.all or only) and not orange and not fallback:
            continue
        if a.all and not boxes and not orange:
            continue
        im = Image.open(BOOK / "pages" / f"{pid}.jpg").convert("RGB")
        W, H = im.size
        d = ImageDraw.Draw(im)
        for r in rows:
            d.text((max(0, r[2][0] * W - 24), r[2][1] * H), str(r[0]), fill=(90, 90, 90), font=small)
        for r in orange:
            x0, y0, x1, y1 = r[2][0] * W, r[2][1] * H, r[2][2] * W, r[2][3] * H
            d.rectangle([x0, y0, x1, y1], outline=(255, 140, 0), width=4)
        for b in boxes:
            x0, y0, x1, y1 = b["box"][0] * W, b["box"][1] * H, b["box"][2] * W, b["box"][3] * H
            if b["plain"]:
                for x in range(int(x0), int(x1), 14):
                    d.line([x, y0, min(x + 7, x1), y0], fill=(30, 90, 220), width=3)
                    d.line([x, y1, min(x + 7, x1), y1], fill=(30, 90, 220), width=3)
                col = (30, 90, 220)
            else:
                d.rectangle([x0, y0, x1, y1], outline=(0, 160, 60), width=3)
                col = (0, 120, 50)
            tag = b["chain"] + (" pt" if b["plain"] else "")
            tw = d.textlength(tag, font=small) + 8
            d.rectangle([x1 - tw, y0 - 18, x1, y0], fill=col)
            d.text((x1 - tw + 4, y0 - 17), tag, fill="white", font=small)
        d.rectangle([0, 0, W, 24], fill=(20, 20, 20))
        d.text((6, 4), f"{pid}  {labels.get(pid, '')}  " + "  ".join(f"{c['id']} {c['ranges']}" for c in chains.get(pid, [])),
               fill="white", font=small)
        tiles.append(im.resize((540, 780)))
        index.append(dict(page=pid, label=labels.get(pid), sheet=len(tiles) // 4 + (1 if len(tiles) % 4 else 0),
                          orange=[r[0] for r in orange], fallback=fallback))
    for n in range(0, len(tiles), 4):
        sheet = Image.new("RGB", (1080, 1560), "white")
        for k, t in enumerate(tiles[n:n + 4]):
            sheet.paste(t, ((k % 2) * 540, (k // 2) * 780))
        sheet.save(a.out / f"sheet_{n // 4 + 1:02d}.jpg", quality=85)
    (a.out / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
    print(len(tiles), "pages on", (len(tiles) + 3) // 4, "sheets in", a.out,
          "| pages with orange lines:", sum(1 for i in index if i["orange"]))


if __name__ == "__main__":
    main()
