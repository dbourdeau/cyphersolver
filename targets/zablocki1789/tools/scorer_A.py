"""scorer_A.py: mechanical scorer A for the Zablocki key test (FREEZE_v6.txt rules A1-A13, plus A14 additions).

Written 3 Dec 2026 by an AI agent (scorer side job). Not checked by a person. Run with python3 -I.

Usage:
  python3 -I scorer_A.py --key KEY.tsv --cipher CIPHER.txt --clear CLEAR.txt --name No205 --out OUTDIR
         [--glimpse '[s338]:2' ...] [--shuffles 5000] [--a7-shuffles 100] [--no-controls]

Inputs
  KEY.tsv     columns code, value, status (S/P/T/N, optional I) as in key_v6.tsv.
  CIPHER.txt  one despatch. Lines 'label | tok tok ...' or bare tokens; '#' comments. A token is a group as written:
              '2770a' (letter under the group), '~2264' (straight underline), '2853?' (transcription doubt),
              '≈1234' or '1234{w}' (wavy underline, A10). The align_v6_pairs.txt format ('code=value/conf') is accepted;
              the values in it are IGNORED.
  CLEAR.txt   clear copy; '[...]' lines are page markers, '#' lines comments, '[...]' spans inside a line are dropped.
Outputs (OUTDIR/<name>_*): ledger.tsv (one row per group, headline S+P strict and S+P+T strict), figures.json
  (every line of A5 x A6 x A9/A11 x A12 x A1 fallback x A10), controls.json (A7 and A14a), report.txt (R, K, 65% line).

Choices that the rules leave open, made here before any held-out page is scored:
  - A4 tie-break: among chains with the most matched characters, the one with the most hit groups is taken.
    The ledger's chain is recovered by backtracking from the end, matching a group when a match keeps the optimum,
    and taking the occurrence that ends latest.
  - A6 "without short values": groups whose value in the class in use normalises to one or two letters are left out
    of numerator and denominators (as A8 'left out' is read), and are not aligned.
  - A11: the cut point is the earliest 3381 that is followed by fewer than 12 scored (non-stop) groups.
  - A9 second line: groups before the first hit of that line's own alignment, at most 8, are left out.
  - A12: the groups that fall out are those between the last hit ending before and the first hit starting after each
    removed span, in the same line's alignment on the WHOLE clear copy; the remaining groups are then aligned on the
    stream with the removed lines blanked out ('#', which no value can match). Character coverage then counts only
    the characters left in the stream. Pages are named by their marker line in the clear copy ('[s338]:2').
  - A10: a wavy underline is written '≈1234' or '1234{w}' in the cipher file; the 'out' variant leaves those groups out.
  - A5 pooled figures: pool_A.py adds the counts of several despatches' figures.json files (R and K never pooled).
  - Shuffles (A7, A14a): values are permuted among ALL key codes of the same status (S among S, P among P, T among T,
    I among I), in key-file order, with random.Random(seed), statuses in that order, one shuffle after another.
    Ciphertext shuffles permute the order of the scored (non-stop) groups with random.Random(seed).shuffle.
    Rank = 1 + number of shuffles scoring at least the real figure (ties count against the real key).
"""
import argparse
import json
import os
import random
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zcommon import PUNCT, norm_text, parse_cipher_file, read_clear, read_key  # noqa: E402

BIG = 1 << 13          # score = chars * BIG + hits (hits < 8192)
LINE_65 = 0.65         # the 65% line for R (A14b)
A7_SEED = 20261203     # A7: "python random.seed(20261203), 100 shuffles"
A14_SEEDS = (20261112, 7)


