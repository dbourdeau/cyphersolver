"""Read a copy: list of (kind, text). Kinds: C number, T clear. Struck passages, the second code and words above are left out."""
import re


def strip_nested(t, opener):
    out, i = '', 0
    while i < len(t):
        if t.startswith(opener, i):
            d = 0
            while i < len(t):
                if t[i] == '[':
                    d += 1
                elif t[i] == ']':
                    d -= 1
                    if d == 0:
                        i += 1
                        break
                i += 1
            out += ' '
        else:
            out += t[i]
            i += 1
    return out


def tokens(text, notes=True):
    if notes:
        text = re.split(r'(?mi)^\s*notes\s*:?\s*$', text)[0]
    text = '\n'.join(l for l in text.split('\n') if not l.startswith('#'))
    text = strip_nested(text, '[marge')
    text = strip_nested(text, '[en haut')
    text = strip_nested(text, '[signe')
    text = strip_nested(text, '[x')
    text = strip_nested(text, '[:*')
    text = strip_nested(text, '[...')
    text = re.sub(r'\{g:[^}]*\}', '', text)
    text = re.sub(r'\[ins[^:\]]*:', ' ', text).replace(']', ' ').replace('[', ' ')
    text = re.sub(r'\b([beucJ])\s+(?=\d)', r'\1', text)
    text = re.sub(r'\bO\s+(?=(?:49|102|115|116|127|140)\b)', 'O', text)
    out = []
    for m in re.finditer(r'«([^»]*)»|(\S+)', text, flags=re.S):
        if m[1] is not None:
            out.append(('T', ' '.join(m[1].split())))
        elif re.search(r'\d', m[2]) or m[2] in ('Q', 'O'):
            out.append(('C', m[2].strip('*;,.:/')))
    return out


def bare(x):
    """number without strokes or question mark: 1521_4> -> 1521, e32_5< -> e32"""
    x = re.sub(r'_\d<(?=\d)', '', x)
    return re.sub(r'_\d*[<>]?', '', x).rstrip('?').replace('?', '')
