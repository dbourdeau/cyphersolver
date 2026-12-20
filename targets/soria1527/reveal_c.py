"""Decode the last four cipher lines of C (f. 33r, R9487_cipher_signs.txt lines 2-5 of the f. 33r block) with key B
and write docs/reveal/soria1527.json.

The key is ../soria1523/keyB.md (letters and code groups) plus the values of this letter in keyB_R9487.md, copied
into KEY below. A sign with several values (4 = m or i, r = o or u, 7 = e or z, E = e or g, ꝗ = v or i) takes the value
the reading has at that point when that value is one of the sign's values in the key; otherwise the token is marked
'unc'. A code group with no value is 'unk'. The reading is the check: EXPECT is the passage as R9487_reading.md gives
it, letters only, with '?' for its holes.

    python targets/soria1527/reveal_c.py          (writes docs/reveal/soria1527.json, prints the comparison)
"""
import json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# Letters: keyB.md consolidated table and the R9487 observations (keyB_R9487.md).
LETTERS = {
    '∞': ['a'], 'm+': ['a'], 'h': ['c'], '9': ['d'], 'g': ['d'], '7': ['e', 'z'], '8': ['e'], 'E': ['e', 'g'],
    'z': ['h'], 'q': ['i'], '4': ['m', 'i'], 'ꝗ': ['v', 'i'], '2': ['m'], 'y': ['n'], 'r': ['o', 'u'], 'n+': ['p'],
    'c': ['r'], 'ƀ': ['s'], '∂': ['s'], 'L': ['t'], 'τ': ['v'], '+o': ['y'],
}
# Code groups: keyB.md and keyB_R9487.md.
CODES = {
    'zog': 'de', 'yed': 'en', 'pu': 'se', 'zof': 'con', 'par': 'vmagestad', 'xab': 'francia', 'zed': 'bien',
    'sub': 'que', 'pil': 'vi', 'yic': 'do', 'yoc': 'el', 'yal': 'exercito', 'si': 'por', 'tef': 'no', 'saf': 'recebi',
    'zio': 'da', 'xoc': 'gente', 'ꝑi': 'sabe', 'pef': 'todo',
}
OPEN = {'tal', 'sab', '+ud'}
CLOSERS = {'ƀƀ', 'o', 'gio'}

# The passage as R9487_reading.md gives it (C, from 'de sacatamiento' to 'vientos'), letters only, word by word;
# '?' stands for a hole of the reading ([tal], [?puede], [+ud]).
EXPECT = ("de sacatamiento en ? r se a ser contra vmagestad y hazer matrimonio con francia y bien se ? creer que "
          "vi ? en do el exercito seran con vmagestad por no recebi r da n y o que son gente s que sabe n navegar con "
          "todo s vi en t o s")


def lines():
    out, block = [], False
    for l in (HERE / 'R9487_cipher_signs.txt').read_text(encoding='utf8').split('\n'):
        if l.startswith('# f. 33r (P3 right), section C'):
            block = True; continue
        if block:
            if l.startswith('#'): break
            if l.strip(): out.append(l.split('#')[0].split())
    return out[1:5]          # lines 2-5 of the C block


def main():
    want = list(EXPECT.replace(' ', ''))
    pos, toks, report = 0, [], []
    for li, line in enumerate(lines()):
        for t in line:
            if t in CLOSERS or pos >= len(want):   # the closer after the last word
                toks.append({'g': t, 'p': '·', 'cls': 'null'}); continue
            if t in OPEN:
                toks.append({'g': t, 'p': '?', 'cls': 'unk'})
                if pos < len(want) and want[pos] == '?': pos += 1
                continue
            if t in CODES:
                v = CODES[t]
                ok = ''.join(want[pos:pos + len(v)]) == v
                toks.append({'g': t, 'p': v if t != 'par' else 'V. Magestad', 'cls': 'code' if ok else 'unc'})
                if not ok: report.append(f'code {t}={v} where the reading has {"".join(want[pos:pos + len(v)])}')
                pos += len(v); continue
            vals = LETTERS.get(t)
            if not vals:
                toks.append({'g': t, 'p': '?', 'cls': 'unk'}); report.append(f'sign {t} not in the key'); pos += 1; continue
            exp = want[pos] if pos < len(want) else ''
            if exp in vals:
                toks.append({'g': t, 'p': exp, 'cls': ''})
            else:
                toks.append({'g': t, 'p': vals[0], 'cls': 'unc'}); report.append(f'sign {t}={vals} where the reading has {exp}')
            pos += 1
    data = {
        'slug': 'soria1527', 'anchor': 'the-reading',
        'title': 'The end of C, sign by sign',
        'caption': ("The last four cipher lines of section C (f. 33r), from R9487_cipher_signs.txt through key B "
                    "(targets/soria1523/keyB.md) and the code values of this letter (keyB_R9487.md): from 'desacatamiento' "
                    "to 'navegar con todos vientos'. Where a sign has two values in the key (4 m or i, r o or u, 7 e or z, "
                    "E e or g, ꝗ v or i) the one the reading uses is shown. Open groups: tal, sab, +ud."),
        'unit': 'sign',
        'key_note': ("Soria's key B: homophonic letters (two or three signs for a, d, e, s and t) and three-letter code "
                     "groups in alphabetical blocks by their first letter (z A-De, y Di-Es, x F-L, t M-Pa, s Pa-R, p Se-Y)."),
        'tokens': toks,
    }
    out = ROOT / 'docs' / 'reveal' / 'soria1527.json'
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    n = sum(1 for t in toks if t['cls'] != 'null')
    print(f'{n} tokens, {sum(1 for t in toks if t["cls"] == "unc")} unc, {sum(1 for t in toks if t["cls"] == "unk")} unk; '
          f'consumed {pos} of {len(want)} letters')
    for r in report: print(' ', r)


if __name__ == '__main__':
    main()
