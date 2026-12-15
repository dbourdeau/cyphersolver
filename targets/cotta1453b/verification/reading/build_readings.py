"""Build reading_<doc>.md from spec.txt: {..} = unread stretch (one # per decoded letter), [..] = marked emendation,
| = the next clear passage of that line, copied from the transcription."""
import re, sys, os
T = sys.argv[1]; spec = sys.argv[2]
clears = {}
for d in ('r5437', 'r5443', 'r5444', 'r5467'):
    for ln in open(os.path.join(T, f'transcription_{d}.txt')).read().splitlines():
        m = re.match(r'^(L\w+):(.*)$', ln)
        if m: clears[f'{d}.{m.group(1)}'] = re.findall(r'<clear>(.*?)</clear>', m.group(2))
lines = {}
for ln in open(spec).read().splitlines():
    lab, body = ln.split(':', 1); cl = list(clears.get(lab, []))
    body = re.sub(r'\{([^}]*)\}', lambda m: '#' * len(m.group(1)), body)
    out = []
    for ch in body:
        out.append(cl.pop(0).replace('[', '(').replace(']', ')') if ch == '|' and cl else ('' if ch == '|' else ch))
    lines[lab] = ' '.join(''.join(out).split())
head = {'r5437': 'R5437 (ASMi cart. 1597, DECODE R5437), Pietro Cotta, undated',
        'r5443': 'R5443 (ASMi cart. 1597, DECODE R5443), Pietro Cotta, undated; a copy of R5499 (cart. 1598)',
        'r5444': 'R5444 (ASMi cart. 1597, DECODE R5444), Pietro Cotta, undated',
        'r5467': 'R5467 (ASMi cart. 1597, DECODE R5467), Pietro Cotta, postscript, undated'}
for d, h in head.items():
    with open(os.path.join(T, f'reading_{d}.md'), 'w') as f:
        f.write(f'# Reading of {h}\n\nSpelling is the key\'s output; word division is ours. `#` marks an unread letter (one per decoded letter), `[x]` a letter we add or change. Clear text on the letter (including the null word bus) is copied as the blind reader read it, with its doubt marks in round brackets.\n\n')
        for lab in sorted(k for k in lines if k.startswith(d + '.')):
            f.write(f'{lab.split(".")[1]}: {lines[lab]}\n')
