"""Find paired anchors on the two faces in the MiDRASH plain-text archive."""
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from search_misc22218 import pages

ANCHORS = {
    "banishment and reeds": ("להגלות", "קנים"),
    "reeds and town": ("קנים", "קרתה|קריתה"),
    "turning harm": ("יעשו.?עמי.?רע", "נפשם"),
    "concealment after escape": ("אמלט", "סתירוני|סתירני"),
    "second name after escape": ("אמלט", "ספנאר|ספנאיר|ספנער|ספגע"),
}

def main(path):
    sys.stdout.reconfigure(encoding="utf-8")
    tests = {key: re.compile(f"({a}).{{0,140}}?({b})") for key, (a,b) in ANCHORS.items()}
    count = Counter()
    total = 0
    with zipfile.ZipFile(path) as archive, archive.open("Transcriptions.txt") as stream:
        for record in pages(stream):
            total += 1
            header, _, body = record.partition(b" <==\n")
            raw = body.decode()
            compact = re.sub("[^א-ת]", "", raw)
            if not any(s in compact for s in ("להגלות","קנים","יעשו","אמלט")):
                continue
            for key, regex in tests.items():
                hit = regex.search(compact)
                if hit:
                    count[key] += 1
                    print(key, header.decode().strip(), compact[max(0,hit.start()-28):hit.end()+28],sep="\t")
    print(total, dict(count))

if __name__ == "__main__":
    main(sys.argv[1])
