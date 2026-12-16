"""Compare the 34 early cross labels to the six-page edition and replay it."""
from collections import Counter
from pathlib import Path
import csv
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "f207-209"


def replay(script, *args):
    return subprocess.check_output(
        [sys.executable, "-X", "utf8", script, *args], text=True, encoding="utf-8"
    )


def check():
    key = json.loads((ROOT / "key_hand2.json").read_text(encoding="utf-8"))
    rows = {}
    for page in sorted(ROOT.glob("f20??/lines.tsv")):
        folio = page.parent.name
        literal = replay(ROOT / "f209v/replay.py", "--folio", folio)
        assert literal == page.with_name("decryption.tsv").read_text(encoding="utf-8"), folio
        with page.open(encoding="utf-8") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                rows[folio, int(row["line"])] = row["signs"].split()
    assert len(rows) == 136
    for lang in ("fr", "en"):
        joined = replay(EDITION / "join_reading.py", lang)
        assert joined == (EDITION / f"reading_{lang}.txt").read_text(encoding="utf-8")
    words = (EDITION / "reading_fr.txt").read_text(encoding="utf-8").split()
    assert (len(words), sum("[?" in w for w in words), sum("[...]" in w for w in words)) == (971, 16, 6)

    proposed = replay(ROOT / "f209v/replay.py", "--folio", "f207r", "--proposed")
    assert "aiendernierlieu[e?]scri" in proposed and "nd[e?]i[m]portance" in proposed

    counts = Counter()
    sites = []
    for line in (EDITION / "transcription_fable.txt").read_text(encoding="utf-8").splitlines():
        if not line.startswith("f") or "+" not in line:
            continue
        folio, number, signs = line.split(maxsplit=2)
        n = int(number[1:3])
        for pos, old in enumerate(signs.split(), 1):
            if old not in ("+", "+e", "+m"):
                continue
            # The revised reading inserts r in plusieurs before gentilzhommes.
            j = pos + int((folio, n, pos) == ("f207r", 24, 21))
            sign = rows[folio, n][j - 1]
            counts[old, sign] += 1
            sites.append((folio, n, j, sign))
            print(f"{folio}.{n}.{pos} {old} -> {j} {sign} {key[sign]}")
    print(counts)
    assert counts == Counter({
        ("+", "+"): 16, ("+", "4"): 3, ("+e", "+"): 5,
        ("+e", "4"): 6, ("+m", "+"): 2, ("+m", "4"): 2,
    })
    assert sum(r.count("+") for r in rows.values()) == 29
    assert not any(s in ("+e", "+m") for r in rows.values() for s in r)

    # The other two leaves supply all six remaining + signs and nearby 4s.
    for page, positions in [('f207v', [(2,22),(2,23),(10,2),(10,16),(12,8),(12,10),
                                      (17,17),(17,30),(24,8),(24,13)]),
                            ('f209v', [(8,27),(9,1)])]:
        for line, pos in positions:
            sign = rows[page,line][pos-1]
            assert sign in ('4', '+'), (page,line,pos,sign)
            sites.append((page,line,pos,sign))
    return sites


def sheet(sites, directory):
    """Optional visual check using BnF view numbers at half size."""
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw

    centers = {
        'f207r': (215, [(3280,1190),(3270,1260),(3652,1250),(4076,1290),
                       (3829,1521),(4224,1728),(3922,1814),(4194,2084),
                       (3385,2210),(3150,2380),(3720,2354),(3930,2604),
                       (4084,2670),(2983,2864),(3905,2844),(4038,2985)]),
        'f208r': (216, [(2485,1194),(3120,1202),(2345,1488),(3526,1672),
                       (2275,1793),(2798,2121),(2497,2583),(3062,2751),(2458,3036)]),
        'f208v': (217, [(958,1185),(652,1315),(1387,1635),(1310,1807),
                       (1975,1816),(1689,2145),(924,2557)]),
        'f209r': (217, [(4060,885),(3230,1981)]),
        'f207v': (216, [(1588,1150),(1634,1144),(715,1768),(1386,1778),(990,1935),
                       (1080,1946),(1412,2366),(1952,2380),(970,2912),(1223,2925)]),
        'f209v': (218, [(2036,1002),(766,1107)]),
    }
    out = Image.new('RGB', (900, 10 * 116), 'white')
    draw = ImageDraw.Draw(out)
    index = 0
    for folio, (view, points) in centers.items():
        with Image.open(directory / f'{view}.jpg') as scan:
            assert scan.width in (4821, 4822, 4823)
            for x, y in points:
                page, line, pos, sign = sites[index]
                assert page == folio
                a, b = index % 5 * 180, index // 5 * 116
                out.paste(scan.crop((x-85, y-44, x+85, y+44)), (a, b))
                draw.text((a+33, b+90), f'{page}.{line}.{pos}   {sign}', fill='black')
                patch = np.array(scan.crop((x-40, y-42, x+40, y+42)).convert("L"))
                ratios = []
                for threshold in (140, 150, 160, 170):
                    _, _, stats, centers_px = cv2.connectedComponentsWithStats(
                        (patch < threshold).astype("uint8"))
                    candidates = [k for k in range(1, len(stats)) if stats[k,4] > 35]
                    k = min(candidates, key=lambda k: sum((centers_px[k] - [40,42])**2))
                    w, h = stats[k,2:4]
                    ratios.append(w/h)
                misses = ''.join('!' if (r >= .8) != (sign == '+') else '.' for r in ratios)
                print(page, line, pos, sign, *(f"{r:.3f}" for r in ratios), misses)
                index += 1
    assert index == len(sites)
    out.save(directory / 'crosses.png')


if __name__ == "__main__":
    sites = check()
    if len(sys.argv) == 2:
        sheet(sites, Path(sys.argv[1]))
