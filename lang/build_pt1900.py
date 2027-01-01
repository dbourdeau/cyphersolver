"""Build the Portuguese documentary prose corpus of 1510-1921 (pt-documents) and merge it into the pt word list.

Sources are printings of 1842-1921 read from Internet Archive full text (<id>_djvu.txt): letters and diplomatic papers of
1510-1700, diplomatic and parliamentary papers of 1820-1900, colonial reports of 1890-1918, and a few books in the spelling
of the 1911 reform (ele, telegrama). They were chosen by date and kind, not by their effect on any score.

Paragraphs that are not Portuguese (function-word rate, and more Portuguese than Spanish, French, Italian or Latin function
words) are dropped. A word is kept only if at least two of the works have it, which removes most OCR debris and one-book names.

    python -m lang.build_pt1900 [DIR]

DIR holds <id>/text.txt files already downloaded; without it each text is fetched once into lang/corpora/ia/<id>/.
Writes lang/corpora/pt-documents.txt and lang/lexicons/pt.json.gz, the MERGE of its words with the former list in
lang/lexicons/borrowed/pt.json.gz (so a second run gives the same bytes): the former words stay, each word of three
letters or more with the larger of the two counts; the one- and two-letter words stay as they were. No other language's
list is touched.
"""
import collections, gzip, json, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'docs'))
from lang import lm  # noqa: E402
from lang.corpora import UA  # noqa: E402

OUT = ROOT / 'lang' / 'corpora' / 'pt-documents.txt'
LEXICON = ROOT / 'lang' / 'lexicons' / 'pt.json.gz'
BASE = ROOT / 'lang' / 'lexicons' / 'borrowed' / 'pt.json.gz'   # the former list, never rewritten
WORKS = {                                                        # work -> Internet Archive ids
    # Letters and papers of 1510-1700
    'albuquerque1884': ['cartasdeaffonso00albugoog'],            # Cartas de Affonso de Albuquerque
    'corpo1886': ['corpodiplomatico09acad'],                     # Corpo diplomatico portuguez, vol. 9 (1560-61)
    'coutinho1920': ['correspondncia00sousuoft'],                # Sousa Coutinho, letters from The Hague, 1643-50
    'vieira1855': ['cartasdopadrean00vieigoog'],                 # Antonio Vieira, letters, vol. 1
    'duarte1890': ['historiadoinfan02coel'],                     # Ramos Coelho, Infante D. Duarte, vol. 2, with documents
    'quadro1842': ['p2quadroelementa04sant', 'quadroelementard18sant'],   # Santarem, Quadro elementar, 4 pt 2 and 18
    # Diplomatic and parliamentary papers of 1820-1900
    'palmella1851': ['despachosecorres01palmuoft', 'despachosecorres02palmuoft'],
    'lima1874': ['correspondencia00limagoog'],                   # Abreu e Lima, official correspondence, 1828-35
    'saldanha1906': ['correspondenciad03henriala'],              # Saldanha, mission of 1840-41
    'cortes1883': ['documentosparaa01portgoog', 'documentosparaa06portgoog'],
    'negocios1889': ['negociosexterno01portgoog', 'negociosexterno07portgoog', 'negociosexterno15portgoog',
                     'negociosexterno17portgoog'],               # Negocios externos, papers laid before the Cortes, 1889-1900
    # Colonial reports and memoirs, 1890-1918
    'lunda1890': ['lundaouosestado00carv'],
    'providencias1900': ['providenciaspub01albugoog'],           # Mousinho de Albuquerque, Mozambique, 1896-98
    'mocambique1904': ['documentosoffic00mogoog'],               # Companhia de Mocambique and the government, 1899-1904
    'guine1905': ['subsidiosparaah00barcgoog'],                  # Barcellos, Cabo Verde e Guine, pt 3
    'cuamato1908': ['conferenciasobr00rogoog'],                  # Rocadas, the Cuamato operations
    # Books in the spelling of 1911
    'angola1918': ['populaesindgena00dini'],                     # Ferreira Dinis, report on the peoples of Angola
    'biblioteca1912': ['relatriosbre00samp'],                    # report on a library and archive
    'crise1921': ['crisepoliticaemp00faze'],
    'marrocos1916': ['marrocosetrsme00guimuoft'],
    'museu1913': ['defensaodomuseue00vasc'],
    'excursoes1916': ['excursoesaotermo00unse'],
}
# words that tell Portuguese from its neighbours, after normalisation (v = u, j = i)
PORTUGUESE = set('que de a o e os as do da dos das em no na nos nas ao aos um uma hum huma nao se com por para como mais ou '
                 'seu sua pelo pela'.split())
OWN = set('o os do da dos das em na nas ao aos um uma hum huma nao com pelo pela foi muito ou'.split())
OTHERS = [set(x.split()) for x in ('el los las del y en con su un una lo al muy es', 'le les des du et est un une dans qui pour',
                                   'il di che gli della del et per con non si la', 'et in ad cum non quod ut est per ac qui')]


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
    """Portuguese paragraphs, as lists of normalised words."""
    t = without_notices(t)
    t = re.sub(r'[-¬]\s*\n\s*', '', t).replace('ſ', 's')
    for par in re.split(r'\n\s*\n', t):
        ws = lm.norm(par, 'early').split()
        own = sum(x in OWN for x in ws)
        if (len(ws) >= 12 and sum(x in PORTUGUESE for x in ws) / len(ws) >= 0.25
                and all(own > sum(x in o for x in ws) for o in OTHERS)):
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
    print('wrote', OUT, sum(new.values()), 'words; lexicon pt', len(old), '->', len(keep))


if __name__ == '__main__':
    main(sys.argv[1:])
