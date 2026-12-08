import re, collections, sys
HIGH = set('et cum uino ana ad que ut i ii iii iiii iiiii iiiiii recipe reubarb(ari) anacardi agarici acacia mirra libani carpobalsami manipulos manipul(um) bono uncias'.split())
stats = collections.defaultdict(collections.Counter)
for row in open('work/read4_latin.txt', encoding='utf-8'):
    if not re.match(r'c18\d L\d', row): continue
    f = [x.strip() for x in row.split('|')]
    page = f[0].split()[0]
    rd = f[2]
    toks = re.findall(r'\[\.\.\]|\[8\]|\S+', rd.replace('[...]', ''))
    for t in toks:
        w = re.sub(r'[.,;:]+$', '', t)
        if not w or w in ('÷', '-'): continue
        if w.startswith('-') and len(w) == 1: continue
        if w in ('[..]', '[8]') or w.startswith('[..]'):
            stats[page]['unread'] += 1
        elif '{LM}' in w:
            stats[page]['LM'] += 1
        else:
            core = re.sub(r'[?]', '', w).lower().strip('-')
            if core in ('ʒ', '℥'): stats[page]['high'] += 1
            elif core in HIGH: stats[page]['high'] += 1
            elif '?' in w or core in ('de', 'b', 'p(ro)', 'q(uod)', 'p(er)'): stats[page]['low'] += 1
            else: stats[page]['mid'] += 1
        stats[page]['total'] += 1
for p in sorted(stats):
    s = stats[p]
    rd = s['high'] + s['mid'] + s['LM']
    print(f"{p}: total {s['total']} / high {s['high']} / mid {s['mid']} / LM {s['LM']} / low-doubtful {s['low']} / unread {s['unread']}  -> read {rd} ({100*rd/s['total']:.0f}%), high+mid {100*(s['high']+s['mid'])/s['total']:.0f}%")
