"""zcommon.py: shared parsing for the Zablocki scorer (scorer_A.py, build_key_loo.py, alpha_audit.py).

Written 3 Dec 2026 by an AI agent (scorer side job). Not checked by a person.
Reads the token format of transcription/align_v6_pairs.txt and align_A_v5.txt (read-only):
    group[sub]=value/conf   with optional leading "~" (straight underline) and trailing "?" on the group (unsure).
A plain cipher transcription (no values) is also accepted: tokens are then bare groups ("2770a", "~2264", "2853?").
"""
import re
import unicodedata

TOKEN_RE = re.compile(r'^(?P<ul>~?)(?P<code>\d+[a-z]?)(?P<unsure>\??)(?P<sub>(\[sub\])?)(=(?P<rest>.*))?$')

# A8: stops and paragraph marks
STOPS = {'3373', '3374', '3375', '3377', '3378', '3380', '3381', '3382'}
PARAS = {'3371', '3383'}
PUNCT = STOPS | PARAS


def strip_accents(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def norm_text(s):
    """A3: lower-cased, accents stripped, apostrophes, hyphens, spaces and punctuation removed."""
    s = strip_accents(s.lower())
    s = s.replace('ß', 'ss').replace('œ', 'oe').replace('æ', 'ae').replace('ł', 'l')
    return ''.join(c for c in s if c.isalnum())


def parse_token(tok):
    m = TOKEN_RE.match(tok)
    if not m:
        return None
    d = {'raw': tok, 'code': m.group('code'), 'underline': m.group('ul') == '~',
         'unsure': m.group('unsure') == '?', 'sub': bool(m.group('sub')), 'value': None, 'conf': None}
    rest = m.group('rest')
    if rest is not None:
        i = rest.rfind('/')
        d['value'], d['conf'] = rest[:i], rest[i + 1:]
    return d


def parse_align(path, kind):
    """kind 'pairs' (lines '200 14s240:L01 | ...') or 'v5' (lines '253 L01 | ...').
    Returns a list of tokens with 'unit' (despatch No or v5 scan), 'ctx' (evidence id as written in key_v6.tsv), 'line', 'pos'."""
    out = []
    with open(path, encoding='utf-8') as f:
        for ln in f:
            ln = ln.rstrip('\n')
            if not ln.strip() or ln.startswith('#') or '|' not in ln:
                continue
            head, body = ln.split('|', 1)
            hp = head.split()
            if kind == 'pairs':
                unit, loc = hp[0], hp[1]
                ctx_base = 'No%s:%s' % (unit, loc)
            else:
                unit, loc = hp[0], hp[1]
                ctx_base = '423s%s:%s' % (unit, loc)
            for pos, tok in enumerate(body.split(), 1):
                t = parse_token(tok)
                if t is None:
                    raise ValueError('bad token %r in %s' % (tok, ln[:60]))
                t.update(unit=unit, line=loc, pos=pos, ctx='%s/%d' % (ctx_base, pos), source=kind)
                out.append(t)
    return out


def parse_cipher_file(path):
    """A cipher transcription of one despatch. Accepts the align format (values ignored) or bare groups.
    Lines: '<anything> | tok tok tok'  or just 'tok tok tok'. '#' lines are comments.
    Returns list of dicts with code, unsure, underline, wavy (token prefixed '≈' or suffixed '{w}'), line, pos."""
    out = []
    with open(path, encoding='utf-8') as f:
        for ln in f:
            ln = ln.rstrip('\n')
            if not ln.strip() or ln.lstrip().startswith('#'):
                continue
            if '|' in ln:
                head, body = ln.split('|', 1)
                loc = head.strip()
            else:
                body, loc = ln, ''
            for pos, tok in enumerate(body.split(), 1):
                wavy = False
                if tok.startswith('≈'):
                    wavy, tok = True, '~' + tok[1:]
                if tok.endswith('{w}'):
                    wavy, tok = True, tok[:-3]
                t = parse_token(tok)
                if t is None:
                    raise ValueError('bad cipher token %r in line %r' % (tok, ln[:60]))
                t.update(line=loc, pos=pos, wavy=wavy)
                out.append(t)
    return out


def read_key(path):
    """key TSV: code value status n_seen other_values source seen_in evidence. Returns dict code -> row dict."""
    key = {}
    with open(path, encoding='utf-8') as f:
        header = None
        for ln in f:
            ln = ln.rstrip('\n')
            if ln.startswith('#') or not ln.strip():
                continue
            parts = ln.split('\t')
            if header is None:
                header = parts
                continue
            row = dict(zip(header, parts))
            key[row['code']] = row
    return key


def read_clear(path, drop_lines=None):
    """Clear copy: lines in '[...]' are page markers / editorial notes; '#' lines comments.
    Square-bracketed spans inside a line ('[one word crossed out]', '[...]', '[written over ...]') are removed.
    drop_lines: optional set of (page_marker, line_index_1based) to remove (A12).
    Returns (stream, pages) where pages is a list of (marker, [lines])."""
    pages = []
    cur = ('', [])
    with open(path, encoding='utf-8') as f:
        for ln in f:
            ln = ln.rstrip('\n')
            if ln.startswith('#') or not ln.strip():
                continue
            if ln.startswith('['):
                pages.append(cur)
                cur = (ln, [])
                continue
            cur[1].append(ln)
    pages.append(cur)
    pages = [p for p in pages if p[1] or p[0]]
    parts = []
    for marker, lines in pages:
        for i, l in enumerate(lines, 1):
            if drop_lines and (marker, i) in drop_lines:
                continue
            parts.append(re.sub(r'\[[^\]]*\]', '', l))
    return norm_text(' '.join(parts)), pages
