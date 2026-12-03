"""Look for parallel witnesses of the transverse petition in MiDRASH."""
from pathlib import Path
import sys
import re
import zipfile
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from search_misc22218 import pages

anchors = {
    "help/request": ("סייעוני|סיעוני", "בקשתי"),
    "throne/help": ("כסאהכבוד|כסאכבוד", "סייעוני|סיעוני"),
    "Gabriel/help": ("מחנהגבריאל", "סייעוני|סיעוני"),
    "four camps/request": ("ארבעמחנות|ארבעהמחנות", "בקשתי"),
    "angel camps/answer": ("מחנהמיכאל", "תענוני|ענוניבבקשתי"),
}
tests = {key: re.compile(f"(?:{a}).{{0,220}}?(?:{b})") for key,(a,b) in anchors.items()}
babel = "--babel" in sys.argv
if babel:
    quote = "(?:קראשמהבבל|כישםבלל|ומשםהפיצם)"
    clues = {"banish":"להגלות|לאגלאה", "reeds":"על.?קנים|על.?קנין",
             "town":"מןקריתה|מקריתה|ומןקרתה", "petition":"שתסי[י]?עוני",
             "name":"אספנאר|אספנאיר|אספנער"}
    tests = {key:re.compile(f"(?:{quote}.{{0,240}}(?:{other})|(?:{other}).{{0,240}}{quote})")
             for key,other in clues.items()}
counts = Counter()
total = 0
sys.stdout.reconfigure(encoding="utf-8")
with zipfile.ZipFile(sys.argv[1]) as archive, archive.open("Transcriptions.txt") as stream:
    for record in pages(stream):
        total += 1
        header, _, body = record.partition(b" <==\n")
        seq = re.sub("[^א-ת]", "", body.decode())
        required = ("קראשמהבבל","כישםבלל","ומשםהפיצם") if babel else ("סיעוני","סייעוני","בקשתי","תענוני")
        if not any(s in seq for s in required):
            continue
        for key, pattern in tests.items():
            hit = pattern.search(seq)
            if hit:
                counts[key] += 1
                print(key, header.decode(), seq[max(0,hit.start()-18):hit.end()+18])
print(total, dict(counts))
