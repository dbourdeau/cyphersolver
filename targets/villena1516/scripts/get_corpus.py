"""get_corpus.py : fetches printed Castilian texts of about 1450-1560 (OCR of the Internet Archive; IMPACT-es from Zenodo) into CORPUS_DIR.

CORPUS_DIR is an environment variable; without it a folder villena1516_corpus in the temporary directory is used. Files already there are kept.
Two volumes of modern Spanish (the 41 and 3234 of the list) serve only to tell the editors' prose from the letters."""
import sys, os, json, tempfile, urllib.request, urllib.parse, concurrent.futures as cf, time
sys.stdout.reconfigure(encoding='utf-8')
CORPUS = os.environ.get('CORPUS_DIR') or os.path.join(tempfile.gettempdir(), 'villena1516_corpus')
RAW = os.path.join(CORPUS, 'raw'); IMP = os.path.join(CORPUS, 'impact'); os.makedirs(RAW, exist_ok=True); os.makedirs(IMP, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (corpus builder)'}
IA = '''correspondenciad00gm cartasdelcardena00jime cartasdelossecre00jime documentosescogi00alba memoriasparalah00villgoog
gri_cartasyrelac00cort crnicasdelgran00rodruoft 25-bernaldez
memorialhistri35realuoft memorialhistri36realuoft memorialhistri37realuoft memorialhistri38realuoft memorialhistri39realuoft
memorialhistri41realuoft memorialhistrico3234real'''.split()
ZEN = 'https://zenodo.org/records/10017218/files/{}?download=1'

def get(url, t=45):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=t).read()

def ia(i):
    out = os.path.join(RAW, i[:60] + '.txt')
    if os.path.exists(out) and os.path.getsize(out) > 20000: return i, 'have', os.path.getsize(out)
    try:
        meta = json.loads(get('https://archive.org/metadata/' + urllib.parse.quote(i)))
        names = [f['name'] for f in meta.get('files', []) if f['name'].endswith('_djvu.txt')]
        if not names: return i, 'no text', [f['name'] for f in meta.get('files', [])][:4]
        b = get('https://archive.org/download/' + urllib.parse.quote(i) + '/' + urllib.parse.quote(names[0]), 60)
        open(out, 'wb').write(b); return i, meta.get('metadata', {}).get('title'), len(b)
    except Exception as e:
        return i, 'ERR', repr(e)[:120]

def impact(n):
    out = os.path.join(IMP, n)
    if os.path.exists(out): return n, 'have', os.path.getsize(out)
    try: b = get(ZEN.format(n), 120); open(out, 'wb').write(b); return n, 'IMPACT-es', len(b)
    except Exception as e: return n, 'ERR', repr(e)[:120]

if __name__ == '__main__':
    t = time.time()
    with cf.ThreadPoolExecutor(4) as ex:
        fs = [ex.submit(ia, i) for i in IA] + [ex.submit(impact, f'spanish-impact-{z}-txt.zip') for z in ('BVC', 'GT')]
        for f in cf.as_completed(fs): print(*f.result(), sep=' | ', flush=True)
    print(round(time.time() - t, 1), 's')
