"""Adapter for docs/_replay.py: key.tsv applied by decode.py to transcription.txt, against the cipher words (bold) of reading.md."""
import importlib.util, re
from pathlib import Path
H = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('decode_' + H.name, H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = True
LAT = {'а':'a','б':'b','в':'w','г':'g','д':'d','е':'e','ж':'zh','з':'z','и':'i','і':'ih','й':'ik','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'x','ц':'c','ч':'ch','ш':'sh','щ':'shh','ъ':'q','ы':'oy','ь':'qh','ѣ':'eh','э':'ea','ю':'yu','я':'ya','ѳ':'f'}   # docs/_replay.py compares Latin letters only
lat = lambda t: ''.join(LAT.get(c, c) for c in t.lower())
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return [(k, [[(u, lat(v) if v else v) for u, v in w] for a, w in P if a == 'word']) for k, P in D.run().items()]


def reading():
    out = {}
    for b in re.split(r'\n(?=## )', (H / 'reading.md').read_text(encoding='utf-8'))[1:]:
        k = re.search(r'<!-- (\S+) -->', b)[1]
        out[k] = lat(re.sub(r'\[[^\]]*\?\]', ' [..] ', ' '.join(re.findall(r'\*\*(.+?)\*\*', b, re.S))))   # [...?] = a hole
    return out
