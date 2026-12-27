"""Check spengler_words.tsv against the transcription, the key and the reading, and print the count.

    python targets/spengler1781/count.py --check

A word is counted only when the key gives it sign by sign and no other value of a two-valued sign gives another Dutch word
(met/net, maakt/naakt): those are gap-ambiguous. A word broken over two lines is one word. The clerk's glossed lines
(391R G1-G7) are kept apart and are not in the headline count.
"""
import collections, csv, itertools, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as D  # noqa: E402


def units():
    """Cipher words of the transcription, joined over line ends: (first line, signs)."""
    out, cur = [], None
    for ref, toks in D.lines():
        for t in toks:
            if not D.is_cipher(t): continue
            if cur: cur[1] += t.rstrip('~')
            else: cur = [ref, t.rstrip('~')]
            if not t.endswith('~'): out.append(tuple(cur)); cur = None
    assert cur is None
    return out


def readings():
    """The words of the reading that stand for cipher words, joined over line ends."""
    out, cur = [], ''
    for l in open(os.path.join(HERE, 'spengler_reading.md'), encoding='utf-8'):
        if l.startswith('#') or ' | ' not in l: continue
        for t in re.findall(r'«[^»]*»|\S+', l.rstrip('\n').split(' | ', 1)[1]):
            if t.startswith('«') or t == '[struck]' or not any(c.isalpha() or c in '.?' for c in t.strip('.,;:&')): continue
            t = t.rstrip(',;:.') if not t.endswith(']') else t
            cur += t.rstrip('~')
            if not t.endswith('~'): out.append(cur); cur = ''
    return out


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, 'spengler_words.tsv'), encoding='utf-8'), delimiter='\t'))
    us, rs, bad = units(), readings(), 0
    if len(us) != len(rows) or len(rs) != len(rows): print('LENGTH', len(us), len(rows), len(rs)); bad += 1
    n = collections.Counter()
    for (ref, s), r, w in zip(us, rs, rows):
        ok = ref == w['ref'] and s == w['signs'] and D.decode_word(s) == w['key_output'] and r.replace('][', '') == w['reading']
        forms = {''.join(c) for c in itertools.product(*map(D.values, D.signs(s)))}
        norm = lambda x: x.replace('u', 'v')
        if w['status'] == 'read': ok = ok and norm(w['reading']) in {norm(f) for f in forms}
        if w['status'] == 'gap-ambiguous':
            ok = ok and all(norm(x) in {norm(f) for f in forms} for x in w['reading'][2:-1].split('/'))
        if not ok: print('MISMATCH', ref, s, r, dict(w)); bad += 1
        part = 'glossed' if ' G' in ref else 'unglossed'
        n[part, 'words'] += 1; n[part, w['status']] += 1
    for part in ('unglossed', 'glossed'):
        t, r = n[part, 'words'], n[part, 'read']
        print(f"{part}: {r} of {t} words read ({r / t:.3f}); two words possible {n[part, 'gap-ambiguous']}; other holes {n[part, 'gap']}")
    print('check:', 'FAIL' if bad else 'pass')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
