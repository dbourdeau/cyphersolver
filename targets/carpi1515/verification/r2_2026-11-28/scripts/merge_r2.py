"""Round 2: merge A (coarse codes) with C's settlements into one settled transcription.
Base: A's lines (snap/A_col.tsv) for the letters named. For each row of DISAGREEMENTS.tsv:
  GROUP / SPLIT: the A groups listed are replaced by C's settled groups (gloss of the replaced A groups joined onto the
    first settled group, '>' on the rest);
  LINE_ONLY_A: the whole A line is replaced by C's settled groups;
  LINE_ONLY_B: added as a new line, unless C's note says it is the same line as an earlier row (then skipped);
  a settled '-' removes the groups.
Rows C did not settle: the A groups listed are DROPPED (marked in the drop list), so only groups on which A and B
agree, or which C settled on the image, are kept. This is the rule for the key letters; the held-out letter has
every row settled.
usage: merge_r2.py A_col.tsv DISAGREEMENTS.tsv SETTLED.tsv letters out.tsv"""
import csv, sys, re
a_p, d_p, s_p, letters, out = sys.argv[1], sys.argv[2], sys.argv[3], set(sys.argv[4].split(',')), sys.argv[5]
A = [r for r in csv.DictReader(open(a_p, encoding='utf8'), delimiter='\t') if r['letter'] in letters]
D = [d for d in csv.DictReader(open(d_p, encoding='utf8'), delimiter='\t') if d['letter'] in letters]
S = {r['n']: r for r in csv.DictReader(open(s_p, encoding='utf8'), delimiter='\t')}
repl = {}; extra = []; dropped = []; wholeline = {}
for d in D:
    s = S.get(d['n'])
    ga = d['grpA/grpB'].split('/')[0] if '/' in d['grpA/grpB'] else ''
    keys = [(d['letter'], d['image'], d['lineA'], g) for g in ga.split(',') if g]
    if not s or not s['settled'].strip():
        dropped.append(d['n'])
        if d['kind'] == 'LINE_ONLY_A': wholeline[(d['letter'], d['image'], d['lineA'])] = None
        for k in keys: repl[k] = None
        continue
    groups = [] if s['settled'].strip() == '-' else [g.strip() for g in s['settled'].split('|')]
    if d['kind'] == 'LINE_ONLY_B':
        if re.search(r'same line as row', s.get('note') or ''): continue
        extra.append((d, groups)); continue
    if d['kind'] == 'LINE_ONLY_A':
        wholeline[(d['letter'], d['image'], d['lineA'])] = groups; continue
    idx = {(r['letter'], r['image'], r['line'], r['grp']): r for r in A}
    repl[keys[0]] = (groups, ' '.join((idx[k]['gloss'] or '') for k in keys if k in idx and idx[k]['gloss'] != '>').strip())
    for k in keys[1:]: repl[k] = None
rows = []; done_lines = set()
for r in A:
    lk = (r['letter'], r['image'], r['line'])
    if lk in wholeline:
        if lk in done_lines: continue
        done_lines.add(lk); g = wholeline[lk]
        if g is None: continue
        gl = ' '.join((x['gloss'] or '') for x in A if (x['letter'], x['image'], x['line']) == lk and x['gloss'] != '>').strip()
        for i, s in enumerate(g): rows.append(dict(r, grp=str(i + 1), signs=s, gloss=gl if i == 0 else ('>' if gl else '')))
        continue
    k = lk + (r['grp'],)
    if k in repl:
        v = repl[k]
        if v is None: continue
        groups, gl = v
        for i, g in enumerate(groups):
            rows.append(dict(r, signs=g, gloss=gl if i == 0 else ('>' if gl else ''), grp=r['grp'] + ('.%d' % i if len(groups) > 1 else '')))
    else: rows.append(r)
for d, groups in extra:
    for i, g in enumerate(groups):
        rows.append({'letter': d['letter'], 'image': d['image'], 'line': 'B' + d['lineA'], 'y': d['yA'], 'grp': str(i + 1), 'signs': g, 'gloss': ''})
w = csv.DictWriter(open(out, 'w', encoding='utf8'), fieldnames=['letter', 'image', 'line', 'y', 'grp', 'signs', 'gloss'], delimiter='\t', extrasaction='ignore')
w.writeheader(); [w.writerow(r) for r in rows]
print('rows', len(rows), 'unsettled rows dropped:', len(dropped))
