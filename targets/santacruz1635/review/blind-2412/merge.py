"""Blind re-reading of D.156 and D.164 (24 December 2026): merge the two blind copies with the two earlier passes.

usage: python merge.py   (run from any folder)

Reads copy_a.txt and copy_b.txt (shape labels, see README.md) and ../../dudout/d156_d164/*_transcription_pass1/2.txt.
Writes changes.tsv here, and ../../d156_d164/<P>_transcription_reread.txt and <P>_decryption_reread.txt.
Rule: both copies give the same shape -> that shape is kept, even against the passes; they differ and one of them gives
a pass's sign -> that sign stays; they differ and neither does -> pass 1's sign with '?'. A hook and a vowel stay one
sign (Ze = be) unless both copies write them apart (Z e = n i). Values: d156_d164/tools/decode.py and the 1635 sheet,
unchanged.
"""
import difflib, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, '..', '..')
sys.path.insert(0, os.path.join(R, 'd156_d164', 'tools'))
sys.dont_write_bytecode = True
import decode

# shape label -> key1635 label
KEY = {'HK': 'Z', 'q': 'q_i', 'q/': 'gbar', 'rx': 'nbar', 'E(': 'Fcurve', 'O/': 'D', 'S-': 'Uhook', 'f': 'fdot',
       'w': 'm', 'm': 'mb', 'C': 'o', 'D^': 'Delta', 'I': 'Ibar', 'T': 'Tedge', '&': '&edge', 'p/': 'p'}


def copy(name):
    d = {}
    for l in open(os.path.join(H, name), encoding='utf-8'):
        if '\t' in l and not l.startswith('#'):
            k, t = l.rstrip('\n').split('\t')
            d[k] = t.split()
    return d


def passes(P, n):
    d = {}
    for l in open(os.path.join(R, 'dudout', 'd156_d164', f'{P}_transcription_pass{n}.txt'), encoding='utf-8'):
        if l.startswith('#') or '\t' not in l:
            continue
        k, t = l.rstrip('\n').split('\t', 1)
        k = '.'.join(str(int(x)) for x in k.split('.'))
        d[k] = re.sub(r'(CLEAR|CLAIR|GLOSE)\{[^}]*\}', ' ', t).split()
    return d


def shape(t, P, n):
    """a pass label as a shape label"""
    t = t.replace('?', '').replace('^caret', '/\\')
    b, *m = t.split('^')
    if t.endswith('^'):
        b, m = b + '/\\', m[:-1]
    x = {'R': 'HK', 'Z': 'HK', 'P': 'rx' if P == 'D156' else 'p', 'Obar': 'O/', 'O': 'O/', 'Dbar': 'O/', 'D': 'O/',
         'Sbar': 'S-', 'fdot': 'S-', '§': 'S-', 'Uhook': 'S-', 'E': 'E(', 'gbar': 'q/', 'mi': 'ni'}
    if P == 'D156' and n == 1:
        x.update({'m': 'w', 'm2': 'm'})
    b = x.get(b, b)
    if b.endswith('v') and b[:-1].isdigit():
        b = b[:-1] + '\\/'
    m = ['~' if y in ('dup', 'w') or (y == '8' and P == 'D164') else y for y in m]
    return b + '_' if m == ['_'] else b + ''.join('^' + y for y in m)


def split(t, P):
    """a copy label; a letter written inside the hook becomes a second token marked +"""
    t = t.replace('?', '')
    if P == 'D164':
        t = t.replace('^8', '^~')
    return ['HK', t[2] + '+' + t[3:]] if re.match('HK[aeiou]', t) else [t or '?']


def align(ref, x):
    r, extra = [''] * len(ref), {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, x, autojunk=False).get_opcodes():
        if op == 'insert':
            extra[i1] = x[j1:j2]
        elif op == 'equal' or i2 - i1 == j2 - j1:
            r[i1:i2] = x[j1:j2]
        else:
            r[i1] = ' '.join(x[j1:j2])
    return r, extra


