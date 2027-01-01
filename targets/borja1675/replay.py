"""Adapter for docs/_replay.py: key.tsv on the seven transcriptions, compared with the Spanish readings."""
import importlib.util, pathlib, re
H = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('borja_decode', H / 'decode.py')
D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
DIVIDED = False
POLYPHONY = {}
SKIP = {'[N.ro_S.or_g.e_a_VE]', '[Muy_bien]', '[A_Leganes]', '[y_a_Franquar(?)_se]', '[de_campo_General]', '[///_▽_O]', '[de_lo_que_ayer_hice_en_su_servicio]'}   # clear words at the edge of a passage in clear
MIXED = {'1675-08-28', '1675-09-11'}   # clear and cipher change inside sentences: the clear words are left out on both sides
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription/', 'reading': 'reading/'}


def mechanical():
    out = []
    for doc in D.DOCS:
        words = []
        for _, row in D.lines(doc):
            cipher = any(not isinstance(x, str) for x in row)
            for x in row:
                if isinstance(x, str):
                    if doc in MIXED: continue
                    if not cipher or '...' in x or '…' in x or x in SKIP: continue      # a passage in clear: left out on both sides
                    words += [[(None, w)] for w in x.strip('[]').split('_') if w]
                    continue
                units = []
                for t in x:
                    s, mark, taken = D.sign(t)
                    if mark == '+' or '/' in t: continue
                    v = taken if mark == ':' else '#' * len(D.KEY[taken][0]) if mark == '~' and taken in D.KEY else None if mark in ('~', '…') else D.value(s)
                    if v is None and s in D.KEY: v = '#' * len(D.KEY[s][0].replace(' ', ''))   # value from the sense only
                    if v != '': units.append((s, v))
                if units: words.append(units)
        out.append((doc, words))
    return out


def reading():
    R = {}
    for doc in D.DOCS:
        t = (H / 'reading' / (doc + '.md')).read_text(encoding='utf-8').split('<!-- texto -->')[1].split('<!-- /texto -->')[0]
        out, clear = [], False
        for k in re.split(r'(\*\[[^\]]*\]\*)', t):
            if k.startswith('*['):
                n = k.lower()
                if doc in MIXED: clear = 'cifra' not in n; continue
                clear = 'claro' in n or 'acaba' in n or 'osdata' in n if 'tachado' not in n else clear
            elif not clear or doc not in MIXED and len(k.split()) <= 6: out.append(k)   # short clear words stay and anchor the alignment
        R[doc] = ' '.join(out).replace('[el] Duque', 'Duque')   # article supplied before the word sign 147
    return R
