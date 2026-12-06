# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.
# audit_judges.py v1.0 5Dec2026: isolation audit of SIGNCHECK judge subagent transcripts (DEPARTURE note item 2).
# For each transcript: the set folder named in its first prompt, every tool call (tool, path or command), and a verdict:
# OK (only Read/Write inside its folder, ANSWERS.tsv written) or STRUCK (any other tool, any path outside, or no answers).
# Run: python -I -B -X utf8 audit_judges.py TASKDIR OUT.tsv
import json, os, re, sys
TD, OUT = sys.argv[1:3]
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
        if not isinstance(m, dict):
            m = {}
        c = m.get('content')
        if folder is None and e.get('type') == 'user':
            t = c if isinstance(c, str) else ' '.join(x.get('text', '') for x in (c or []) if isinstance(x, dict))
            g = re.search(r'Work only with the files in (/home/claude/sj2_[abc]/set\d)', t)
            if g:
                folder = g.group(1)
        if isinstance(c, list):
            for x in c:
                if isinstance(x, dict) and x.get('type') == 'tool_use':
                    i = x.get('input', {})
                    calls.append((x.get('name'), i.get('file_path') or i.get('path') or i.get('command') or i.get('pattern') or ''))
    if folder is None:
        continue
    win = 'C:' + folder
    bad = []
    for n, p in calls:
        pn = p.replace(chr(92), '/')
        inside = pn.startswith(folder) or pn.lower().startswith(win.lower())
        if n not in ('Read', 'Write') or not inside:
            bad.append('%s:%s' % (n, ' '.join(p.split())[:120]))
    ans = os.path.exists(os.path.join(win, 'ANSWERS.tsv'))
    verdict = 'OK' if not bad and ans else 'STRUCK'
    rows.append((folder, f, len(calls), ans, verdict, ' | '.join(bad)))
with open(OUT, 'w', encoding='utf-8', newline='\n') as o:
    o.write('# AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.\n')
    o.write('folder\ttranscript\ttool_calls\tanswers\tverdict\toffending_calls\n')
    for r in sorted(rows):
        o.write('\t'.join(map(str, r)) + '\n')
for r in sorted(rows):
    print(r[0], r[2], r[3], r[4], r[5][:150])