# ----------------------------------------------------------------------------------------------------------------
# A1 Lookup: "each cipher group is looked up by its exact code, letter included (2770a is not 2770). A lettered group
#  missing from the key counts as no value. A second line reports the score with fallback to the bare number; it is
#  never the headline."
# A13: "Transcription doubts on the held-out pages (group ending in ?) count as no value."
# ----------------------------------------------------------------------------------------------------------------
def lookup(key, g, fallback=False):
    """Returns (status, value, how). status '' = missing from key."""
    if g['unsure']:
        return ('', None, 'unsure(A13)')
    row = key.get(g['code'])
    how = 'exact'
    if row is None and fallback and g['code'][-1].isalpha():
        row = key.get(g['code'].rstrip('abcdefghijklmnopqrstuvwxyz'))
        how = 'fallback-bare(A1 second line)'
    if row is None:
        return ('', None, 'missing')
    v = row['value']
    if row['status'] == 'N' or v in ('?', ''):
        return ('N', None, how)
    return (row['status'], v, how)


# ----------------------------------------------------------------------------------------------------------------
# A4 Match: "one monotone alignment per despatch by dynamic programming: each valued group may be matched to one
#  contiguous, non-overlapping occurrence of its normalised value in the stream, in cipher order, maximising matched
#  characters. A group in the best chain is a hit."
# ----------------------------------------------------------------------------------------------------------------
class Stream:
    def __init__(self, text):
        self.text = text
        self.L = len(text)
        self.n_chars = sum(1 for c in text if c != '#')   # '#' marks removed (A12) characters
        self._occ = {}

    def occ(self, nv):
        r = self._occ.get(nv)
        if r is None:
            r = np.array([m.start() for m in re.finditer('(?=%s)' % re.escape(nv), self.text)], dtype=np.int64)
            self._occ[nv] = r
        return r


def align(stream, nvals, keep=False):
    """nvals: list of normalised values ('' or None = not aligned). Returns (chars, hits, gs or None)."""
    g = np.zeros(stream.L + 1, dtype=np.int64)
    gs = [g] if keep else None
    for nv in nvals:
        if nv:
            st = stream.occ(nv)
            if len(st):
                n = len(nv)
                new = g.copy()
                np.maximum.at(new, st + n, g[st] + (n * BIG + 1))
                np.maximum.accumulate(new, out=new)
                g = new
        if keep:
            gs.append(g)
    best = int(g[-1])
    return best // BIG, best % BIG, gs


def backtrack(stream, nvals, gs):
    """Returns list of (start, end) or None per group."""
    res = [None] * len(nvals)
    j = stream.L
    for i in range(len(nvals) - 1, -1, -1):
        cur = gs[i + 1][j]
        nv = nvals[i]
        if nv:
            st = stream.occ(nv)
            if len(st):
                n = len(nv)
                ends = st + n
                ok = (ends <= j) & (gs[i][st] + (n * BIG + 1) == cur)
                idx = np.nonzero(ok)[0]
                if len(idx):
                    s = int(st[idx[-1]])
                    res[i] = (s, s + n)
                    j = s
                    continue
        # skip: gs[i][j] must equal cur
        assert gs[i][j] == cur, 'backtrack inconsistency'
    return res


# ----------------------------------------------------------------------------------------------------------------
# Scoring of one line
# ----------------------------------------------------------------------------------------------------------------
CLASSES = {'SP': ('S', 'P'), 'SPT': ('S', 'P', 'T'), 'SPI': ('S', 'P', 'I')}