def key(t):
    """shape label -> key1635 label"""
    d = t.endswith('?')
    t = t.rstrip('?')
    b, *m = t.split('^') if t != 'D^' else (t,)
    s = ''
    for a, z in (('/\\', '^'), ('\\/', 'v'), ('<', '<'), ('%', '%'), (':', ':')):
        if b.endswith(a):
            b, s = b[:-len(a)], z
    if b == 'y_':
        b = 'Yunder'  # C.53 D.1 fol. 90 has only uppercase underlined Aunder..Zunder
    elif b.endswith('_'):
        b = b[:-1] + 'under'
    elif b.startswith('HK') and len(b) == 3:
        b = 'Z' + b[2]
    b = KEY.get(b, b)
    return b + ''.join('^' + ('dup' if x == '~' else x) for x in m) + s + ('?' if d else '')


def main():
    A, B = copy('copy_a.txt'), copy('copy_b.txt')
    ch = ['letter\tline\tsign\tpass1\tpass2\tcopy_a\tcopy_b\tkept']
    for P in ('D156', 'D164'):
        p1, p2 = passes(P, 1), passes(P, 2)
        TR, DE = [], []
        for k, v in p1.items():
            if not v:
                continue
            a1 = [shape(t, P, 1) for t in v]
            a2, _ = align(a1, [shape(t, P, 2) for t in p2[k]])
            ra, ea = align(a1, [y for t in A[k] for y in split(t, P)])
            rb, eb = align(a1, [y for t in B[k] for y in split(t, P)])
            kept = []
            for i, t in enumerate(a1):
                if i in ea and ea[i] == eb.get(i):
                    if ea[i] != ['?']:
                        kept += ea[i]
                        ch.append(f"{P}\t{k}\tbefore {i+1}\t\t\t{' '.join(ea[i])}\t{' '.join(eb[i])}\t{' '.join(ea[i])}")
                va, vb, q2 = ra[i], rb[i], a2[i]
                hv = i and a1[i - 1] == 'HK' and re.match(r'[aeiou](\^|$)', t)
                if hv:  # the passes write the hook and its vowel the same way, joined or apart
                    t0 = t[0] + '+' + t[1:]
                    q0 = q2[0] + '+' + q2[1:] if q2 else ''
                else:
                    t0, q0 = t, q2
                    if P == 'D156' and t == 'w' and q2 == 'm':  # pass 2 writes m for both shapes
                        q0 = 'w'
                if va == vb:
                    keep = va
                elif t0 in (va, vb):
                    keep = t0
                elif q0 in (va, vb) and q0:
                    keep = q0
                elif '+' in va + vb and va.replace('+', '') == vb.replace('+', ''):
                    keep = t0
                else:
                    keep = t0 + '?'
                if keep:
                    kept += keep.split()
                if keep != t0 or va != vb or t0 != q0:
                    ch.append('\t'.join([P, k, str(i + 1), t, q2, va, vb, keep or '(none)']))
            out = []
            for t in kept:
                if '+' in t and out and out[-1] == 'HK':
                    out[-1] = 'HK' + t.replace('+', '')
                else:
                    out.append(t.replace('+', ''))
            ks = [key(t) for t in out]
            TR.append(k + '\t' + ' '.join(ks))
            DE.append(k + '\t' + ' '.join(decode.tok(x, P + '_reread')[1] or '~' for x in ks))
        for name, L in (('transcription', TR), ('decryption', DE)):
            head = (f'# {P}, cipher lines only: the two passes merged with the two blind copies of 24 December 2026 '
                    f'(review/blind-2412/merge.py)' + (', key1635 labels; ? = copies and passes do not settle the sign'
                    if name == 'transcription' else '; unedited output of the 1635 sheet, conventions of tools/decode.py'))
            open(os.path.join(R, 'd156_d164', f'{P}_{name}_reread.txt'), 'w', encoding='utf-8').write(
                head + '\n' + '\n'.join(L) + '\n')
    open(os.path.join(H, 'changes.tsv'), 'w', encoding='utf-8').write('\n'.join(ch) + '\n')


if __name__ == '__main__':
    main()
