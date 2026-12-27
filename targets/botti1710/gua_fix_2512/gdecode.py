"""Mechanical decoder for botti1710 dotted rows: my own re-implementation of the convention in the folder's
scripts/decode_four_pages.py (read, not run). Ciphertext-only key from key.tsv (17 -> r); clerk-derived
values and open codes shown as '·'; non-codes as '?'. Returns per-row token lists for scoring.
"""
import re, pathlib

def load_key(key_path):
    k = {}
    for ln in pathlib.Path(key_path).read_text(encoding='utf-8').splitlines():
        if not ln.strip() or ln.startswith('#') or ln.startswith('code\t'):
            continue
        p = ln.split('\t')
        if p[2] == 'from ciphertext':
            k[p[0]] = p[1]
        elif p[0] == '17':
            k[p[0]] = 'r'
    return k

CODE = re.compile(r'^[0-9au]+$')

def split_groups(body):
    groups, cur, depth = [], [], 0
    for ch in body.strip():
        if ch in '[⟦':
            depth += 1; cur.append(ch)
        elif ch in ']⟧':
            depth = max(0, depth - 1); cur.append(ch)
        elif ch.isspace() and depth == 0:
            if cur:
                groups.append(''.join(cur)); cur = []
        else:
            cur.append(ch)
    if cur:
        groups.append(''.join(cur))
    return groups

def _repl_br(m):
    inner = m.group(1)
    if '|' in inner and inner.endswith('?'):
        left = inner[:-1].split('|')[0].strip()
        if re.match(r'^[0-9au.]+$', left):
            return left
    elif inner.endswith('?') and re.match(r'^[0-9au.]+$', inner[:-1]):
        return inner[:-1]
    return '§?§'

def group_tokens(g):
    """Return list of items: ('code', code) or ('nc', None), following the folder convention."""
    items = []
    if (g.startswith('[') and g.endswith(']')) or (g.startswith('⟦') and g.endswith('⟧')):
        inner = g[1:-1]
        left_parts = None
        if '|' in inner and inner.endswith('?'):
            left = inner[:-1].split('|')[0].strip()
            parts = [p for p in left.split('.') if p]
            if parts and all(CODE.match(p) for p in parts):
                left_parts = parts
        elif inner.endswith('?') and re.match(r'^[0-9au.]+$', inner[:-1]):
            parts = [p for p in inner[:-1].split('.') if p]
            if parts:
                left_parts = parts
        if left_parts is not None:
            return [('code', p) for p in left_parts]
        return [('nc', None)]
    g2 = re.sub(r'\[([^\]]*)\]', _repl_br, g)
    g2 = re.sub(r'⟦([^⟧]*)⟧', _repl_br, g2)
    for seg in g2.split('.'):
        if not seg:
            continue
        if '§?§' in seg:
            for p in re.split(r'(§\?§)', seg):
                if not p:
                    continue
                if p == '§?§':
                    items.append(('nc', None))
                elif CODE.match(p):
                    items.append(('code', p))
                else:
                    items.append(('nc', None))
        elif CODE.match(seg):
            items.append(('code', seg))
        else:
            m = re.match(r'^([0-9au]+)(\D.*)$', seg)
            if m and not CODE.match(m.group(2)):
                # e.g. '1⟨cs⟩': digits then a labelled sign -> code + non-code (folder decode behaviour)
                items.append(('code', m.group(1)))
            items.append(('nc', None))
    return items

def decode_file(path, key):
    rows = []
    for ln in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        if not re.match(r'^C\d+ ', ln):
            continue
        lab, body = ln.split(' ', 1)
        groups = []
        for g in split_groups(body):
            its = group_tokens(g)
            if its:
                groups.append((g, its))
        rows.append((lab, groups))
    return rows

def render(groups, key):
    out = []
    for g, its in groups:
        s = ''.join((key.get(c, '·') if t == 'code' else '?') for t, c in its)
        out.append(s)
    return ' '.join(out)

def counts(rows, key):
    tok = sh = op = nc = 0
    for lab, groups in rows:
        for g, its in groups:
            for t, c in its:
                if t == 'code':
                    tok += 1
                    if c in key: sh += 1
                    else: op += 1
                else:
                    nc += 1
    return tok, sh, op, nc
