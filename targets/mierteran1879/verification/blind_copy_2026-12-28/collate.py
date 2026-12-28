"""Collate the blind copy of 28 Dec 2026 with the other copies of the four telegrams, group by group.

usage: python collate.py [--without-b1228c] [--without-b1228d] [ISSUE_3198_BODY_JSON ISSUE_3198_COMMENTS_JSON] > collation.txt
       (--without-b1228c --without-b1228d gives the recount of COLLATION.md; --without-b1228d alone that of COLLATION3.md)

Copies (each made without sight of the others, except v2, which is the frozen copy with AI re-reads):
  frozen  ../../transcription.txt (22 Dec 2026, hashed)
  v2      ../../transcription_v2.txt (the counted copy; reference for the alignment, not an independent vote)
  mlc     marcelolacanna's transcription in the body of issue #3198 (22 Dec 2026), all four telegrams; made with
          the key and an AI assistant, decryption interleaved: compared, not a vote
  tc      twocool's transcription frozen before seeing issue #3198 (comment on #3198, 23 Dec 2026), T1 T2 T4
          only (its T3 stops after five lines and is not used); frozen together with the key: compared, not a vote
  w4024   the blind copy of issue #4024 (../blind_copy_4024/, 25 Dec 2026)
  b1228   this blind copy (28 Dec 2026)
  b1228c  a further blind copy (../blind_copy3_2026-12-28/, 28 Dec 2026, same file format; COLLATION3.md there);
          a '#'-like mark before a group (p. 20 L15) is dropped and the group read as written
  b1228d  a fourth blind copy (../blind_copy4_2026-12-28/, 28 Dec 2026, same file format; COLLATION4.md there)
The two issue texts are read from the JSON files given (gh api repos/dbourdeau/cyphersolver/issues/3198 and
.../issues/3198/comments); without them mlc and tc are left out.

Each copy is reduced to its cipher groups (clear words dropped), with a doubt flag: '?' or a slash alternative
in b1228, frozen and mlc; an alternative with percentages in w4024 ('!' blot and '~' pencil line are not doubts).
Each copy is aligned with v2 by a global alignment (match 3, one figure in common 1, else -2, gap -3).
A gap counts as the reading '-' (no group there), except where mlc leaves out a group the frozen copy marks as
struck (mlc drops struck groups) and where a copy records the group in a note (NOTED_GAPS).

Rule of 28 Dec 2026: a place where the copies differ is settled when at least two independent copies agree
undoubted and no other reading has as many undoubted copies; a place that only one voting copy reads without
doubt, and no voting copy reads otherwise without doubt, also counts (marked '*'). v2 does not vote. mlc and tc were made with the key
or the decode in hand (session decision of 28 Dec 2026, after the claims review): they are printed for comparison
but do not vote (VOTERS). The person's figures for six words of T3 (Joshua Farrow, issue #4024) are added by hand
in COLLATION.md, not here.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
TELS = ['T1', 'T2', 'T3', 'T4']
# gaps that are not readings: the copy records the group in a note (T3 p. 29, the 65 written above the line in Jefatura)
NOTED_GAPS = {('T3', 548): ('frozen', 'b1228', 'b1228c', 'b1228d')}
# copies that vote; mlc and tc were made with the key in hand and are compared only
VOTERS = ('frozen', 'w4024', 'b1228', 'b1228c', 'b1228d')


def G(fig, doubt=False):
    return {'f': fig, 'd': doubt}


def key():
    k = {}
    for line in open(os.path.join(ROOT, 'key_K2.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        a, b = line.rstrip('\n').split('\t')[:2]
        k[a] = b
    return k


def parse_repo(path):
    """frozen / v2 notation; returns {T: [(line_no, group)]}"""
    out, cur, ln = {}, None, 0
    for raw in open(path, encoding='utf-8'):
        line = raw.split('#')[0].strip()
        m = re.match(r'@(\w+)', line)
        if m:
            cur = m.group(1) if m.group(1) in TELS else None
            ln = 0
            if cur:
                out[cur] = []
            continue
        if not cur or not line:
            continue
        ln += 1
        for t in re.sub(r'\{[^}]*\}', ' ', line).split():
            if t in ('=',) or t.startswith('('):
                continue
            struck = t.startswith('[') or t.endswith('^')
            t = t.strip('[]').rstrip('^')
            if t == '??':
                out[cur].append((ln, G('??', True)))
            elif re.match(r'^\d\??\??$|^\d\d\??$', t):
                g = G(t.rstrip('?'), t.endswith('?'))
                g['s'] = struck
                out[cur].append((ln, g))
    return out


def parse_b1228(folder=HERE):
    files = {'T1': '9925-p19-20.txt', 'T2': '9925-p21.txt', 'T4': '9925-p26-27.txt', 'T3': '9925-p28-30.txt'}
    out = {}
    for t, f in files.items():
        out[t] = []
        for raw in open(os.path.join(folder, f), encoding='utf-8'):
            m = re.match(r'L(\d+):(.*)', raw)
            if not m:
                continue
            ln, body = int(m.group(1)), re.sub(r'\[[^\]]*\]', ' ', m.group(2))
            for tok in body.split():
                for p in tok.split('.'):
                    p = p.strip(':=,')
                    if p.startswith('#'):
                        p = p.lstrip('#?')  # b1228c p. 20 L15: a mark before 38, not a figure doubt
                    if p == '??':
                        out[t].append((ln, G('??', True)))
                    elif re.match(r'^\d\d?(/\d\d?)?\??$', p):
                        fig = p.split('/')[0].rstrip('?')
                        out[t].append((ln, G(fig, '?' in p or '/' in p)))
    return out


def parse_w4024():
    files = {t: 'blind_%s.txt' % t for t in TELS}
    out = {}
    for t, f in files.items():
        out[t] = []
        for raw in open(os.path.join(HERE, '..', 'blind_copy_4024', f), encoding='utf-8'):
            m = re.match(r'p\d+ L(\d+): (.*)', raw)
            if not m or 'sig' in raw[:9]:
                continue
            for tok in m.group(2).split():
                if tok.startswith('<') or tok in ('|', '=', ':', ',', '#'):
                    continue
                if tok == '[??]':
                    out[t].append((raw[:7], G('??', True)))
                    continue
                mm = re.match(r'^(\d\d?)', tok)
                if mm:
                    out[t].append((raw[:7], G(mm.group(1), '/' in tok)))
    return out


def parse_mlc(body):
    out, cur = {}, None
    for line in body.splitlines():
        m = re.match(r'### Telegram (\d)', line)
        if m:
            cur = 'T' + m.group(1)
            out.setdefault(cur, [])
            ln = len(out[cur])
            continue
        if line.startswith('### Reading'):
            cur = None
        if cur and line.startswith('C: '):
            for tok in line[3:].split():
                if tok == 'x?':
                    out[cur].append(('', G('??', True)))
                elif re.match(r'^\d\d?\??$', tok):
                    out[cur].append(('', G(tok.rstrip('?'), tok.endswith('?'))))
    return out


def parse_tc(comment):
    out = {}
    m = {'A': 'T1', 'B': 'T2', 'C': 'T4'}
    for line in comment.splitlines():
        mm = re.match(r'^([ABC])(\d\d): (.*)', line)
        if not mm or mm.group(2) == '00':
            continue
        t = m[mm.group(1)]
        body = re.sub(r'\[[^\]]*\]', ' ', mm.group(3))
        for tok in body.split():
            if re.match(r'^\d\d?\??$', tok):
                fig = tok.rstrip('?')
                out.setdefault(t, []).append((mm.group(1) + mm.group(2), G(fig, tok.endswith('?'))))
    return out


def score(a, b):
    if a == b:
        return 3
    if len(a) == 2 and len(b) == 2 and (a[0] == b[0] or a[1] == b[1]):
        return 1
    return -2


def align(ref, oth):
    """global alignment of two figure lists; returns list of (i or None, j or None)"""
    n, m = len(ref), len(oth)
    GAP = -3
    S = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        S[i][0] = i * GAP
    for j in range(1, m + 1):
        S[0][j] = j * GAP
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            S[i][j] = max(S[i - 1][j - 1] + score(ref[i - 1], oth[j - 1]), S[i - 1][j] + GAP, S[i][j - 1] + GAP)
    i, j, path = n, m, []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and S[i][j] == S[i - 1][j - 1] + score(ref[i - 1], oth[j - 1]):
            path.append((i - 1, j - 1)); i -= 1; j -= 1
        elif i > 0 and S[i][j] == S[i - 1][j] + GAP:
            path.append((i - 1, None)); i -= 1
        else:
            path.append((None, j - 1)); j -= 1
    return path[::-1]


def main():
    k = key()
    copies = {'frozen': parse_repo(os.path.join(ROOT, 'transcription.txt')),
              'w4024': parse_w4024(), 'b1228': parse_b1228()}
    args = sys.argv[1:]
    if '--without-b1228c' in args:
        args.remove('--without-b1228c')
    else:
        copies['b1228c'] = parse_b1228(os.path.join(HERE, '..', 'blind_copy3_2026-12-28'))
    if '--without-b1228d' in args:
        args.remove('--without-b1228d')
    else:
        copies['b1228d'] = parse_b1228(os.path.join(HERE, '..', 'blind_copy4_2026-12-28'))
    if len(args) > 1:
        copies['mlc'] = parse_mlc(json.load(open(args[0], encoding='utf-8'))['body'])
        copies['tc'] = parse_tc(json.load(open(args[1], encoding='utf-8'))[0]['body'])
    v2 = parse_repo(os.path.join(ROOT, 'transcription_v2.txt'))
    order = ['frozen', 'mlc', 'tc', 'w4024', 'b1228', 'b1228c', 'b1228d']
    order = [c for c in order if c in copies]
    total = {'agree': 0, 'differ': 0, 'doubted': 0}
    pair = {c: [0, 0] for c in order}
    for t in TELS:
        ref = [g['f'] for _, g in v2[t]]
        # columns keyed by (ref index, insertion rank)
        cols = {}
        for c in order:
            if t not in copies[c]:
                continue
            oth = copies[c][t]
            path = align(ref, [g['f'] for _, g in oth])
            last, ins = -1, 0
            for i, j in path:
                if i is not None:
                    last, ins = i, 0
                    cols.setdefault((i, 0), {})[c] = oth[j][1] if j is not None else G('-')
                else:
                    ins += 1
                    cols.setdefault((last, ins), {})[c] = oth[j][1]
        # copies present for this telegram fill insertion columns with '-'
        present = [c for c in order if t in copies[c]]
        for key_, d in cols.items():
            for c in present:
                d.setdefault(c, G('-'))
        fpath = align(ref, [g['f'] for _, g in copies['frozen'][t]])
        frozen_struck = {i: copies['frozen'][t][j][1].get('s') for i, j in fpath if i is not None and j is not None}
        counts = {'agree': 0, 'differ': 0, 'doubted': 0}
        print('== %s: %d groups in v2; copies %s' % (t, len(ref), ' '.join(present)))
        for (i, ins) in sorted(cols):
            d = cols[(i, ins)]
            vf = ref[i] if ins == 0 else '-'
            vline = v2[t][i][0] if i >= 0 else 0
            figs = set(g['f'] for g in d.values())
            und, vote = {}, {}
            for c, g in d.items():
                if g['f'] == '-' and c == 'mlc' and ins == 0 and frozen_struck.get(i):
                    continue  # mlc leaves out the struck groups: no reading
                if g['f'] == '-' and c in NOTED_GAPS.get((t, i + 1), ()):
                    continue  # the copy records the group in a note, not in the line
                if not g['d']:
                    und.setdefault(g['f'], []).append(c)
                    if c in VOTERS:
                        vote.setdefault(g['f'], []).append(c)
            dbt = any(g['d'] for g in d.values())
            if len(figs) == 1 and not dbt and vf in figs:
                counts['agree'] += 1
                continue
            # kind is judged on every copy (comparison); settled on the voting copies only
            kind = 'differ' if len(und) > 1 or (len(figs) > 1 and not dbt) or (vf not in figs and und) else 'doubted'
            counts[kind] += 1
            best = sorted(vote.items(), key=lambda x: -len(x[1]))
            settled = ''
            if best and len(best[0][1]) >= 2 and (len(best) == 1 or len(best[1][1]) < len(best[0][1])):
                settled = best[0][0]
            elif len(best) == 1:
                settled = best[0][0] + '*'  # one voting copy reads it without doubt and none reads otherwise
            ctx = ''.join(k.get(x, '·') for x in ref[max(0, i - 4):i]) + '[' + (k.get(vf, '?') if ins == 0 else '+') + ']' + ''.join(k.get(x, '·') for x in ref[i + 1:i + 5])
            print('  %-7s v2 line %2d grp %3d  v2=%-3s %s  %s  -> %s' % (
                kind, vline, i + 1, vf + ('+' * ins), ctx,
                ' '.join('%s=%s%s' % (c, d[c]['f'], '?' if d[c]['d'] else '') for c in present),
                ('settled %s (%s)' % (settled, k.get(settled.rstrip('*'), 'gap' if settled == '-' else 'not in key'))) if settled else 'not settled'))
        print('  %s: agree %d, differ %d, doubted %d' % (t, counts['agree'], counts['differ'], counts['doubted']))
        for c in present:
            if c == 'frozen':
                continue
            same = sum(1 for d in cols.values() if d[c]['f'] == d['frozen']['f'])
            pair[c][0] += same; pair[c][1] += len(cols)
            print('  %s: %s has the frozen copy\'s figures at %d of %d places' % (t, c, same, len(cols)))
        for x in total:
            total[x] += counts[x]
    print('== all: agree %d, differ %d, doubted %d' % (total['agree'], total['differ'], total['doubted']))
    for c in order:
        if c != 'frozen':
            print('== all: %s has the frozen copy\'s figures at %d of %d places' % (c, pair[c][0], pair[c][1]))


if __name__ == '__main__':
    main()
