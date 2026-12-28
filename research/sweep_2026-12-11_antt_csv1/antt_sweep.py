"""Whole-volume page sweep of one DigitArq (Torre do Tombo) volume, disk-light.

python3 -I antt_sweep.py <record id> <label> <thumbdir> [start]
Fetches the scan list (/api/rdigital/<id>), then each scan (/rdigital/dissemination?fileId=), one at a time,
3 s apart, honest User-Agent. Each scan is reduced at once to a 420 px wide thumbnail and the full image is
deleted, to keep no page images. Back-off on 403, 429 and 5xx replies: 60 s, then 300 s, then stop.
Then builds contact sheets of 12 thumbnails (4 x 3) labelled with the m-number.
"""
import io, json, os, sys, time, urllib.request, urllib.error
from PIL import Image, ImageDraw

UA = "HistoricalCiphersResearchScript/1.0 (slow, single-thread archival research)"
B = "https://digitarq.arquivos.pt"


def get(url):
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504, 403):
                print("HTTP", e.code, "backing off", flush=True)
                if attempt == 2:
                    raise
                time.sleep(60 if attempt == 0 else 300)
            else:
                raise


def main(rid, label, tdir, start=0):
    os.makedirs(tdir, exist_ok=True)
    lst = json.loads(get(f"{B}/api/rdigital/{rid}?fromIndex=0&max=3000"))["results"]
    lst.sort(key=lambda x: x["name"])
    json.dump(lst, open(os.path.join(tdir, "files.json"), "w"))
    log = open(os.path.join(tdir, "fetch_log.tsv"), "a")
    for i, f in enumerate(lst):
        if i < int(start):
            continue
        out = os.path.join(tdir, f["name"].replace(".jpg", "_t.jpg"))
        if os.path.exists(out):
            continue
        b = get(f"{B}/rdigital/dissemination?fileId={f['id']}")
        im = Image.open(io.BytesIO(b)).convert("L")
        w, h = im.size
        im.resize((420, int(420 * h / w)), Image.LANCZOS).save(out, quality=80)
        log.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')}\t{f['id']}\t{f['name']}\t{len(b)}\t{w}x{h}\n"); log.flush()
        time.sleep(3)
    sheets(tdir, label)


def ink(path):
    import numpy as np
    a = np.asarray(Image.open(path).convert("L"), dtype=float)
    h, w = a.shape
    c = a[int(h * .08):int(h * .92), int(w * .1):int(w * .9)]
    return float((c < np.median(c) - 60).mean())


def sheets(tdir, label, done=0):
    allth = sorted(x for x in os.listdir(tdir) if x.endswith("_t.jpg"))
    th, blank = [], []
    for x in allth:
        (th if ink(os.path.join(tdir, x)) >= 0.004 else blank).append(x)
    open(os.path.join(tdir, "blank_pages.txt"), "w").write("\n".join(blank) + "\n")
    th = th[int(done):]
    sd = os.path.join(tdir, "sheets"); os.makedirs(sd, exist_ok=True)
    for k in range(0, len(th), 12):
        grp = th[k:k + 12]
        ims = [Image.open(os.path.join(tdir, g)) for g in grp]
        cw, ch = 420, max(i.height for i in ims)
        S = Image.new("L", (cw * 4, (ch + 24) * 3), 255)
        d = ImageDraw.Draw(S)
        for j, (g, im) in enumerate(zip(grp, ims)):
            x, y = (j % 4) * cw, (j // 4) * (ch + 24)
            S.paste(im, (x, y + 24))
            d.text((x + 5, y + 4), g.split("_")[-2], fill=0)
        S.save(os.path.join(sd, f"{label}_w{int(done) + k + 1:04d}.jpg"), quality=75)


if __name__ == "__main__":
    if sys.argv[1] == "sheets":
        sheets(sys.argv[2], sys.argv[3], *sys.argv[4:])
    else:
        main(*sys.argv[1:])
