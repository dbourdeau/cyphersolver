"""Fetch the 142 Wolne Lektury plain texts used as the Polish language model (Baroque and Enlightenment authors,
selected by the site's epoch field) into work/corpus/, one request every 3 s, and check each against the SHA-256 list
scripts/wolnelektury_sha256.txt (the copies used on 11 Dec 2026). Run: python3 scripts/fetch_corpus.py"""
import os, sys, time, hashlib, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
OUT = os.path.join(BASE, 'work', 'corpus'); os.makedirs(OUT, exist_ok=True)
bad = 0
for line in open(os.path.join(HERE, 'wolnelektury_sha256.txt')):
    sha, name = line.split()
    p = os.path.join(OUT, name)
    if not os.path.exists(p):
        url = 'https://wolnelektury.pl/media/book/txt/' + name
        req = urllib.request.Request(url, headers={'User-Agent': 'cipher-research-script'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=60).read()); time.sleep(3)
    if hashlib.sha256(open(p, 'rb').read()).hexdigest() != sha:
        bad += 1; print('hash differs:', name)
print('done;', bad, 'files differ from the 11 Dec 2026 copies')
