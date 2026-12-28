"""Table of the marked words (marked.tsv): for every word in [ ] in reading.md, the key's output under it, the word of the
1920 copy at that place (plain1920.txt) and its PDF page.

The key's output per word comes from the alignment docs/_replay.py makes (letters of the key's output that the reading
passes over go to the bracketed word beside them). The 1920 word comes from a word alignment of the reading with the
copy; the few places where that alignment cannot pair single words are set by hand in HAND, each checked on the page.
A marked word is counted as given by 1920 when the copy has the same word (spelling slips of the copy aside) or, for
PUNTO, a full stop at that place; otherwise it is a hole of the reading.

    python mkmarked.py          writes marked.tsv and prints the counts
"""
import os, re, sys, unicodedata, difflib, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'docs'))
import _replay as RP
spec = importlib.util.spec_from_file_location('pesqueira_replay', os.path.join(HERE, 'replay.py'))
AD = importlib.util.module_from_spec(spec); sys.path.insert(0, HERE); spec.loader.exec_module(AD)

# (message, word number in reading.md counted from 0): (1920 word, note); checked on the page images
HAND = {
    ('A', 64): ('JOSEph', 'typed JOSE, "ph S. Davis, South" added by hand; p. 20 has Joseph'),
    ('B', 31): ('DETERMINARLO', 'p. 36 leaves out "al determinarlo. Punto."; given by the key sheet p. 32 and the sender\'s text p. 31', '2_3 p. 32'),
    ('B', 32): ('PUNTO', 'p. 36 leaves it out; given by the key sheet p. 32', '2_3 p. 32'),
    ('D', 68): ('none', 'copy "las condiciones de los ferrocarriles", no word here', '3_3 p. 7'),
    ('D', 90): ('DESCONFIANZA', 'copy "motivo de desconfianza"; cipher DONFIANZA = confianza'),
    ('D', 120): ('REANUDAR', 'copy "a reanudar deuda exterior"; cipher REAUUSTE = reajuste'),
    ('E', 112): ('.', 'full stop for PUNTO (this copy writes no PUNTO)'),
    ('F', 7): ('QUIEN', 'copy "Parker quien a pesar"; cipher PARKED QU A PESAR'),
    ('I', 14): ('Es', 'copy "afectuosas. Es que yo pensé"; cipher SSNO QUE = sino que'),
    ('I', 87): ('ranudar', 'copy "deseaba ranudar relaciones"; cipher RNANUDARANSE = reanudáranse'),
    ('I', 137): ('Nota', 'copy "dela Nota"; cipher NARTA = carta'),
    ('I', 155): ('none', 'the copy skips "apropiado ese documento quedará de parte del gobierno"'),
    ('I', 157): ('none', 'skipped by the copy (see apropiado)'),
    ('I', 162): ('none', 'skipped by the copy (see apropiado)'),
    ('J', 16): ('.', 'full stop for PUNTO'),
    ('J', 231): ('resuelva', 'copy "que se resuelva {a struck} este"; cipher REFIERN = refiera'),
    ('J', 374): ('connacionales', 'copy "derechos connacionales"; cipher HUS NACIONALES = sus nacionales', '3_3 p. 49'),
    ('J', 383): ('.', 'full stop for PUNTO', '3_3 p. 49'),
    ('J', 401): ('lo que', 'copy "anuncia que lo que dijo Harding"; cipher LOBGE = Lodge', '3_3 p. 49'),
}
# the copy's own spelling slips: the word is given, misspelt
SLIPS = {('F', 49): 'copy spells ACCARREANDOSE', ('I', 129): 'copy spells virtulamente'}


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z').replace('v', 'u').replace('j', 'i')


