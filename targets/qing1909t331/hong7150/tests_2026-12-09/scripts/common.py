"""Shared loaders for the qing_hong_rebase tests (9 Dec 2026). Paths are relative to the folder given as IN
(default: ../inputs next to this script), so the scripts run from a copy of the package alone."""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.environ.get('HONG_IN', os.path.join(HERE, '..', 'inputs'))

# Variant characters that write the same word (declared before any test ran): 煙/烟 (smoke, opium), 非/啡 (the
# second syllable of 嗎啡 morphine is written 非 in 7150's 殊非公理 and 啡 in the upstream key).
VARIANTS = {frozenset('煙烟'), frozenset('非啡')}


def same_word(a, b):
    return a == b or frozenset((a, b)) in VARIANTS


def p(name):
    return os.path.join(IN, name)


def load_h1():
    """Frozen H1 (code -> character), 218 entries; columns char, code, grade, occurrences, collision."""
    K = {}
    for line in open(p('H1_hong_key.tsv'), encoding='utf8'):
        if line.startswith('#') or line.startswith('char\t'):
            continue
        f = line.rstrip('\n').split('\t')
        K[f[1]] = f[0]
    return K


def load_key222():
    """key.tsv of the qinghong1909 package: H1 plus 4 H1r codes (code -> (char, layer, evidence))."""
    K = {}
    for line in open(p('key_qinghong1909.tsv'), encoding='utf8'):
        if line.startswith('#') or line.startswith('code\t'):
            continue
        f = line.rstrip('\n').split('\t')
        K[f[0]] = (f[1], f[2], f[3] if len(f) > 3 else '')
    return K


def load_upstream_key():
    """Upstream targets/qing1909t331/key.tsv: code -> (reading, grade C/P/U)."""
    return {r['code']: (r['reading'], r['grade'])
            for r in csv.DictReader(open(p('upstream_key.tsv'), encoding='utf8'), delimiter='\t')}


def upstream_body():
    """The 118 body groups of upstream transcription.txt (the first 9 groups are address and marker)."""
    lines = [l for l in open(p('upstream_transcription.txt'), encoding='utf8') if not l.startswith('#')]
    return re.findall(r'\b\d{4}\b', ''.join(lines))[9:]


def settled_body(cat):
    """Our settled transcription of a Hong telegram: list of (code or '' if unsettled, row) after the 3163 marker."""
    rows = list(csv.DictReader(open(p(f'settled_{cat}.tsv'), encoding='utf8'), delimiter='\t'))
    seq = [(r['settled'] if r['status'] in ('agree', 'compatible', 'settled_A') else '', r) for r in rows]
    start = next(i for i, (v, r) in enumerate(seq) if v == '3163') + 1
    return seq[start:]


def ref_bigrams():
    """Bigrams of the reference set frozen for the H1 held-out test (frozen/PREREG_H1.md)."""
    ref = ''
    for f in ['sheng7150_printed.txt', 'T267_clear.txt', 'item8_taotai_clear.txt', 'ref_item121_clear.txt']:
        ref += '|' + ''.join(l.strip() for l in open(p(f), encoding='utf8') if not l.startswith('#'))
    return set(ref[i:i + 2] for i in range(len(ref) - 1))


def radicals():
    """Unihan kRSUnicode, first value: char -> (radical number, residual strokes)."""
    RS = {}
    for line in open(p('unihan_kRSUnicode.txt'), encoding='utf8'):
        cp, _, v = line.rstrip('\n').split('\t')
        r, s = v.split()[0].split('.')
        RS[chr(int(cp[2:], 16))] = (int(r.rstrip("'")), int(s))
    return RS
