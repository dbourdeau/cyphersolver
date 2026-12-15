"""Search the MiDRASH 0.8 Transcriptions.txt.zip for parallels to T-S Misc.22.218."""

import re
import sys
import zipfile
from collections import Counter


def pages(stream):
    pending = b""
    while block := stream.read(4 << 20):
        records = (pending + block).split(b"\n==> ")
        pending = records.pop()
        yield from records
    if pending:
        yield pending


def main(path):
    counts = Counter()
    with zipfile.ZipFile(path) as archive, archive.open("Transcriptions.txt") as stream:
        for record in pages(stream):
            header, _, body = record.partition(b" <==\n")
            page = header.removeprefix(b"==> ").decode().strip()
            raw = body.decode("utf-8")
            compact = re.sub("[^א-ת]", "", raw)
            groups = {
                "seven": "תרהונתר" in compact,
                "final_nun_or_reverse": any(s in compact for s in (
                    "תרהוןתר", "רתנוהרת", "רתןוהרת",
                )),
                "spelling": any(s in compact for s in (
                    "טרהונתר", "תרהונטר", "טרהונטר", "תרהונתיר",
                )),
                "verses": any(s in compact for s in ("מעלאדמתם", "ובקצףגדול", "וישלכםאלארץ", "ויתשם")) and
                          any(s in compact for s in ("שםבלל", "משםהפיצם", "שפתכלהארץ")),
                "escape": any(s in compact for s in ("סתירוניואמלט", "נידוניואמלט", "סתירניואמלט")),
                "banish": "להגלותכתוב" in compact,
                "escape_context": any(s in compact for s in (
                    "תהפךעלנפשם", "אמלטאנימהם", "שמגראון", "השמגדון", "השמגרון",
                )),
                "name": any(s in compact for s in (
                    "אספנאר", "אספנאיר", "אספנאייר", "אספניר", "אספנער",
                )),
                "reeds": "להגלות" in compact and "קנים" in compact and "כתוב" in compact,
                "target": page.startswith("990051370050205171"),
                "parallel": page.startswith("990051202060205171"),
            }
            counts["pages"] += 1
            for name, hit in groups.items():
                if hit:
                    counts[name] += 1
                    print(name, page, raw.replace("\n", " / "), sep="\t")
    print(dict(counts))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1])
