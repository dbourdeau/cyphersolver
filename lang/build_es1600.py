"""Build the Spanish documentary prose corpus of 1480-1650 (es-1600-documents) and merge it into the es word list.

Sources are public-domain printings of 1842-1900 read from Internet Archive full text (<id>_djvu.txt): letters, reports and
acts of 1480-1650. About half keep the spelling of the manuscripts (dixo, hazer, quando, auia, rescebir); the others modernise
it. They were chosen by date and kind, not by their effect on any score.

Paragraphs that are not Spanish (function-word rate) are dropped. A word is kept only if at least two of the nine works
have it, which removes most OCR debris and one-book names.

    python -m lang.build_es1600 [DIR]

DIR holds <id>/text.txt files already downloaded; without it each text is fetched once into lang/corpora/ia/<id>/.
Writes lang/corpora/es-1600-documents.txt and lang/lexicons/es.json.gz, the MERGE of its words with the former list in
lang/lexicons/borrowed/es.json.gz (so a second run gives the same bytes): the former words stay, each word of three
letters or more with the larger of the two counts; the one- and two-letter words stay as they were. No other language's
list is touched.
"""
import collections, gzip, json, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'docs'))
from lang import lm  # noqa: E402
from lang.corpora import UA  # noqa: E402

OUT = ROOT / 'lang' / 'corpora' / 'es-1600-documents.txt'
LEXICON = ROOT / 'lang' / 'lexicons' / 'es.json.gz'
BASE = ROOT / 'lang' / 'lexicons' / 'borrowed' / 'es.json.gz'   # the former list, never rewritten
WORKS = {                                                        # work -> Internet Archive ids
    # Documentos escogidos del Archivo de la Casa de Alba, 1891
    'alba1891': ['documentosescogi00alba'],
    # Cartas de Indias, 1877
    'indias1877': ['cartasdeindias00fomegoog'],
    # Coleccion de documentos ineditos ... de Ultramar, 2nd series, vols 2 (1886) and 13 (1900). Vols 22 and 23 are left
    # out: Internet Archive dates them 1885, but they were printed about 1930.
    'ultramar1886': ['colecciondocument02seririch', 'coleccindedocu13real'],
    # Actas de las Cortes de Castilla (1563-1579), vols 1, 3, 5
    'cortes1861': ['actasdelascortes01cast', 'actasdelascortes03cast', 'actasdelascortes05cast'],
    # Cartas de algunos PP. de la Compania de Jesus, 1634-1648 (Memorial historico espanol, vols 13-18)
    'jesuitas1861': [f'memorialhistri{n}realuoft' for n in range(13, 19)],
    # Barrantes Maldonado, Ilustraciones de la Casa de Niebla, 1541 (Memorial historico espanol, 1857)
    'niebla1857': ['memorialhistric00smengoog'],
    # Cabrera de Cordoba, Relaciones de las cosas sucedidas en la corte de Espana, 1599-1614
    'cabrera1857': ['relacionesdelasc00cabr'],
    # Nueva coleccion de documentos ineditos: letters of Requesens, Zuniga and others, 1570s
    # (nuevacoleccinde05unkngoog is left out: a second scan of the volume in nuevacoleccinde01rayogoog)
    'nueva1892': ['nuevacoleccinde00zalgoog', 'nuevacoleccinde01rayogoog', 'nuevacoleccinde04unkngoog',
                  'nuevacoleccinde07unkngoog'],
    # Coleccion de documentos ineditos para la historia de Espana, vols 25 and 42
    'codoin': ['coleccindedocum66unkngoog', 'bub_gb_LqxDAAAAYAAJ'],
}
SPANISH = set('de que la el en y a los las se por con no del lo su para al como le es una un mas'.split())


def fetch(i, given):
    if given:
        return (pathlib.Path(given) / i / 'text.txt').read_text(encoding='utf-8', errors='replace')
    p = ROOT / 'lang' / 'corpora' / 'ia' / i / 'text.txt'
    if not p.exists():
        url = f'https://archive.org/download/{i}/{i}_djvu.txt'
        b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()  # a refusal stops the build
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b)
        time.sleep(8)
    return p.read_text(encoding='utf-8', errors='replace')


def without_notices(t):
    """The text without Google's notice at the front of a scan and its line at the foot of each page."""
    front = [m.end() for m in re.finditer(r'(?i)books\s*\.\s*google[^\n]*|google[^\n]*(?=\n)', t[:12000])]
    if front and re.search(r'(?i)google', t[:3000]):
        t = t[front[-1]:]
    return re.sub(r'(?im)^.*(?:digiti[sz]ed\s+by|google).*$', '', t)


def paragraphs(t):
    """Spanish paragraphs, as lists of normalised words."""
    t = without_notices(t)
    t = re.sub(r'[-¬]\s*\n\s*', '', t).replace('ſ', 's')
    for par in re.split(r'\n\s*\n', t):
        ws = lm.norm(par, 'early').split()
        if len(ws) >= 12 and sum(x in SPANISH for x in ws) / len(ws) >= 0.25:
            yield ws


def main(argv):
    given = argv[0] if argv else None
    old = json.load(gzip.open(BASE, 'rt', encoding='utf-8'))
    texts = {work: [p for i in ids for p in paragraphs(fetch(i, given))] for work, ids in WORKS.items()}
    spread = collections.Counter(w for pars in texts.values() for w in {w for p in pars for w in p})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as fh:
        for work, pars in texts.items():
            for p in pars:
                fh.write(' '.join(w for w in p if spread[w] >= 2) + '\n\n')
            print(work, len(pars), 'paragraphs,', sum(map(len, pars)), 'words')
    import _check_reading as cr
    new = collections.Counter(w for line in open(OUT, encoding='utf-8') for w in line.split())
    merged = {w: max(new[w], old.get(w, 0)) for w in set(new) | set(old)}
    keep = {w: n for w, n in merged.items() if n >= cr.LEX_MIN_COUNT and len(w) >= 3}
    keep.update({w: n for w, n in old.items() if len(w) <= 2})   # the short words stay the former ones
    with open(LEXICON, 'wb') as raw, gzip.GzipFile(filename='', fileobj=raw, mode='wb', mtime=0) as g:
        g.write(json.dumps(keep, separators=(',', ':'), sort_keys=True).encode())
    print('wrote', OUT, sum(new.values()), 'words; lexicon es', len(old), '->', len(keep))


if __name__ == '__main__':
    main(sys.argv[1:])
