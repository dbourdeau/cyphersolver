# decode.py key.tsv copy.txt ... : value of every number, clear text in {}, struck-out matter left out; ° = value of grade C or D only, ? = no value
import sys, re
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit(): key[r[0]] = (r[1], r[2] == 'yes')
for f in sys.argv[2:]:
    print('==', f.split('/')[-1])
    for l in open(f, encoding='utf-8'):
        if l[0] == '#' or ':' not in l: continue
        p, l = l.rstrip('\n').split(':', 1)
        l = re.sub(r'\[x[^\]]*\]', ' ', l)
        out = []
        for part in re.split(r'(\{[^}]*\})', l):
            if part[:1] == '{': out.append(part); continue
            for t in part.split():
                if t in key: out.append(f'{t}={key[t][0]}' + ('' if key[t][1] else '°'))
                else: out.append(t + '=?')
        print(p + ':', ' '.join(out))
