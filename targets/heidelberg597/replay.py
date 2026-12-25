"""Adapter for docs/_replay.py: the set D values of texts/key.md applied to the connected cipher passages of
ff. 46r-58r in recipe_signs.txt (as adopted by mk_texts.py), against the bold words of texts/cpg597_decryption.md."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
DIVIDED = True
POLYPHONY = {'T2': ['c', 'cz'], 'BB': ['ch']}
SOURCES = {'key': 'texts/key.md', 'transcription': 'recipe_signs.txt', 'reading': 'texts/cpg597_decryption.md'}
# passage heading in the reading -> transcription lines, in order
P = {'f. 46v-47r': ['46v.b9', '46v.b10', '46v.b11', '46v.b12', '47r.1'],
     'f. 56r': ['56r.b1', '56r.b2'], 'f. 56v': ['56v.b17'],
     'f. 57r': ['57r.b19', '57r.b18', '57r.b17', '57r.b16', '57r.b15', '57r.b14', '57r.b13', '57r.b12', '57r.b11', '57r.b10', '57r.b9', '57r.b8', '57r.b7'],
     'f. 57v': ['57v.4', '57v.5', '57v.6', '57v.7', '57v.8', '57v.9', '57v.10', '57v.11', '57v.12', '57v.b6', '57v.b5', '57v.b4', '57v.b3', '57v.b2'],
     'f. 58r': ['58r.1', '58r.2', '58r.3', '58r.4', '58r.5', '58r.6', '58r.7']}


def mechanical():
    cwd = os.getcwd(); os.chdir(HERE)
    try:
        from compare_readers import load1, V
        rows = {r: ws for f in load1('recipe_signs.txt').values() for r, ws in f}
        src = open('mk_texts.py', encoding='utf8').read()
        ns = {}; exec(src[src.index('CORR='):src.index('# words whose')], ns)
    finally:
        os.chdir(cwd)
    out = []
    for lab, refs in P.items():
        ws = []
        for r in refs:
            for w in ([x.split() for x in ns['CORR'][r]] if r in ns['CORR'] else rows[r]):
                ws.append([(t, V[t]) for t in w])
        out.append((lab, ws))
    return out


def reading():
    t = open(os.path.join(HERE, 'texts/cpg597_decryption.md'), encoding='utf8').read()
    out = {}
    for lab in P:
        m = re.search(r'^## ' + re.escape(lab) + r'[^\n]*\n(.*?)(?=^## |\Z)', t, re.S | re.M)
        body = m.group(1)
        out[lab] = ' '.join(re.findall(r'\*\*(.+?)\*\*', body))
    return out
