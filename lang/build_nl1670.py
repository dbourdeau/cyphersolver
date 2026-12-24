"""Build the Dutch political and diplomatic prose corpus of 1650-1700 (nl-1670-prose) and merge it into the nl word list.

Sources are public-domain printings read from Internet Archive full text (<id>_djvu.txt):
  modern roman editions (clean OCR): Brieven van Johan de Witt (1919); Journalen van Constantijn Huygens den zoon (1876-81);
  18th-century printings (long s read as f): Brieven ... tusschen Johan de Witt ende de gevolmaghtigden (1723-25, 6 vols);
  Secrete resolutien van de Staten van Holland (1717, 2 vols).

Editorial matter, French and Latin are dropped paragraph by paragraph (early-modern spelling and Dutch function-word
rates). In the long-s printings a word with an f is kept only if it, or a spelling with s for f, occurs in the clean
editions or the former word list. A word is kept only if at least two of the four works have it, which removes most
OCR debris and one-book names.

    python -m lang.build_nl1670 [DIR]

DIR holds <id>/text.txt files already downloaded; without it each text is fetched once into lang/corpora/ia/<id>/.
Writes lang/corpora/nl-1670-prose.txt and lang/lexicons/nl.json.gz, the MERGE of its words with the former list in
lang/lexicons/borrowed/nl.json.gz (so a second run gives the same bytes): the former words stay
(the nl-1600 texts of build_nl1600.py are not needed), each word of three letters or more with the larger of the two
counts; the one- and two-letter words stay as they were. No other language's list is touched.
"""
import collections, gzip, itertools, json, os, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'docs'))
from lang import lm  # noqa: E402
from lang.corpora import UA  # noqa: E402

OUT = ROOT / 'lang' / 'corpora' / 'nl-1670-prose.txt'
LEXICON = ROOT / 'lang' / 'lexicons' / 'nl.json.gz'
BASE = ROOT / 'lang' / 'lexicons' / 'borrowed' / 'nl.json.gz'   # the former list, never rewritten
# work -> (long s, Internet Archive ids)
WORKS = {
    'dewitt1919': (False, ['brievenvanjohand00witt']),
    'huygens': (False, ['journalenvancons01huyg', 'journalenvancons02huyg', 'journalenvancons03huyg',
                        'journaalvanconst00huyg']),
    'dewitt1723': (True, [f'brievengeschreve0{n}witt' for n in range(1, 7)]),
    'resolutien1717': (True, ['secreteresolutie01holl', 'secreteresolutie02holl']),
}
OLD_SPELLING = re.compile(r'ck|gh|ae|uy|ey|\booc\b|\bsy\b|\bfy\b|\bende\b', re.I)
DUTCH = set('het ende van dat niet den der een ick sy syn met voor op te is als'.split())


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


def paragraphs(t):
    """Paragraphs in early-modern Dutch, as lists of normalised words."""
    t = re.sub(r'[-¬]\s*\n\s*', '', t).replace('ſ', 's')
    for par in re.split(r'\n\s*\n', t):
        w = par.split()
        if len(w) < 12 or len(OLD_SPELLING.findall(par)) * 100 / len(w) < 6:
            continue
        ws = lm.norm(par, 'early').split()
        if ws and sum(x in DUTCH for x in ws) / len(ws) >= 0.08:
            yield ws


def unlong(w, known):
    """A word of a long-s printing with f: the best attested reading with s for some of the f, else None."""
    at = [i for i, c in enumerate(w) if c == 'f'][:4]
    cands = []
    for n in range(len(at) + 1):
        for sub in itertools.combinations(at, n):
            v = ''.join('s' if i in sub else c for i, c in enumerate(w))
            if v in known:
                cands.append(v)
    return max(cands, key=lambda v: known[v]) if cands else None


def main(argv):
    given = argv[0] if argv else None
    old = json.load(gzip.open(BASE, 'rt', encoding='utf-8'))
    texts = {work: [p for i in ids for p in paragraphs(fetch(i, given))] for work, (_, ids) in WORKS.items()}
    known = collections.Counter(old)
    for work, (long_s, _) in WORKS.items():
        if not long_s:
            known.update(w for p in texts[work] for w in p)
    known = collections.Counter({w: n for w, n in known.items() if n >= 3})
    for work, (long_s, _) in WORKS.items():
        if long_s:
            memo = {}
            def fix(w):
                if 'f' not in w:
                    return w
                if w not in memo:
                    memo[w] = unlong(w, known)
                return memo[w]
            texts[work] = [[v for v in (fix(w) for w in p) if v] for p in texts[work]]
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
    print('wrote', OUT, sum(new.values()), 'words; lexicon nl', len(old), '->', len(keep))


if __name__ == '__main__':
    main(sys.argv[1:])
