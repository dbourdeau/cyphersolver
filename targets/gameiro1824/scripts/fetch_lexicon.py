"""Fetch the two word lists the frozen lexicon.py reads (hermitdave/FrequencyWords, 2018 OpenSubtitles lists;
code MIT, content CC-BY-SA 4.0; not committed here) to the path lexicon.py expects, three folders above scripts/
(that is, <repository root>/sources/raw/brazil1825_2026-12-09/lexicon/), and check them against the freeze manifest.
Run from this folder:  python3 fetch_lexicon.py"""
import hashlib, pathlib, time, urllib.request
HERE = pathlib.Path(__file__).resolve().parent
DEST = (HERE / '../../../sources/raw/brazil1825_2026-12-09/lexicon').resolve()
BASE = 'https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/'
FILES = {'pt_50k.txt': ('pt/pt_50k.txt', 'f97704382f97273ff59488b1885e7ac90d20f81fd92e5fbad3e3ce43633f495c'),
         'pt_br_50k.txt': ('pt_br/pt_br_50k.txt', 'a61d6f2ede97c5daad5fb3907b72a228f0aff12668be6d24da590d20804fa611')}
DEST.mkdir(parents=True, exist_ok=True)
for name, (path, sha) in FILES.items():
    f = DEST / name
    if not f.exists():
        f.write_bytes(urllib.request.urlopen(BASE + path, timeout=60).read())
        time.sleep(2)
    got = hashlib.sha256(f.read_bytes()).hexdigest()
    print(name, 'OK' if got == sha else f'MISMATCH {got}')