def copies():
    """plain1920.txt -> {section: [(word, page)]}"""
    P, k = {}, None
    for line in open(os.path.join(HERE, 'plain1920.txt'), encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('#') or not line.strip():
            continue
        if line.startswith('@'):
            k = line[1:].split()[0]; m = re.match(r'@\S+ (\d_3) pp?\. (\d+)', line)
            vol, pg = m.group(1), m.group(2); P[k] = []
            continue
        t = re.sub(r'\{([^{}:]*): by hand\}', lambda m: ' '.join('+' + w for w in m.group(1).split()), line)
        t = re.sub(r'\{[^{}]*\}', ' ', t)
        toks = t.split(); i = 0
        while i < len(toks):
            w = toks[i]
            if w == '<p.':
                pg = toks[i + 1].rstrip('>'); i += 2; continue
            if w.endswith('-') and i + 1 < len(toks) and toks[i + 1] == '<p.':      # word broken across the page
                pg = toks[i + 2].rstrip('>'); w = w[:-1] + toks[i + 3]; i += 4
            else:
                i += 1
            P[k].append((w.lstrip('+'), f'{vol} p. {pg}'))
    return P


def key_output():
    """-> {(message, word number): key output under the word}, from docs/_replay.py's alignment."""
    R = AD.reading(); out = {}
    for label, words in AD.mechanical():
        mech, cu, units = RP.build_mech(words)
        read, marked, widx, rwords = RP.parse_reading(R[label])
        pairs = RP.align(mech, read, [1.0 if units[u]['unit'] is not None else 3.0 for u in cu])
        m2r = {mi: ri for mi, ri in pairs if mi is not None}
        owner = [widx[m2r[mi]] if m2r.get(mi) is not None else None for mi in range(len(mech))]
        i = 0
        while i < len(mech):
            if owner[i] is None:
                j = i
                while j < len(mech) and owner[j] is None:
                    j += 1
                p = owner[i - 1] if i else None; n = owner[j] if j < len(mech) else None
                o = p if p is not None and '[' in rwords[p] else (n if n is not None and '[' in rwords[n] else None)
                owner[i:j] = [o] * (j - i); i = j
            else:
                i += 1
        for wi, w in enumerate(rwords):
            if '[' in w:
                out[(label, wi)] = ''.join(units[cu[k]]['unit'] for k in range(len(mech)) if owner[k] == wi)
    return out


def main():
    P = copies(); K = key_output(); rows = []
    R = {}; k = None
    for line in open(os.path.join(HERE, 'reading.md'), encoding='utf-8'):
        if line.startswith('## '):
            k = line[3:].split()[0]; R[k] = []
        elif k and line.strip():
            R[k] += line.split()
    for k, rw in R.items():
        pw = P.get(k, []); rf = [fold(w) for w in rw]; pf = [fold(w) for w, _ in pw]
        got = {}
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, rf, pf, autojunk=False).get_opcodes():
            for i in range(a1, a2):
                if op == 'equal' or (op == 'replace' and a2 - a1 == b2 - b1):
                    got[i] = pw[b1 + i - a1]
        for i, w in enumerate(rw):
            if '[' not in w:
                continue
            word = re.sub(r'[\[\]]', '', w).strip('.,;:')
            if (k, i) in HAND:
                c, note, *pg = HAND[(k, i)]
                page = pg[0] if pg else (got[i][1] if i in got else next((p for _, p in pw), ''))   # none: the page that lacks it
            elif i in got:
                c, page = got[i][0].strip('.,;:?'), got[i][1]; note = SLIPS.get((k, i), '')
            else:
                c, page, note = 'none', '', ''
            given = c != 'none' and (fold(c) == fold(word) or c == '.' or (k, i) in SLIPS)
            rows.append((k, K[(k, i)], word, c, page, 'given' if given else 'hole', note))
    with open(os.path.join(HERE, 'marked.tsv'), 'w', encoding='utf-8') as f:
        f.write('# The marked words of reading.md: telegram, output of the key (decode.py; ? and . have no letter), word of the '
                'reading, word of the 1920 copy at that place (plain1920.txt; "." = a full stop for PUNTO, none = not in the copy), '
                'PDF page, class (given = the copy has the word; hole = mended from the cipher alone), note. Written by mkmarked.py.\n')
        f.write('telegram\tkey_output\treading\tcopy_1920\tpage\tclass\tnote\n')
        for r in rows:
            f.write('\t'.join(r) + '\n')
    holes = [r for r in rows if r[5] == 'hole']
    print(f'marked {len(rows)}; given by the 1920 copies {len(rows) - len(holes)} '
          f'(of them a full stop for PUNTO: {sum(r[3] == "." for r in rows)}); holes {len(holes)}')
    for r in holes:
        print('  hole', r[0], r[2], r[1], '| 1920:', r[3])


if __name__ == '__main__':
    main()
