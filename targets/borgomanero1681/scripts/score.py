#!/usr/bin/env python3
"""Borgomanero 1681 cipher study. Standard library only.

  build   alignments (+ decisions, canon map) -> table TSV
  verify  recount every table row from the alignments; fail on any mismatch
  decode  cipher transcription -> raw mechanical decode (full and recurring-only)
  score   decode vs. period decipherment; exact and ortho Levenshtein agreement

Agreement = 1 - edit_distance / max(len(pred), len(ref)), as in the earlier
Falces scorers. Unassigned signs print as [SIGN] and count as one '?' that never
matches. Nulls print nothing.
"""
import argparse, csv, json, re, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

EXP = Path(__file__).resolve().parent.parent
LINE = re.compile(r'^(\d{4}[LR])\s+([LM])(\d+)\s*:\s*(.*)$')
TOK = re.compile(r'\{[^}]*\}|<[^>]*>|\[[^\]]*\]|\S+')
PUNCT = {',', '.', ':', ';', '·'}
NULL, UNRES = 'NULL', '?'
COLS = ['sign', 'value', 'class', 'dispatch_count', 'token_count', 'status', 'notes']


# ---------------------------------------------------------------- reading
def strip_unc(t):
    t = t.split('|')[0]
    return t.rstrip('?') or t


def tokens(body):
    """Yield (kind, text) for one transcription line body."""
    for t in TOK.findall(body):
        if t.startswith('{'):
            inner = t[1:-1].strip()
            if re.match(r'^(clear|docket)\s*:', inner):
                yield ('clearline', inner)
            else:
                yield ('clear', inner)
        elif t.startswith('<del:'):
            continue
        elif t.startswith('<ins:'):
            yield ('sign', strip_unc(t[5:-1].strip()))
        elif t.startswith('<'):
            continue
        elif t.startswith('['):
            m = re.match(r'^\[\?(\d*)\]$', t)
            n = int(m.group(1) or 1) if m else 1
            for _ in range(n):
                yield ('unread', '[?]')
        elif '[' in t:
            yield ('unread', '[?]')
        elif t in PUNCT:
            yield ('punct', t)
        else:
            yield ('sign', strip_unc(t))


def read_cipher(path):
    """Cipher lines only (L lines that are not whole clear lines)."""
    out = []
    for raw in Path(path).read_text(encoding='utf-8').splitlines():
        m = LINE.match(raw.strip())
        if not m or m.group(2) != 'L':
            continue
        page, num, body = m.group(1), int(m.group(3)), m.group(4).strip()
        if re.match(r'^\{\s*(clear|docket)\s*:', body) and body.rstrip().endswith('}') and body.count('{') == 1:
            continue
        toks = [t for t in tokens(body) if t[0] != 'clearline']
        if toks:
            out.append((page, num, toks))
    return out


def read_plain(path, layer='L'):
    """Reference text: written form, brackets/uncertainty/dockets removed."""
    parts = []
    for raw in Path(path).read_text(encoding='utf-8').splitlines():
        m = LINE.match(raw.strip())
        if not m or m.group(2) != layer:
            continue
        body = re.sub(r'\[beside[^\]]*\]', '', m.group(4))
        body = re.sub(r'\{\s*docket\s*:[^}]*\}', '', body)
        body = re.sub(r'\[[^\]]*\]', '', body)
        body = body.replace('?', '').replace('|', '').replace('{', '').replace('}', '')
        parts.append(body)
    return ' '.join(parts)


def load_canon(path):
    m = {}
    if path and Path(path).exists():
        for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
            m[r['variant'].strip()] = r['canonical'].strip()
    return m


def canon(sign, cmap):
    return cmap.get(sign, sign)


# ---------------------------------------------------------------- table
def read_alignments(paths, cmap):
    rows = []
    for p in paths:
        for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
            s = (r.get('sign') or '').strip()
            if not s:
                continue
            rows.append(dict(dispatch=r['dispatch'].strip(), sign=canon(strip_unc(s), cmap),
                             plain=(r.get('plain') or '').strip() or UNRES, src=p))
    return rows


def load_decisions(path):
    d = {}
    if path and Path(path).exists():
        for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
            d[r['sign'].strip()] = r
    return d


def plain_key(v):
    return v.strip().lower()