def score_line(groups, key, stream, cls='SP', short=True, fallback=False, trim=False, exclude_wavy=False,
               removed_span=None, want_ledger=False, full_stream=None):
    """groups: scored (non-stop) cipher groups in order, each with 'cut_a11' flag.
    Returns dict of counts and figures (+ ledger rows)."""
    allowed = CLASSES[cls]
    rows = []
    for g in groups:
        if exclude_wavy and g.get('wavy'):
            continue                       # A10: wavy-underlined groups left out in the 'out' variant
        if trim and g['cut_a11']:
            continue                       # A11 second line
        st, v, how = lookup(key, g, fallback)
        nv = norm_text(v) if v else ''
        valued = st in allowed and bool(nv)
        if not short and valued and len(nv) <= 2:
            continue                       # A6 'without' line: short-valued groups left out entirely
        rows.append({'g': g, 'status': st, 'value': v, 'nv': nv if valued else '', 'valued': valued, 'how': how})
    # A12 netting: "cipher groups whose only possible match lay in the removed lines then fall out of the denominator
    #  (groups between the last hit before and the first hit after the removed span)". The hits before and after are
    #  taken from this line's alignment on the WHOLE clear copy; the groups between them are left out; the rest are
    #  then aligned on the stream with the lines removed.
    n_a12_out = 0
    if removed_span:
        nv_full = [r['nv'] for r in rows]
        _, _, gsf = align(full_stream, nv_full, keep=True)
        spf = backtrack(full_stream, nv_full, gsf)
        keep = [True] * len(rows)
        for (a, b) in removed_span:
            before = [i for i, sp in enumerate(spf) if sp and sp[1] <= a]
            after = [i for i, sp in enumerate(spf) if sp and sp[0] >= b]
            lo = before[-1] if before else -1
            hi = after[0] if after else len(rows)
            for i in range(lo + 1, hi):
                keep[i] = False
        n_a12_out = keep.count(False)
        rows = [r for r, k in zip(rows, keep) if k]
    nvals = [r['nv'] for r in rows]
    chars, hits, gs = align(stream, nvals, keep=True)
    spans = backtrack(stream, nvals, gs)
    for r, sp in zip(rows, spans):
        r['span'] = sp
        r['hit'] = sp is not None
    # A9 second line: "leaves out the groups before the first hit, at most 8 groups"
    n_pre_cut = 0
    if trim:
        first = next((i for i, r in enumerate(rows) if r['hit']), None)
        if first is not None:
            n_pre_cut = min(first, 8)
            rows = rows[n_pre_cut:]
    n_all = len(rows)
    n_val = sum(1 for r in rows if r['valued'])
    n_hit = sum(1 for r in rows if r['hit'])
    m_chars = sum(r['span'][1] - r['span'][0] for r in rows if r['hit'])
    per_status = {}
    for s in ('S', 'P', 'T', 'I'):
        vs = [r for r in rows if r['valued'] and r['status'] == s]
        if vs:
            h = sum(1 for r in vs if r['hit'])
            per_status[s] = {'valued': len(vs), 'hits': h, 'precision': round(h / len(vs), 4)}
    out = {
        'groups_scored': n_all, 'groups_valued': n_val, 'hits': n_hit, 'matched_chars': m_chars,
        'stream_chars': stream.n_chars,
        # A5 (a)-(d)
        'precision': round(n_hit / n_val, 4) if n_val else None,
        'group_coverage': round(n_val / n_all, 4) if n_all else None,
        'hit_rate': round(n_hit / n_all, 4) if n_all else None,
        'char_coverage': round(m_chars / stream.n_chars, 4) if stream.n_chars else None,
        'per_status': per_status, 'a9_groups_left_out': n_pre_cut, 'a12_groups_left_out': n_a12_out,
    }
    if want_ledger:
        out['ledger'] = rows
    return out


# ----------------------------------------------------------------------------------------------------------------
# Fast scorers for controls (strict lines only, no backtracking)
# ----------------------------------------------------------------------------------------------------------------
def fast_vals(groups, keymap, allowed, short):
    """keymap: code -> (status, nv). Returns (nvals for alignment, n_all, n_val)."""
    nvals = []
    n_val = 0
    for g in groups:
        if g['unsure']:
            nvals.append('')
            continue
        sv = keymap.get(g['code'])
        if sv is None or sv[0] not in allowed or not sv[1]:
            nvals.append('')
            continue
        if not short and len(sv[1]) <= 2:
            continue
        nvals.append(sv[1])
        n_val += 1
    return nvals, len(nvals), n_val


def control_figures(groups, keymap, stream):
    """K metric: S+P precision, short values left out (A7). R metric: S+P hit rate, strict, short values in (A5c)."""
    nv1, _, val1 = fast_vals(groups, keymap, ('S', 'P'), short=False)
    _, h1, _ = align(stream, nv1)
    nv2, all2, _ = fast_vals(groups, keymap, ('S', 'P'), short=True)
    _, h2, _ = align(stream, nv2)
    return (h1 / val1 if val1 else 0.0), (h2 / all2 if all2 else 0.0)


