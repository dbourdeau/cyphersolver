#!/usr/bin/env python3
"""Decode the Icelandic scribal cipher notes from the frozen transcription (transcription.tsv) with named tables.

Tables:
  RUNES   standard later Icelandic rune row (keys/runes_standard.md; Jón Ólafsson's Runologia type)
  GREEK   ordinary Greek letter values (Ι=i/j, ω=ó, ο=o, ν=n, σ=s), as used by Icelandic scribes (cf. Lbs 319 8vo)
  YRALETR Lbs 4858 8vo f. 15v reciprocal table (keys/yraletr_lbs4858_15v.tsv; read 27 Dec 2026 from the handrit.is image, viewer image 29)
  NUM     number alphabet a=1 without j (a b c d e f g h i k l m n o p q r s t u v x y z = 1..24); variants tested in --variants
  L2121   the Lbs 2121 rune row: standard values, shape analogies and recovered values, each labelled by source (see L2121 below)
Source row under each Lbs 2121 line: s=standard rune, a=shape analogy (both leaves), r=recovered (both leaves), 1=recovered in one passage only, c=crib only.
Run from the target folder: python3 scripts/decode.py [--variants]   (counts: python3 scripts/recount.py)
"""
import sys, re, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the target folder
ROOT = os.path.dirname(os.path.dirname(HERE))

RUNES = {'ᚠ':'f','ᚢ':'u','ᚦ':'þ','ᚧ':'ð','ᚮ':'o','ᚬ':'o','ᚯ':'ö','ᚱ':'r','ᚴ':'k','ᚵ':'g','ᚼ':'h','ᚽ':'h',
         'ᚾ':'n','ᚿ':'n','ᛁ':'i','ᛂ':'e','ᛅ':'a','ᛆ':'a','ᛋ':'s','ᛌ':'s','ᛐ':'t','ᛏ':'t','ᛑ':'d','ᛒ':'b',
         'ᛔ':'p','ᛘ':'m','ᛚ':'l','ᛦ':'y','ᛪ':'x','ᛎ':'z'}
GREEK = {'Ι':'j','ω':'ó','ο':'o','ν':'n','σ':'s','α':'a','ε':'e'}
_pairs = 'a x b d c e f z g t h k i l m n o þ p q r s u y æ ö'.split()
YRALETR = {}
for i in range(0, len(_pairs), 2):
    a, b = _pairs[i], _pairs[i+1]
    YRALETR[a] = b; YRALETR[b] = a
YRALETR['v'] = 'y'; YRALETR['j'] = 'l'

# Lbs 2121 sign labels -> (value, source). Sources (after the independent check, verification/README.md, 28 Dec):
#   'std'   = the value of that shape in the standard rune row (independent key)
#   'ana2'  = value by analogy of shape with a standard rune, supported by non-crib words on BOTH leaves (65r A and 115v)
#   'rec2'  = value recovered from non-crib words on BOTH leaves
#   'rec1'  = value recovered only inside one passage (strict count: not counted)
#   'crib'  = value fixed only by the record's name in the same passage (not counted)
L2121 = {
 'STAFF':('i','std'), 'ᛁ':('i','std'), 'STAFF_BAR2L':('o','std'),                       # ᛁ, ᚮ
 'LAMBDA':('n','std'), 'T':('t','std'), 'R':('r','std'), 'B':('b','std'),
 'PSI':('m','std'), 'FEOH':('f','std'), 'STAR6':('h','std'), 'K':('k','std'),
 'STAFF_BAR1L':('ó','ana2'), 'RING_MID':('e','ana2'), 'RING_LOW':('e','ana2'),          # one-bar ᚮ; ring for the dot of ᛂ
 'SEVEN_BAR':('ð','ana2'), 'THORN_M':('þ','ana2'),                                       # dotted t; mirrored thorn
 'SEVEN':('ð','rec2'), 'PI_A':('a','rec2'), 'ARCH_FOOT':('u','rec2'),
 'LAMBDA_M':('n','rec1'), 'RING_FOOT':('s','rec1'), 'P_DOT':('g','rec1'), 'L_FOOT':('l','rec1'),
 'DIAMOND_FOOT':('s','crib'),
 'P':('f','std'),            # 65r A 11: blind copy gives the same label as FEOH (ᚠ); P/ᚠ allowed, both f
 'PSI?':('m','std'),         # small raised Ψ (or an insertion mark: image-doubtful)
}
SRC = {'std':'s','ana2':'a','rec2':'r','rec1':'1','crib':'c'}

def load():
    rows = []
    for line in open(os.path.join(HERE, 'transcription.tsv'), encoding='utf-8'):
        if line.startswith('#') or line.startswith('note\t'):
            continue
        f = line.rstrip('\n').split('\t')
        while len(f) < 7: f.append('')
        rows.append(dict(zip(['note','wit','line','pos','sign','alt','comment'], f)))
    return rows

def num_alpha(with_j=False, alphabet=None):
    al = alphabet or ('abcdefghijklmnopqrstuvxyz' if with_j else 'abcdefghiklmnopqrstuvxyz')
    return {str(i+1): c for i, c in enumerate(al)}

