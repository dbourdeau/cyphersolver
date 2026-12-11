# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# audit_judges_v1_1.py v1.1 5Dec2026: SIGNCHECK isolation audit by the prompt's own test (departure v1.1, Malcolm's option A).
# A run FAILS if it opened or named any path outside its own set folder (any tool, including shell commands), used a web
# tool, or wrote no ANSWERS.tsv. Shell use inside its own folder is listed (SHELL_INSIDE) but does not fail the run.
# A bare listing of a parent folder (ls of /home/claude or /home/claude/sj2_x, no file opened) is listed as PARENT_LIST.
# Run: python -I -B -X utf8 audit_judges_v1_1.py TASKDIR OUT.tsv
import json, os, re, sys
TD, OUT = sys.argv[1:3]
WEB = {'WebFetch', 'WebSearch'}
PATH = re.compile(r'(?:[A-Za-z]:)?[\/](?:home|Users|cb|tmp|Windows|Program Files)[^\s"\'|;&><)]*', re.I)
rows = []
for f in sorted(os.listdir(TD)):
    if not (f.startswith('agent-') and f.endswith('.jsonl')):
        continue
    folder, calls = None, []
    for line in open(os.path.join(TD, f), encoding='utf-8', errors='replace'):
        try:
            e = json.loads(line)
        except Exception:
            continue
        if not isinstance(e, dict):
            continue
        m = e.get('message') or {}
        c = m.get('content') if isinstance(m, dict) else None
        if folder is None and e.get('type') == 'user':
            t = c if isinstance(c, str) else ' '.join(x.get('text', '') for x in (c or []) if isinstance(x, dict))
            g = re.search(r'Work only with the files in (/home/claude/sj2_[abc]/set\d)', t)
            if g:
                folder = g.group(1)
        if isinstance(c, list):
            for x in c:
                if isinstance(x, dict) and x.get('type') == 'tool_use':
                    calls.append((x.get('name'), json.dumps(x.get('input', {}), ensure_ascii=False)))
    if folder is None:
        continue
    own = folder.lower()
    parents = {'/home/claude', '/home/claude/', folder.rsplit('/', 1)[0].lower(), folder.rsplit('/', 1)[0].lower() + '/'}
    fails, shell, plist = [], 0, []
    for n, inp in calls:
        if n in WEB:
            fails.append('WEB:' + n); continue
        if n in ('SubagentHandback',):
            continue
        for p in PATH.findall(inp.replace(chr(92)*2, '/').replace(chr(92), '/')):
            q = p.lower().rstrip('/').replace('c:/home', '/home')
            if q.startswith(own):
                continue
            if q in {x.rstrip('/') for x in parents}:
                plist.append('%s:%s' % (n, q)); continue
            fails.append('%s:%s' % (n, q[:100]))
        if n not in ('Read', 'Write'):
            shell += 1
    ans = os.path.exists('C:' + folder + '/ANSWERS.tsv')
    v = 'PASS' if not fails and ans else ('EMPTY' if not ans else 'FAIL')
    rows.append((folder, f, len(calls), shell, ans, v, ' | '.join(sorted(set(plist)))[:300], ' | '.join(sorted(set(fails)))[:300]))
with open(OUT, 'w', encoding='utf-8', newline='\n') as o:
    o.write('# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.\n')
    o.write('folder\ttranscript\ttool_calls\tnon_read_write_calls\tanswers\tverdict\tparent_listings\toutside_paths\n')
    for r in sorted(rows):
        o.write('\t'.join(map(str, r)) + '\n')
for r in sorted(rows):
    print(r[0], r[2], r[3], r[5], '|P:', r[6][:90], '|F:', r[7][:160])
