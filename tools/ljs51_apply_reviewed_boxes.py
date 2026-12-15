"""Put hand-reviewed sign boxes into a segmentation export of LJS 51.

    python tools/ljs51_apply_reviewed_boxes.py --images output/ljs51 [--signs signs_v3]

targets/ljs51corpus/reviewed_boxes.json holds, per page image and cipher line, the items of the line right to left
(signs and word dividers) with their boxes in pixels of the master TIFF, as a person drew or accepted them on a
review page. For those lines this script replaces the segmenter's items in <images>/<signs>/<image>/lines.json,
re-cuts the page's 64-px crops from the master and rewrites its index.json, in the format of
tools/ljs51_resegment.py. Run it after ljs51_resegment.py (which would otherwise put the segmenter's boxes back) and
before build_ljs51_viewer_data.py, build_ljs51_viewer_analysis.py and ljs51_token_catalogue.py.
"""
import argparse, json, sys
from pathlib import Path
import cv2

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "targets" / "ljs51corpus"
sys.path.insert(0, str(CORPUS))


def main():
    import segment as SEG
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", type=Path, required=True)
    ap.add_argument("--signs", default="signs_v3")
    a = ap.parse_args()
    reviewed = json.loads((CORPUS / "reviewed_boxes.json").read_text(encoding="utf-8"))["pages"]
    for image, page in reviewed.items():
        d = a.images / a.signs / image[-4:]
        lines = json.loads((d / "lines.json").read_text(encoding="utf-8"))
        g = cv2.cvtColor(cv2.imread(str(a.images / "master" / f"{image}.tif")), cv2.COLOR_BGR2GRAY)
        for L in lines["lines"]:
            items = page["lines"].get(str(L["index"]))
            if items is None:
                continue
            L["items"] = [dict(kind=it["kind"], box=[int(v) for v in it["box"]],
                               **({"how": "reviewed"} if it["kind"] == "divider" else {})) for it in items]
            L["kind"] = "cipher"
            L["n_signs"] = sum(it["kind"] == "sign" for it in items)
            L["n_dividers"] = sum(it["kind"] == "divider" for it in items)
            L["reviewed"] = page.get("reviewed", True)
            L.pop("red_letters", None)
            L.pop("reseg", None)
        for f in d.glob("*.png"):
            f.unlink()
        index = []
        for L in lines["lines"]:
            if "items" not in L:
                continue
            k = 0
            for it in L["items"]:
                if it["kind"] == "divider":
                    name = "%02d_%dd.png" % (L["index"], k)
                else:
                    k += 1
                    name = "%02d_%d.png" % (L["index"], k)
                cv2.imwrite(str(d / name), SEG.norm_crop(g, [int(v) for v in it["box"]]))
                index.append(dict(file=name, image=int(image[-4:]), line=L["index"], pos=k, kind=it["kind"],
                                  box=[int(v) for v in it["box"]], red=it.get("red", []), merged=bool(it.get("merged")),
                                  joined=it.get("joined", []), how=it.get("how")))
        (d / "index.json").write_text(json.dumps(index), encoding="utf-8")
        (d / "lines.json").write_text(json.dumps(lines, default=int), encoding="utf-8")
        print(image, {L["index"]: (L["n_signs"], L["n_dividers"]) for L in lines["lines"] if str(L["index"]) in page["lines"]})


if __name__ == "__main__":
    main()
