"""Second round (6 Dec 2026): a third test on a ledger not used before, mssEC 24 (Fort Monroe, Received,
April-November 1862). Imports or_align.py and changes nothing in it.

  python round2.py test3 ITEMS PRINT key_1862_build_frozen.tsv FOUND.json [FOUND.json ...]
  python round2.py match24 ITEMS PRINT [KEY.tsv] > m24.json       (after the test: mssEC 24 added to the key)
  python round2.py key MATCH.json [...] > KEY.tsv                 (telegram copies counted once)
  python round2.py apply ITEMS KEY.tsv > decoded/mssEC15_applied.txt   (the ledger text with meanings in brackets)

FOUND.json are the match files of the four ledgers (build, held, undated): a mssEC 24 telegram printed at
the same place as one of theirs is a copy and is left out.

Rule (WORKLOG, written before the run):
  unit         every block between blank lines, 12 words or more, pages after Page [6]
  filling      E for the whole ledger (no dating)
  place        an occurrence of a code word of the key (filling E) in a unit found in print (0.6, plain alignment)
  hit          after the key's meanings are put in for all its code words and the unit is aligned again,
               every word of that meaning stands in a stretch that agrees with the print
  shuffled     the meanings shuffled among the same code words, the same places, aligned again; 100 times
"""
import difflib
import glob
import json
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import or_align as o

SKIP_PAGES = {'Front cover', 'Page [5]', 'Page [6]'}


def units(path):
    out = []
    for line in open(path, encoding='utf8'):
        p = json.loads(line)
        if p['pagetitle'] in SKIP_PAGES:
            continue
        for b in re.split(r'\n\s*\n', p['transc'].replace('\r', '')):
            tp = o.tokens(b)
            if len(tp) >= 12:
                out.append(dict(page=p['pagetitle'], tp=tp))
    return out


def hits(tp, window, key, fill='E'):
    """{ledger word index: True/False} for the key's code words, after substitution and alignment."""
    a, src = [], []
    for i, (orig, n) in enumerate(tp):
        c = o.code_of(orig, key, fill)
        if c:
            for m in o.tokens(key[c]):
                a.append(m[1]); src.append(i)
        else:
            a.append(n); src.append(None)
    res = {i: True for i in src if i is not None}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, window, autojunk=False).get_opcodes():
        if tag != 'equal':
            for k in range(i1, i2):
                if src[k] is not None:
                    res[src[k]] = False
    return res