def make_keymap(key):
    return {c: (r['status'], norm_text(r['value']) if r['status'] != 'N' and r['value'] not in ('?', '') else '')
            for c, r in key.items()}


def shuffled_keymaps(key, seed, n):
    """A7 / A14a: 'key values shuffled among codes of the same status'."""
    rng = random.Random(seed)
    classes = {}
    for c, r in key.items():
        if r['status'] in ('S', 'P', 'T', 'I'):
            classes.setdefault(r['status'], []).append(c)
    base = make_keymap(key)
    for _ in range(n):
        km = dict(base)
        for s in ('S', 'P', 'T', 'I'):
            codes = classes.get(s, [])
            vals = [base[c][1] for c in codes]
            rng.shuffle(vals)
            for c, v in zip(codes, vals):
                km[c] = (s, v)
        yield km


def summarise(xs, real):
    xs = np.array(xs)
    return {'n': int(len(xs)), 'mean': round(float(xs.mean()), 4), 'max': round(float(xs.max()), 4),
            'p95': round(float(np.percentile(xs, 95)), 4), 'real': round(real, 4),
            'rank_of_real': int(1 + (xs >= real).sum()), 'of': int(len(xs) + 1)}


def run_controls(groups, key, stream, n_a14, n_a7, log=print):
    km = make_keymap(key)
    realK, realR = control_figures(groups, km, stream)
    res = {'metric_K': 'S+P precision, short values left out, strict (A7)',
           'metric_R': 'S+P hit rate, strict, short values in (A5c)', 'real_K': round(realK, 4), 'real_R': round(realR, 4)}
    # A7 as frozen: 100 key shuffles at seed 20261203
    ks, rs = [], []
    for kmap in shuffled_keymaps(key, A7_SEED, n_a7):
        k, r = control_figures(groups, kmap, stream)
        ks.append(k)
        rs.append(r)
    res['A7_key_shuffle_seed%d' % A7_SEED] = {'K': summarise(ks, realK), 'R': summarise(rs, realR)}
    log('  A7 %d key shuffles done' % n_a7)
    # A14a: 5,000 key shuffles within status class and 5,000 ciphertext shuffles, at each seed
    for seed in A14_SEEDS:
        ks, rs = [], []
        for kmap in shuffled_keymaps(key, seed, n_a14):
            k, r = control_figures(groups, kmap, stream)
            ks.append(k)
            rs.append(r)
        res['A14a_key_shuffle_seed%d' % seed] = {'K': summarise(ks, realK), 'R': summarise(rs, realR)}
        log('  A14a key shuffles seed %d done' % seed)
        rng = random.Random(seed)
        ks, rs = [], []
        order = list(groups)
        for _ in range(n_a14):
            rng.shuffle(order)
            k, r = control_figures(order, km, stream)
            ks.append(k)
            rs.append(r)
        res['A14a_cipher_shuffle_seed%d' % seed] = {'K': summarise(ks, realK), 'R': summarise(rs, realR)}
        log('  A14a ciphertext shuffles seed %d done' % seed)
    return res