def klass(value, sign):
    if value == NULL:
        return 'null_or_framing'
    if value in ('', UNRES):
        return 'unresolved'
    letters = re.sub(r'[^a-zñç]', '', value.lower())
    if ' ' in value.strip() or '.' in value or len(letters) >= 4:
        return 'word'
    return 'letter' if len(letters) == 1 else 'syllable'


def derive(rows, decisions):
    by = defaultdict(list)
    for r in rows:
        by[r['sign']].append(r)
    table = []
    for sign in sorted(by, key=lambda s: (not s[0].isdigit(), len(s), s)):
        rs = by[sign]
        att = Counter(plain_key(r['plain']) for r in rs if r['plain'] != UNRES)
        disp = {k: {r['dispatch'] for r in rs if plain_key(r['plain']) == k} for k in att}
        dec = decisions.get(sign)
        if dec and dec.get('value', '').strip():
            value = plain_key(dec['value'])
            if value == NULL.lower():
                value = NULL.lower()
        elif att:
            top = att.most_common()
            value = top[0][0] if len(top) == 1 or top[0][1] > top[1][1] else UNRES
        else:
            value = UNRES
        vkey = value
        value_out = NULL if vkey == NULL.lower() else value
        tok = att.get(vkey, 0)
        dc = len(disp.get(vkey, ()))
        if value_out == NULL:
            status = 'null_or_framing'
        elif value_out == UNRES:
            status = 'unresolved'
        elif dc >= 2:
            status = 'recurring'
        elif tok >= 2:
            status = 'single_dispatch_multi'
        else:
            status = 'single'
        others = ', '.join(f'{k}x{n}' for k, n in att.most_common() if k != vkey)
        alld = sorted({r['dispatch'] for r in rs})
        note = f"slots={len(rs)} in {'+'.join(alld)}; unresolved_slots={sum(1 for r in rs if r['plain']==UNRES)}"
        if others:
            note += f'; other_readings={others}'
        if dec and dec.get('note', '').strip():
            note += f"; decision: {dec['note'].strip()}"
        cls = (dec.get('class') or '').strip() if dec else ''
        table.append(dict(sign=sign, value=value_out, **{'class': cls or klass(value_out, sign)},
                          dispatch_count=dc, token_count=tok, status=status, notes=note))
    return table


def write_table(table, path):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        for r in table:
            w.writerow(r)