def cmd_test3(items, printdir, keyfile, foundfiles):
    used = set()
    for f in foundfiles:
        for x in json.load(open(f)):
            if x.get('print') and x['share'] >= 0.6:
                for d in (-1, 0, 1):
                    used.add((x['print'], x['at'] // 200 + d))
    us = units(os.path.join(items, '2230.jsonl'))
    best = {}
    for f in sorted(glob.glob(os.path.join(printdir, '*.txt'))):
        pr = o.Print(f)
        for n, u in enumerate(us):
            w = [p[1] for p in u['tp']]
            s, v = pr.locate(w)
            if s is None or v < 3 or (n in best and best[n]['votes'] >= v):
                continue
            share, blocks, where = o.diff(u['tp'], pr, s)
            lo = max(0, s - 20)
            best[n] = dict(print=pr.name, at=s, votes=v, share=share,
                           window=pr.w[lo:min(len(pr.w), s + 140 + int(len(w) * 1.6))])
        del pr
    found = [(us[n], b) for n, b in sorted(best.items()) if b['share'] >= 0.6]
    fresh = [(u, b) for u, b in found if (b['print'], b['at'] // 200) not in used]
    print('units of 12 words or more: %d; found in print: %d; copies of telegrams of the four ledgers: %d; left: %d'
          % (len(us), len(found), len(found) - len(fresh), len(fresh)))
    for label, min_tel in (('entries on two or more telegrams (frozen column)', 2), ('whole table', 1)):
        key = {k: v for k, v in o.load_key(keyfile, min_tel).items() if k[0] == 'E'}
        places = [(n, i) for n, (u, b) in enumerate(fresh) for i, (orig, x) in enumerate(u['tp'])
                  if o.code_of(orig, key, 'E')]

        def run(k):
            got = 0
            for n, (u, b) in enumerate(fresh):
                h = hits(u['tp'], b['window'], k)
                got += sum(1 for (m, i) in places if m == n and h.get(i))
            return got
        real = run(key)
        rnd = random.Random(1862)
        codes, meanings = list(key), list(key.values())
        shuf = 0
        for _ in range(100):
            mm = meanings[:]
            rnd.shuffle(mm)
            shuf = max(shuf, run(dict(zip(codes, mm))))
        n = len(places)
        share, sshare = (real / n, shuf / n) if n else (0.0, 0.0)
        verdict = 'TOO FEW PLACES' if n < 20 else ('MET' if share >= 0.85 and share - sshare >= 0.5 else 'NOT MET')
        print('%s: E entries %d, places %d, hits %d, share %.3f, best shuffled %.3f -> %s'
              % (label, len(key), n, real, share, sshare, verdict))
        if min_tel == 2:
            for m, (u, b) in enumerate(fresh):
                h = hits(u['tp'], b['window'], key)
                for (mm, i) in places:
                    if mm == m and not h.get(i):
                        c = o.code_of(u['tp'][i][0], key, 'E')
                        print('  miss\t%s\t%s\t%s\t%s' % (c[1], key[c], u['page'], b['print']))


def cmd_match24(items, printdir, keyfile=None):
    """After test 3: mssEC 24 in the format `or_align.py key` reads, so that its telegrams add to the key.
    Filling E throughout; date [0, 0] (the ledger is not dated by the script)."""
    key = o.load_key(keyfile, 2) if keyfile else None
    us = units(os.path.join(items, '2230.jsonl'))
    best = {}
    for f in sorted(glob.glob(os.path.join(printdir, '*.txt'))):
        pr = o.Print(f)
        for n, u in enumerate(us):
            w = [p[1] for p in u['tp']]
            if key:
                w = [m[1] for orig, x in u['tp']
                     for m in (o.tokens(key[o.code_of(orig, key, 'E')]) if o.code_of(orig, key, 'E') else [(orig, x)])]
            s, v = pr.locate(w)
            if s is None or v < 3 or (n in best and best[n]['votes'] >= v):
                continue
            share, blocks, where = o.diff(u['tp'], pr, s, key, 'E')
            best[n] = dict(print=pr.name, at=s, filling='E', votes=v, share=round(share, 3), blocks=blocks,
                           words=[p[0] for p in u['tp']],
                           places={str(i): where.get(i, ('absent', [])) for i in range(len(u['tp']))})
        del pr
    out = []
    for n, u in enumerate(us):
        rec = dict(callid='mssEC 24', n=n, pages=[u['page']], date=[0, 0], nwords=len(u['tp']))
        rec.update(best.get(n, dict(print=None)))
        out.append(rec)
    json.dump(out, sys.stdout)


def cmd_key(matchfiles):
    """The key table as `or_align.py key` writes it, with a stricter count of telegrams: two witnesses
    that share a context string (the five words before and after a place) are the same telegram, whatever
    ledger or printed volume they come from. A telegram copied into two ledgers, or printed twice, counts once."""
    import collections
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    cands, by_ctx, literal, done = [], {}, collections.Counter(), set()
    for k, mf in enumerate(matchfiles):
        matches = json.load(open(mf))
        for x in matches:
            if x.get('print') and x['share'] >= 0.6 and (x['callid'], x['n']) not in done:
                done.add((x['callid'], x['n']))
                for i, w in enumerate(x['words']):
                    if x['places'].get(str(i), ('absent', []))[0] == 'equal':
                        literal[(x['filling'], w.lower())] += 1
        for code, m, tid, callid, month, ctx in o.candidates(matches):
            cands.append((code, m, tid, callid, month, ctx))
            find(tid)
            if ctx in by_ctx:
                parent[find(tid)] = find(by_ctx[ctx])
            else:
                by_ctx[ctx] = tid
    mean = collections.defaultdict(lambda: collections.defaultdict(set))
    seen = collections.defaultdict(set)
    for code, m, tid, callid, month, ctx in cands:
        base = (code[0], code[1][:-1])
        if code[1].endswith('s') and any(c[0] == base for c in cands):
            code = base
        mean[code][m].add((find(tid), ctx.split(' [ ] ')[1]))
        seen[code].add((callid, month))
    rows = []
    for code, c in mean.items():
        groups = o.merge_variants(collections.Counter({m: len(v) for m, v in c.items()}))
        top = groups[0][0]
        like = set().union(*[v for m, v in c.items()
                             if difflib.SequenceMatcher(None, o.letters(top), o.letters(m)).ratio() >= 0.8])
        ntel, nplace = len({t for t, right in like}), len(like)
        if literal[code] >= nplace:
            continue
        others = '; '.join('%s (%d)' % (o.DISPLAY.get(g[0], g[0]), g[1]) for g in groups[1:])
        where = ', '.join('%s months %s' % (cid, '/'.join(str(mo) for mo in sorted(m for c2, m in seen[code] if c2 == cid)))
                          for cid in sorted({c2 for c2, m in seen[code]}))
        rows.append((code[0], code[1], o.DISPLAY.get(top, top), ntel, nplace, literal[code], others, where))
    rows.sort(key=lambda r: (r[0], -r[3], r[1]))
    print('filling\tcode_word\tmeaning\ttelegrams\tplaces\tsame_word_in_print\tother_printed_words\tledgers')
    for r in rows:
        print('\t'.join(str(x) for x in r))


def load_table(path):
    """{(filling, code word): (meaning, telegrams)}"""
    t = {}
    for line in open(path, encoding='utf8'):
        f = line.rstrip('\n').split('\t')
        if len(f) > 3 and f[0] in ('A', 'E'):
            t[(f[0], f[1].lower())] = (f[2], int(f[3]))
    return t


def entry(t, fill, word):
    w = word.lower()
    for k in ((fill, w), (fill, w[:-1]) if w.endswith('s') else None):
        if k and k in t:
            return t[k]
    return None


def vote_filling(ws, t):
    """A, E or undecided: which filling's own entries (two or more telegrams; absent from the other
    filling or with another meaning there) occur more often among the words ws."""
    vote = {'A': 0, 'E': 0}
    for w in ws:
        ea, ee = entry(t, 'A', w), entry(t, 'E', w)
        if ea and ea[1] >= 2 and not (ee and ee[0] == ea[0]):
            vote['A'] += 1
        if ee and ee[1] >= 2 and not (ea and ea[0] == ee[0]):
            vote['E'] += 1
    if vote['A'] == vote['E']:
        return 'undecided'
    return 'A' if vote['A'] > vote['E'] else 'E'


def cmd_apply(items, keyfile, pointer='5126'):
    """The ledger text with the key's meanings in square brackets after the code words.

    Filling of a telegram: A in February and March; later, the filling whose own entries (two or more
    telegrams; absent from the other filling or with another meaning there) occur more often; otherwise
    undecided. Marks: Word[meaning] entry on two or more telegrams; Word[meaning ?] entry on one telegram
    (right about one time in three); in an undecided telegram Word[A: x / E: y ?] where the fillings differ
    and Word[x ?A] or Word[x ?E] where only one has the word."""
    t = load_table(keyfile)
    n_tel = n_mark = 0
    count = {'A': 0, 'E': 0, 'undecided': 0}
    for tel in o.telegrams(os.path.join(items, pointer + '.jsonl')):
        if tel['date'] and tel['part'] != 'undated' and tel['date'][0] <= 3:
            fill = 'A'
        else:
            fill = vote_filling(re.findall(r"[A-Za-z]+", tel['text']), t)
        marks = [0]

        def sub(m):
            w = m.group(0)
            ea, ee = entry(t, 'A', w), entry(t, 'E', w)
            if fill in ('A', 'E'):
                e = ea if fill == 'A' else ee
                if not e:
                    return w
                marks[0] += 1
                return '%s[%s%s]' % (w, e[0], '' if e[1] >= 2 else ' ?')
            if ea and ee:
                marks[0] += 1
                if ea[0] == ee[0]:
                    return '%s[%s%s]' % (w, ea[0], '' if max(ea[1], ee[1]) >= 2 else ' ?')
                return '%s[A: %s / E: %s ?]' % (w, ea[0], ee[0])
            if ea or ee:
                marks[0] += 1
                return '%s[%s ?%s]' % (w, (ea or ee)[0], 'A' if ea else 'E')
            return w
        text = re.sub(r"[A-Za-z]+", sub, tel['text'])
        n_tel += 1
        n_mark += marks[0]
        count[fill] += 1
        print('== %s #%d (filling %s)' % (tel['pages'][0], tel['n'], fill))
        print(text)
    sys.stderr.write('telegrams %d, marked words %d, fillings %s\n' % (n_tel, n_mark, count))


if __name__ == '__main__':
    if len(sys.argv) > 5 and sys.argv[1] == 'test3':
        cmd_test3(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5:])
    elif len(sys.argv) > 3 and sys.argv[1] == 'match24':
        cmd_match24(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    elif len(sys.argv) > 2 and sys.argv[1] == 'key':
        cmd_key(sys.argv[2:])
    elif len(sys.argv) > 3 and sys.argv[1] == 'apply':
        cmd_apply(sys.argv[2], sys.argv[3])
    else:
        print(__doc__)
