"""zr_common.py: shared loading for the Zablocki full reading (key v6.2, Nos 108, 162, 185).
Written 3 Dec 2026 by an AI agent. Not checked by a person. Reads inputs only; writes nothing.
Run with python3 -I.
"""
import re, csv, unicodedata, collections

KEY = '<workdir>/zablocki1780/key/key_v6_2.tsv'
REC = '<workdir>/zab_ho2_cipher/CIPHER_No%s.txt'
ADJ = '<workdir>/zablocki_test_v6_2_adj/CIPHER_ADJ_No%s.txt'
CLEAR = '<workdir>/zab_ho2_clear/CLEAR_No%s.txt'
LEDGER = '<workdir>/zablocki_test_v6_2_adj/out/No%s_ledger.tsv'
NOS = ['108', '162', '185']
STOPS = {'3373', '3374', '3375', '3377', '3378', '3380', '3381', '3382'}
PARAS = {'3371', '3383'}
PUNCT = STOPS | PARAS


def read_key():
    key = {}
    header = None
    for ln in open(KEY, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#') or not ln.strip():
            continue
        p = ln.split('\t')
        if header is None:
            header = p
            continue
        r = dict(zip(header, p))
        key[r['code']] = r
    return key


def strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm_text(s):
    s = strip_accents(s.lower())
    s = s.replace('ß', 'ss').replace('œ', 'oe').replace('æ', 'ae').replace('ł', 'l')
    return ''.join(c for c in s if c.isalnum())


def parse_cipher(path):
    """Returns list of token dicts in order: line, pos (1-based, clear inserts not counted), raw, digits, letter,
    doubt (bool), ul ('^' straight, '~' wavy, ''), struck, dot, insert_before (clear words written before this group)."""
    out = []
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'):
            continue
        ln = ln.split(' #')[0]
        lab, _, body = ln.partition(' ')
        if lab.endswith('CW'):
            continue
        parts = re.findall(r'\{[^}]*\}|\S+', body)
        pos = 0
        pending = ''
        for tok in parts:
            if tok.startswith('{'):
                pending = tok[1:-1]
                continue
            pos += 1
            raw = tok
            t = tok
            ul = ''
            struck = False
            while t and t[0] in '^~!':
                if t[0] == '!':
                    struck = True
                else:
                    ul = t[0]
                t = t[1:]
            dot = t.endswith('.')
            if dot:
                t = t[:-1]
            doubt = '?' in t
            t2 = t.replace('?', '')
            m = re.match(r'^(\d+)(?:_?([a-z]))?$', t2)
            if not m:
                raise SystemExit('bad token %r in %s' % (raw, lab))
            out.append(dict(line=lab, pos=pos, raw=raw, digits=m.group(1), letter=m.group(2) or '', doubt=doubt,
                            ul=ul, struck=struck, dot=dot, insert_before=pending))
            pending = ''
    return out


def read_ledger(no):
    rows = []
    hdr = None
    for ln in open(LEDGER % no, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#') or not ln.strip():
            continue
        p = ln.split('\t')
        if hdr is None:
            hdr = p
            continue
        p += [''] * (len(hdr) - len(p))
        rows.append(dict(zip(hdr, p)))
    return rows


def read_clear(no):
    """Returns (stream, cmap, text): stream = scorer's normalised stream (bracketed spans removed, as scorer A does);
    text = the display text (lines joined by ' / ', brackets kept); cmap[i] = index in text of stream char i."""
    lines = []
    for ln in open(CLEAR % no, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#') or not ln.strip():
            continue
        ln = ln.split(' #')[0]
        lab, _, txt = ln.partition(' ')
        lines.append((lab, txt.strip()))
    text = ''
    stream = []
    cmap = []
    brack = []   # bracketed spans (clear-copy doubtful readings, left out of the scorer's stream)
    for lab, txt in lines:
        if text:
            text += ' / '
        base = len(text)
        text += txt
        # which chars are inside [...]
        inb = [False] * len(txt)
        for m in re.finditer(r'\[[^\]]*\]', txt):
            brack.append((lab, m.group(0)))
            for i in range(m.start(), m.end()):
                inb[i] = True
        for i, ch in enumerate(txt):
            if inb[i]:
                continue
            n = norm_text(ch)
            for c in n:
                stream.append(c)
                cmap.append(base + i)
    return ''.join(stream), cmap, text, brack, lines


def span_text(text, cmap, a, b):
    """display text of clear copy covering stream chars [a,b)."""
    if a >= b:
        return ''
    i = cmap[a]
    j = cmap[b - 1] + 1
    return text[i:j]


def slot_text(text, cmap, a, b, n):
    """clear text strictly between stream positions a (end of previous hit) and b (start of next hit), with the
    surrounding punctuation and spaces trimmed; n = len(stream)."""
    if a >= b:
        return ''
    return span_text(text, cmap, a, b)