def read_table(path):
    return {r['sign']: r for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t')}


def cmd_build(a):
    cmap = load_canon(a.canon)
    rows = read_alignments(a.align, cmap)
    table = derive(rows, load_decisions(a.decisions))
    write_table(table, a.out)
    st = Counter(r['status'] for r in table)
    print(json.dumps(dict(signs=len(table), slots=len(rows), status=st), indent=1))


def cmd_verify(a):
    cmap = load_canon(a.canon)
    rows = read_alignments(a.align, cmap)
    dec = load_decisions(a.decisions)
    want = {r['sign']: r for r in derive(rows, dec)}
    have = read_table(a.table)
    bad = []
    for s in sorted(set(want) | set(have)):
        w, h = want.get(s), have.get(s)
        if not w or not h:
            bad.append(f'{s}: missing in {"table" if not h else "alignments"}')
            continue
        for c in ('value', 'dispatch_count', 'token_count', 'status'):
            if str(w[c]) != str(h[c]):
                bad.append(f'{s}: {c} table={h[c]!r} recount={w[c]!r}')
    # zero extrapolation: every assigned value must be attested for that sign
    att = defaultdict(set)
    for r in rows:
        att[r['sign']].add(plain_key(r['plain']))
    for s, h in have.items():
        v = h['value']
        if v not in (NULL, UNRES) and plain_key(v) not in att.get(s, ()):
            bad.append(f'{s}: value {v!r} not attested in any alignment slot')
    print(json.dumps(dict(table_rows=len(have), alignment_slots=len(rows), mismatches=len(bad)), indent=1))
    for b in bad:
        print('MISMATCH', b)
    sys.exit(1 if bad else 0)


# ---------------------------------------------------------------- decode/score
def lookup(table, recurring_only):
    m = {}
    for s, r in table.items():
        v, st = r['value'], r['status']
        if v == UNRES or st == 'unresolved':
            continue
        if recurring_only and st not in ('recurring', 'null_or_framing'):
            continue
        if st == 'null_or_framing' and recurring_only and int(r['dispatch_count'] or 0) < 2:
            continue
        m[s] = '' if v == NULL else v
    return m


def decode(cipher_path, table, cmap, recurring_only=False):
    m = lookup(table, recurring_only)
    status = {s: r['status'] for s, r in table.items()}
    lines, pieces, c = [], [], Counter()
    rec_chars = 0
    for page, num, toks in read_cipher(cipher_path):
        seg = []
        for kind, t in toks:
            if kind == 'clear':
                seg.append('{' + t + '}'); pieces.append(t); continue
            if kind == 'punct':
                s = canon(t, cmap)
                if s in m:
                    c['groups'] += 1; c['assigned'] += 1
                    seg.append(m[s]); pieces.append(m[s])
                continue
            c['groups'] += 1
            if kind == 'unread':
                c['unread'] += 1; seg.append('[?]'); pieces.append('?'); continue
            s = canon(t, cmap)
            if s not in m:
                # Rule fixed before any test decode: an accent (') or swash (_) suffix may be
                # a letter tail or displaced i-dot, so an unknown marked token falls back to the
                # unmarked sign. Struck (-) and overlined (=) signs never fall back.
                base = canon(s.rstrip("'_"), cmap)
                if base != s and base in m:
                    s = base; c['mark_fallback'] += 1
            if s in m:
                c['assigned'] += 1
                if m[s] == '':
                    c['nulls'] += 1
                seg.append(m[s] if m[s] else '·')
                pieces.append(m[s])
                if status.get(s) == 'recurring':
                    rec_chars += len(re.sub(r'[^a-z]', '', norm_exact(m[s])))
            else:
                c['unassigned'] += 1; seg.append(f'[{s}]'); pieces.append('?')
        lines.append(f"{page} L{num:02d}: " + ' '.join(seg))
    return lines, pieces, c, rec_chars


def norm_exact(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode('ascii')
    return re.sub(r'[^a-z?]', '', s)


def norm_ortho(s):
    s = s.lower().replace('ç', 'z').replace('ñ', 'n')
    s = norm_exact(s)
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i').replace('ss', 's').replace('ph', 'f')


def lev(s, ref):
    """Myers/Hyyro bit-parallel Levenshtein distance (unit costs)."""
    n = len(ref)
    if n == 0:
        return len(s)
    peq = defaultdict(int)
    for i, ch in enumerate(ref):
        peq[ch] |= 1 << i
    pv, mv, d, last = (1 << n) - 1, 0, n, 1 << (n - 1)
    mask = (1 << n) - 1
    for ch in s:
        eq = peq[ch]
        xv = eq | mv
        xh = (((eq & pv) + pv) ^ pv) | eq
        ph = mv | ~(xh | pv)
        mh = pv & xh
        if ph & last:
            d += 1
        elif mh & last:
            d -= 1
        ph = ((ph << 1) | 1) & mask
        mh = (mh << 1) & mask
        pv = (mh | ~(xv | ph)) & mask
        mv = ph & xv
    return d


def _lev_dp(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def agreement(pred, ref):
    d = lev(pred, ref)
    return d, 1 - d / max(len(pred), len(ref), 1)


def score_one(cipher, table, cmap, ref_path=None, ref_layer='L', recurring_only=False):
    lines, pieces, c, rec_chars = decode(cipher, table, cmap, recurring_only)
    out = dict(groups=c['groups'], assigned=c['assigned'], unassigned=c['unassigned'], unread=c['unread'],
               nulls=c['nulls'], mark_fallback=c['mark_fallback'], coverage=round(c['assigned'] / max(c['groups'], 1), 4))
    pe = norm_exact(''.join(pieces))
    out['decoded_letters'] = len(pe.replace('?', ''))
    out['share_letters_from_recurring'] = round(rec_chars / max(out['decoded_letters'], 1), 4)
    if ref_path:
        ref = read_plain(ref_path, ref_layer)
        re_ = norm_exact(ref)
        d, ag = agreement(pe, re_)
        po, ro = norm_ortho(''.join(pieces)), norm_ortho(ref)
        do, ago = agreement(po, ro)
        out.update(pred_len=len(pe), ref_len=len(re_), exact_edits=d, exact_agreement=round(ag, 4),
                   ortho_edits=do, ortho_agreement=round(ago, 4))
    return lines, out


def cmd_decode(a):
    table, cmap = read_table(a.table), load_canon(a.canon)
    for rec in (False, True):
        lines, out = score_one(a.cipher, table, cmap, recurring_only=rec)
        tag = 'recurring-only' if rec else 'full'
        body = [f'# {Path(a.cipher).name} decoded with {Path(a.table).name} ({tag} table)',
                f'# groups={out["groups"]} assigned={out["assigned"]} unassigned={out["unassigned"]} unread={out["unread"]} coverage={out["coverage"]}',
                '# values separated by spaces; [SIGN] = unassigned sign; · = null; {x} = clear word in the cipher', ''] + lines
        if a.out:
            p = Path(a.out if not rec else a.out.replace('_decode.txt', '_decode_recurring.txt'))
            p.write_text('\n'.join(body) + '\n', encoding='utf-8')
            print(p, json.dumps(out))
        else:
            print('\n'.join(body))


def cmd_score(a):
    table, cmap = read_table(a.table), load_canon(a.canon)
    spec = json.loads(Path(a.spec).read_text(encoding='utf-8'))
    results = {}
    for name, s in spec.items():
        r = {}
        for rec in (False, True):
            _, out = score_one(EXP / s['cipher'], table, cmap, EXP / s['ref'] if s.get('ref') else None,
                               s.get('layer', 'L'), rec)
            r['recurring_only' if rec else 'full'] = out
        r['role'] = s.get('role', '')
        results[name] = r
    Path(a.out).write_text(json.dumps(results, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f"{'witness':24} {'role':10} {'cov':>6} {'exact':>7} {'ortho':>7} | {'cov_r':>6} {'exact_r':>7} {'ortho_r':>7}")
    for n, r in results.items():
        f, q = r['full'], r['recurring_only']
        g = lambda o, k: f"{o[k]*100:6.2f}" if k in o else '   n/a'
        print(f"{n:24} {r['role'][:10]:10} {g(f,'coverage')} {g(f,'exact_agreement'):>7} {g(f,'ortho_agreement'):>7} | "
              f"{g(q,'coverage')} {g(q,'exact_agreement'):>7} {g(q,'ortho_agreement'):>7}")


ALIGN_COLS = ['dispatch', 'page', 'line', 'pos', 'token', 'sign', 'plain', 'conf', 'note']


def cmd_import_align(a):
    """Convert 'PAGE Lnn | tok~value tok~value ...' lines to TSV, checking every line's
    token sequence against the cipher transcription(s). A corrected reading is written
    'old>new~value'; a trailing '!' on the value marks low confidence, '*' medium."""
    want = {}
    for p in a.cipher:
        for page, num, toks in read_cipher(p):
            want[(page, num)] = [t for k, t in toks if k in ('sign', 'unread', 'punct')]
    rows, errs, seen = [], [], set()
    for raw in Path(a.text).read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(\d{4}[LR])\s+L(\d+)\s*\|\s*(.*)$', raw.strip())
        if not m:
            continue
        page, num, body = m.group(1), int(m.group(2)), m.group(3).strip()
        key = (page, num)
        seen.add(key)
        items = [x for x in body.split() if x]
        got, recs = [], []
        for i, it in enumerate(items, 1):
            if '~' not in it:
                errs.append(f'{page} L{num:02d} item {i}: no ~ in {it!r}'); continue
            tok, val = it.rsplit('~', 1)
            conf = 'h'
            if val.endswith('!'):
                conf, val = 'l', val[:-1]
            elif val.endswith('*'):
                conf, val = 'm', val[:-1]
            orig, sign, note = tok, tok, ''
            if '>' in tok and not tok.startswith('<'):
                orig, sign = tok.split('>', 1)
                note = f'reading corrected {orig}->{sign}'
            got.append(strip_unc(orig) if not orig.startswith('[') else '[?]')
            s = '' if sign.startswith('[') else strip_unc(sign)
            recs.append(dict(dispatch=a.dispatch, page=page, line=num, pos=i, token=orig, sign=s,
                             plain=val.replace('_', ' ') if val else '?', conf=conf, note=note))
        exp = [strip_unc(t) if not t.startswith('[') else t for t in want.get(key, [])]
        if key not in want:
            errs.append(f'{page} L{num:02d}: not a cipher line in the transcription')
        elif got != exp:
            errs.append(f'{page} L{num:02d}: token sequence differs\n   transcription: {" ".join(exp)}\n   alignment:     {" ".join(got)}')
        rows.extend(recs)
    missing = sorted(set(want) - seen)
    for k in missing:
        errs.append(f'{k[0]} L{k[1]:02d}: cipher line missing from alignment')
    mode = 'a' if a.append else 'w'
    p = Path(a.out)
    new = not p.exists() or not a.append
    with open(p, mode, encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, ALIGN_COLS, delimiter='\t', lineterminator='\n')
        if new:
            w.writeheader()
        for r in rows:
            w.writerow(r)
    print(json.dumps(dict(dispatch=a.dispatch, rows=len(rows), lines=len(seen), errors=len(errs)), indent=1))
    for e in errs:
        print('ERROR', e)
    sys.exit(1 if errs else 0)


def cmd_crosscheck(a):
    """Compare two independently built tables sign by sign (optionally after a canon map)."""
    cmap = load_canon(a.canon)
    def load(p):
        t = {}
        for s, r in read_table(p).items():
            c = canon(s, cmap)
            if r['value'] in (UNRES, '') or r['status'] == 'unresolved':
                continue
            t.setdefault(c, r)
        return t
    A, B = load(a.a), load(a.b)
    both = sorted(set(A) & set(B))
    rows, ex, ort = [], 0, 0
    for s in both:
        va, vb = A[s]['value'], B[s]['value']
        e = plain_key(va) == plain_key(vb)
        o = e or (va != NULL and vb != NULL and norm_ortho(va) == norm_ortho(vb))
        ex += e; ort += o
        rows.append(dict(sign=s, value_a=va, value_b=vb, status_a=A[s]['status'], status_b=B[s]['status'],
                         tokens_a=int(A[s]['token_count']), tokens_b=int(B[s]['token_count']),
                         exact=e, ortho=o))
    def frac(n, d): return round(n / d, 4) if d else None
    wa = sum(r['tokens_a'] + r['tokens_b'] for r in rows)
    we = sum(r['tokens_a'] + r['tokens_b'] for r in rows if r['exact'])
    rec = [r for r in rows if r['status_a'] == 'recurring' and r['status_b'] == 'recurring']
    out = dict(table_a=str(a.a), table_b=str(a.b), canon_map=str(a.canon or ''),
               signs_a=len(A), signs_b=len(B), shared=len(both), only_a=sorted(set(A) - set(B)),
               only_b=sorted(set(B) - set(A)), exact_agree=ex, exact_rate=frac(ex, len(both)),
               ortho_agree=ort, ortho_rate=frac(ort, len(both)), token_weighted_exact_rate=frac(we, wa),
               both_recurring=len(rec), both_recurring_exact_rate=frac(sum(r['exact'] for r in rec), len(rec)),
               conflicts=[r for r in rows if not r['ortho']], ortho_only=[r for r in rows if r['ortho'] and not r['exact']])
    Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in out.items() if k not in ('conflicts', 'ortho_only', 'only_a', 'only_b')}, indent=1))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    q = sp.add_parser('import-align')
    q.add_argument('--cipher', nargs='+', required=True); q.add_argument('--text', required=True)
    q.add_argument('--dispatch', required=True); q.add_argument('--out', required=True)
    q.add_argument('--append', action='store_true')
    q = sp.add_parser('crosscheck')
    q.add_argument('--a', required=True); q.add_argument('--b', required=True)
    q.add_argument('--canon'); q.add_argument('--out', required=True)
    for name in ('build', 'verify'):
        q = sp.add_parser(name)
        q.add_argument('--align', nargs='+', required=True)
        q.add_argument('--decisions')
        q.add_argument('--canon')
        if name == 'build':
            q.add_argument('--out', required=True)
        else:
            q.add_argument('--table', required=True)
    q = sp.add_parser('decode')
    q.add_argument('--table', required=True); q.add_argument('--cipher', required=True)
    q.add_argument('--canon'); q.add_argument('--out')
    q = sp.add_parser('score')
    q.add_argument('--table', required=True); q.add_argument('--spec', required=True)
    q.add_argument('--canon'); q.add_argument('--out', required=True)
    a = p.parse_args()
    dict(build=cmd_build, verify=cmd_verify, decode=cmd_decode, score=cmd_score, crosscheck=cmd_crosscheck,
         **{'import-align': cmd_import_align})[a.cmd](a)


if __name__ == '__main__':
    main()
