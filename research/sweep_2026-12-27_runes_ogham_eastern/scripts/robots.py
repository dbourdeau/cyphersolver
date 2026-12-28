"""Fetch robots.txt for each host (2 s apart) and print the groups that name ClaudeBot, anthropic-ai, Claude-*, or '*'.

    python scripts/robots.py host [host ...]
"""
import re, sys, time, urllib.request, urllib.error
sys.stdout.reconfigure(encoding='utf-8')
BOTS = re.compile(r'^(\*|claude.*|anthropic.*)$', re.I)
for i, h in enumerate(sys.argv[1:]):
    if i: time.sleep(2)
    print('==', h)
    try:
        r = urllib.request.urlopen(urllib.request.Request(f'https://{h}/robots.txt', headers={'User-Agent': 'manuscript-research-script/1.0'}), timeout=30)
        t = r.read(200000).decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        print('  HTTP', e.code); continue
    except Exception as e:
        print('  error', e); continue
    if '<html' in t[:500].lower(): print('  (html page, no robots rules)'); continue
    agents, rules, last = [], {}, None
    for ln in t.splitlines():
        ln = ln.split('#')[0].strip()
        if ':' not in ln: continue
        k, v = [x.strip() for x in ln.split(':', 1)]; k = k.lower()
        if k == 'user-agent':
            if last != 'user-agent': agents = []
            agents.append(v)
        elif k in ('allow', 'disallow', 'crawl-delay'):
            for a in agents: rules.setdefault(a, []).append(f'{k}: {v}')
        last = k
    hit = {a: r for a, r in rules.items() if BOTS.match(a)}
    for a, r in hit.items(): print('  ', a, '|', '; '.join(r[:25]), '...' if len(r) > 25 else '')
    if not hit: print('  no group for * or Claude')