def decode_js61(text, table):
    out = []
    for tok in text.split():
        t = tok.rstrip('.,=')
        parts = re.findall(r'\d+̄?|[^\d.]+', t)
        w = ''
        for p in parts:
            if p[0].isdigit():
                n = p.replace('\u0304', '')
                c = table.get(n, '?')
                w += (c + c) if p.endswith('\u0304') and n == '13' else c   # 13̄ = nn
            else:
                w += p.lower()
        out.append(w + ('=' if tok.endswith('=') else ''))
    return ' '.join(out).replace('= ', '')

def main():
    rows = load()
    print('== Lbs 526 8vo 137v, table RUNES (RING_FOOT: no value in the table; Lbs 2121 115v uses it for s)')
    s = ''
    for r in rows:
        if r['note'] == 'LBS526':
            s += RUNES.get(r['sign'], {'RING_FOOT':'[s]'}.get(r['sign'], '?'))
    print('  ', s[:3], s[3:11], s[11:])

    for wit in ('2v', '4v'):
        print('== ÍB 25 8vo', wit, ': groups 1 and 3 GREEK, group 2 RUNES')
        g = {}
        for r in rows:
            if r['note'] == 'IB25' and r['wit'] == wit:
                tab = RUNES if r['line'] == '2' else GREEK
                g.setdefault(r['line'], '')
                g[r['line']] += tab.get(r['sign'], '?')
        print('   ritaði', g['1'], g['2'], g['3'])

    print('== JS 61 4to 42r, table NUM (a=1, no j), letters in clear')
    js = [r['sign'] for r in rows if r['note'] == 'JS61' and r['wit'] == '42r']
    tab = num_alpha(False)
    print('  ', decode_js61(' '.join(js[:3]).replace('— 2.D.18.', ''), tab))
    for r in rows:
        if r['note'] == 'JS61' and r['wit'] != '42r':
            print('   signature', {'39v': 'image 79', '42v': 'image 85', '58v': 'image 117'}.get(r['wit'], r['wit']), r['sign'], '->', ''.join(tab.get(x, '') for x in re.findall(r'\d+', r['sign'].replace('1+1', '2'))))

    for line in ('A', 'B'):
        print('== Lbs 2121 4to 65r line', line, '(A: L2121 alphabet; B: YRALETR)')
        out, src = '', ''
        for r in rows:
            if r['note'] == 'L2121' and r['wit'] == '65r' and r['line'] == line and r['pos'] not in ('*', '18' if line == 'A' else ''):
                if line == 'A':
                    v, so = L2121.get(r['sign'], ('?', '-'))
                    out += v; src += SRC.get(so, '-')
                else:
                    sg = r['sign'].lower()
                    out += YRALETR.get(sg, '?') if sg[0] != '[' else '·'
        print('  ', out); print('  ', src) if src else None

    print('== Lbs 2121 4to 115v, L2121 alphabet')
    for line in ('1', '2', '3'):
        out, src = '', ''
        for r in rows:
            if r['note'] == 'L2121' and r['wit'] == '115v' and r['line'] == line:
                sg = r['sign'].strip('[]?')
                if r['pos'] == ':': out += ' : '; src += ' : '; continue
                if r['pos'] == 'mono': out += ' [JS monogram]'; continue
                v, so = L2121.get(sg, ('?', '-'))
                out += v; src += SRC.get(so, '-')
        print('  ', out); print('  ', src)

    print('== Lbs 1304 8vo 44r, YRALETR')
    for r in rows:
        if r['note'] == 'LBS1304':
            print('  ', r['sign'], '->', ''.join(YRALETR.get(c.lower(), '?') for c in r['sign'].split()))
    print('== ÍB 45 4to 348r, YRALETR on the Latin-looking signs (row by row)')
    for row in (['1','c','d','r'], ['q','x','ç'], ['c']):
        print('  ', row, '->', ''.join(YRALETR.get(c, '?') for c in row))

    if '--variants' in sys.argv:
        sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'docs')); from lang import lm
        import _check_reading   # its lexicon('is'): lang/lexicons/is.json.gz if present, else built from lang/corpora/is-1830-1920.txt
        lex = set(_check_reading.lexicon('is'))
        if not lex: sys.exit('No Icelandic word list: first run  python -m lang.corpora is-1830-1920  from the repository root (NOTES.md).')
        ice = lambda w: lm.norm(w.replace('d', 'ð'), 'early') in lex or lm.norm(w, 'early') in lex
        print('== JS 61 number-alphabet variants: share of decoded words in the Icelandic word list (lang/sources.json is-1830-1920)')
        line = ' '.join(js[:3]).replace('— 2.D.18.', '')
        variants = {'a=1 no j': num_alpha(False), 'a=1 with j': num_alpha(True),
                    'Icelandic order a á b d ð e é f g h i í j k l m n o ó p r s t u ú v x y ý þ æ ö':
                        num_alpha(alphabet=['a','á','b','d','ð','e','é','f','g','h','i','í','j','k','l','m','n','o','ó','p','r','s','t','u','ú','v','x','y','ý','þ','æ','ö']),
                    'a=0 no j': {str(i): c for i, c in enumerate('abcdefghiklmnopqrstuvxyz')}}
        for name, t in variants.items():
            d = decode_js61(line, t)
            ws = [w for w in re.split(r'\s+', d) if w]
            hit = sum(1 for w in ws if ice(w))
            print(f'   {name:12.12}: {hit}/{len(ws)}  {d}')

if __name__ == '__main__':
    main()