# ----------------------------------------------------------------------------------------------------------------
def glimpse_spans(clear_path, specs):
    """A12: 'with the first two written lines of each of those pages removed from the stream'.
    specs: ['[s338]:2', ...] page-marker prefix and number of written lines. Returns (stream text with '#', spans)."""
    drop = set()
    _, pages = read_clear(clear_path)
    for spec in specs:
        pref, n = spec.rsplit(':', 1)
        hit = [m for m, _ in pages if m.startswith(pref)]
        if not hit:
            raise SystemExit('A12: page marker %r not found in clear copy' % pref)
        for i in range(1, int(n) + 1):
            drop.add((hit[0], i))
    # Build stream piecewise so the removed span positions are known.
    text = ''
    spans = []
    cur_start = None
    for marker, lines in pages:
        for i, l in enumerate(lines, 1):
            piece = norm_text(re.sub(r'\[[^\]]*\]', '', l))
            if (marker, i) in drop:
                if cur_start is None:
                    cur_start = len(text)
                text += '#' * len(piece)
            else:
                if cur_start is not None:
                    spans.append((cur_start, len(text)))
                    cur_start = None
                text += piece
    if cur_start is not None:
        spans.append((cur_start, len(text)))
    return text, spans


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--key', required=True)
    ap.add_argument('--cipher', required=True)
    ap.add_argument('--clear', required=True)
    ap.add_argument('--name', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--glimpse', action='append', default=[], help="A12 page marker prefix and lines, e.g. '[s338]:2'")
    ap.add_argument('--shuffles', type=int, default=5000, help='A14a shuffles per seed (default 5000)')
    ap.add_argument('--a7-shuffles', type=int, default=100)
    ap.add_argument('--no-controls', action='store_true')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)

    key = read_key(a.key)
    toks = parse_cipher_file(a.cipher)
    # A8: "codes 3373, 3374, 3375, 3377, 3378, 3380, 3381, 3382 (stops) and 3371, 3383 (paragraph marks) are left out of
    #  numerator and denominator and only counted."
    punct_counts = {}
    groups = []
    for t in toks:
        if t['code'] in PUNCT:
            punct_counts[t['code']] = punct_counts.get(t['code'], 0) + 1
            t['is_punct'] = True
        else:
            groups.append(t)
    # A11: "the second line (with A9) leaves out everything after the last 3381 that is followed by fewer than 12 groups"
    cut_idx = None
    scored_after = 0
    idx_in_groups = []
    gi = 0
    for t in toks:
        idx_in_groups.append(gi)
        if not t.get('is_punct'):
            gi += 1
    for ti, t in enumerate(toks):
        if t['code'] == '3381' and (len(groups) - idx_in_groups[ti]) < 12:
            cut_idx = idx_in_groups[ti]
            scored_after = len(groups) - cut_idx
            break
    for i, g in enumerate(groups):
        g['cut_a11'] = cut_idx is not None and i >= cut_idx

    # A3: "decode values and clear copy are both lower-cased, accents stripped, apostrophes, hyphens, spaces and
    #  punctuation removed; the clear copy becomes one character stream per despatch"
    full_text, _ = read_clear(a.clear)
    streams = {'full': (Stream(full_text), None)}
    if a.glimpse:
        gtext, spans = glimpse_spans(a.clear, a.glimpse)
        assert gtext.replace('#', '') + '' != '' and len(gtext) == len(full_text), 'A12 stream length mismatch'
        streams['A12_netted'] = (Stream(gtext), spans)

    has_wavy = any(g.get('wavy') for g in groups)
    has_I = any(r['status'] == 'I' for r in key.values())
    # A2: "headline uses S and P values only. T values are scored in a separate line (S+P+T) and never mixed into the
    #  headline. N and missing = no value."
    classes = ['SP', 'SPT'] + (['SPI'] if has_I else [])
    figures = []
    for sname, (stream, spans) in streams.items():
        for cls in classes:
            for trim in (False, True):              # A9 / A11 strict and second line
                for fb in ((False, True) if cls == 'SP' else (False,)):   # A1 fallback line
                    for wavy_out in ((False, True) if has_wavy else (False,)):  # A10
                        for short in (True, False):  # A6 with and without short values
                            r = score_line(groups, key, stream, cls, short, fb, trim, wavy_out, spans, full_stream=streams['full'][0])
                            r.update(stream=sname, cls=cls, trim='A9+A11 second line' if trim else 'strict',
                                     fallback=fb, wavy='out' if wavy_out else 'in', short='with' if short else 'without')
                            figures.append(r)

    def find(**kw):
        for f in figures:
            if all(f[k] == v for k, v in kw.items()):
                return f
    head = find(stream='full', cls='SP', trim='strict', fallback=False, wavy='in', short='with')
    head_ns = find(stream='full', cls='SP', trim='strict', fallback=False, wavy='in', short='without')

    # Ledger: headline S+P strict, with the S+P+T strict alignment alongside
    led_sp = score_line(groups, key, streams['full'][0], 'SP', True, False, False, False, None, want_ledger=True)['ledger']
    led_spt = score_line(groups, key, streams['full'][0], 'SPT', True, False, False, False, None, want_ledger=True)['ledger']
    spt_by_id = {id(r['g']): r for r in led_spt}
    txt = streams['full'][0].text
    with open(os.path.join(a.out, a.name + '_ledger.tsv'), 'w', encoding='utf-8') as f:
        f.write('# Ledger for %s. outcome (headline S+P strict): S = hit, E = valued (S/P) but not matched, N = no S/P value.\n' % a.name)
        f.write('# key=%s cipher=%s clear=%s\n' % (a.key, a.cipher, a.clear))
        f.write('i\tline\tpos\tgroup\tunderline\tunsure\tstatus\tvalue\tnorm\toutcome_SP\tspan_SP\ttext_SP\toutcome_SPT\tspan_SPT\ta11_cut\n')
        k = 0
        for t in toks:
            if t.get('is_punct'):
                f.write('-\t%s\t%d\t%s\t\t\tpunct(A8)\t\t\t-\t\t\t-\t\t\n' % (t['line'], t['pos'], t['code']))
                continue
            r = led_sp[k]
            r2 = spt_by_id[id(r['g'])]
            g = r['g']
            o1 = 'S' if r['hit'] else ('E' if r['valued'] else 'N')
            o2 = 'S' if r2['hit'] else ('E' if r2['valued'] else 'N')
            f.write('%d\t%s\t%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' % (
                k + 1, g['line'], g['pos'], g['code'], '~' if g['underline'] else ('wavy' if g.get('wavy') else ''),
                '?' if g['unsure'] else '', r['status'] or 'missing', r['value'] or '', norm_text(r['value']) if r['value'] else '',
                o1, '%d-%d' % r['span'] if r['span'] else '', txt[r['span'][0]:r['span'][1]] if r['span'] else '',
                o2, '%d-%d' % r2['span'] if r2['span'] else '', 'cut' if g['cut_a11'] else ''))
            k += 1

    controls = None
    if not a.no_controls:
        print('controls for %s: A7 %d, A14a %d per seed' % (a.name, a.a7_shuffles, a.shuffles))
        controls = run_controls(groups, key, streams['full'][0], a.shuffles, a.a7_shuffles)
        with open(os.path.join(a.out, a.name + '_controls.json'), 'w', encoding='utf-8') as f:
            json.dump(controls, f, indent=1)

    # Named outputs (A14b)
    R = head['hit_rate']
    K = None
    if controls:
        a7max = controls['A7_key_shuffle_seed%d' % A7_SEED]['K']['max']
        prec = head_ns['precision']
        K = {'rule': 'A7: S+P precision (short values left out) >= 0.80 and above the shuffle maximum',
             'precision_short_out': prec, 'A7_shuffle_max': a7max,
             'verdict': 'key carries over' if (prec is not None and prec >= 0.80 and prec > a7max) else 'not shown',
             'A14a_extra': {k: {'K_max': v['K']['max'], 'K_rank': '%d/%d' % (v['K']['rank_of_real'], v['K']['of'])}
                            for k, v in controls.items() if k.startswith('A14a')}}
    named = {'despatch': a.name,
             'R': {'definition': 'A5(c) hit rate, S+P only, strict (preamble and closing kept), short values in, '
                                 'whole clear copy, exact lookup; per despatch, never pooled',
                   'value': R, 'line_65': LINE_65, 'meets_65': (R is not None and R >= LINE_65),
                   'hits': head['hits'], 'groups': head['groups_scored']},
             'K': K,
             'class_I': ({'definition': 'S+P+I, reported separately, never in R',
                          'lines': [f for f in figures if f['cls'] == 'SPI' and f['stream'] == 'full' and f['trim'] == 'strict']}
                         if has_I else 'no class I values in this key: line not produced'),
             'A8_punctuation_counted': punct_counts, 'A11_cut_after_group': cut_idx, 'A11_groups_after_cut': scored_after,
             'A10_wavy_groups': sum(1 for g in groups if g.get('wavy')),
             'A13_unsure_groups': sum(1 for g in groups if g['unsure'])}
    if 'A12_netted' in streams:
        hn = find(stream='A12_netted', cls='SP', trim='strict', fallback=False, wavy='in', short='with')
        named['R_A12_netted'] = {'value': hn['hit_rate'], 'hits': hn['hits'], 'groups': hn['groups_scored'],
                                 'meets_65': hn['hit_rate'] is not None and hn['hit_rate'] >= LINE_65}
    with open(os.path.join(a.out, a.name + '_figures.json'), 'w', encoding='utf-8') as f:
        json.dump({'named': named, 'figures': figures,
                   'inputs': {'key': a.key, 'cipher': a.cipher, 'clear': a.clear, 'glimpse': a.glimpse}}, f, indent=1)

    # Text report
    L = []
    L.append('scorer A report: %s   (key %s; cipher %s; clear %s)' % (a.name, a.key, a.cipher, a.clear))
    L.append('groups: %d scored, %d stops/marks counted only %s; unsure %d; wavy %d; A11 cut leaves out %d at the end'
             % (len(groups), sum(punct_counts.values()), punct_counts, named['A13_unsure_groups'], named['A10_wavy_groups'], scored_after))
    L.append('')
    L.append('R (A5c hit rate, S+P, strict, per despatch, never pooled): %d / %d = %.1f%%   65%% line: %s'
             % (head['hits'], head['groups_scored'], 100 * R, 'MET' if R >= LINE_65 else 'NOT MET'))
    if 'R_A12_netted' in named:
        x = named['R_A12_netted']
        L.append('R with glimpsed lines removed (A12): %d / %d = %.1f%%   65%% line: %s'
                 % (x['hits'], x['groups'], 100 * x['value'], 'MET' if x['meets_65'] else 'NOT MET'))
    if K:
        L.append('K (A7): S+P precision, short values out = %.4f; A7 shuffle max = %.4f -> %s'
                 % (K['precision_short_out'], K['A7_shuffle_max'], K['verdict'].upper()))
    L.append('')
    L.append('%-11s %-5s %-19s %-3s %-5s %-7s | %5s %5s %5s %6s | %7s %7s %7s %7s' % (
        'stream', 'class', 'line', 'fb', 'wavy', 'short', 'all', 'val', 'hits', 'mchars', 'prec', 'gcov', 'hitrate', 'ccov'))
    for f_ in figures:
        def pc(x):
            return '   -   ' if x is None else '%6.1f%%' % (100 * x)
        L.append('%-11s %-5s %-19s %-3s %-5s %-7s | %5d %5d %5d %6d | %7s %7s %7s %7s' % (
            f_['stream'], f_['cls'], f_['trim'][:19], 'yes' if f_['fallback'] else 'no', f_['wavy'], f_['short'],
            f_['groups_scored'], f_['groups_valued'], f_['hits'], f_['matched_chars'],
            pc(f_['precision']), pc(f_['group_coverage']), pc(f_['hit_rate']), pc(f_['char_coverage'])))
    L.append('')
    L.append('per-status precision, headline line (S+P strict, short in): %s' % json.dumps(head['per_status']))
    spt = find(stream='full', cls='SPT', trim='strict', fallback=False, wavy='in', short='with')
    L.append('per-status precision, S+P+T strict, short in: %s' % json.dumps(spt['per_status']))
    if controls:
        L.append('')
        L.append('controls (K = S+P precision short out; R = S+P hit rate strict): mean / max / p95 / rank of real')
        for k, v in controls.items():
            if isinstance(v, dict):
                L.append('  %-34s K %.4f / %.4f / %.4f / %d of %d   R %.4f / %.4f / %.4f / %d of %d' % (
                    k, v['K']['mean'], v['K']['max'], v['K']['p95'], v['K']['rank_of_real'], v['K']['of'],
                    v['R']['mean'], v['R']['max'], v['R']['p95'], v['R']['rank_of_real'], v['R']['of']))
    if not has_I:
        L.append('class I: no I values in this key, line not produced (never part of R).')
    with open(os.path.join(a.out, a.name + '_report.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L[:8]))


if __name__ == '__main__':
    main()
