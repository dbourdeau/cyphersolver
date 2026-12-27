# Cipher words of the readings: sure, probable {..}, supplied [..], open. Usage: python3 -I -B compter_gloses.py READING_DIR [value ...]
# The values named are taken out of their braces before counting. Same rule as ../images-030-204/tools/compter_mots.py.
import re, sys
D, V = sys.argv[1], sys.argv[2:]
T = [0] * 4
def out(name, c):
    n = sum(c)
    print(name, n, 'sure', c[0], 'probable', c[1], 'supplied', c[2], 'open', c[3], 'share', int(1000 * c[0] / n) / 1000, 'with probable', int(1000 * (c[0] + c[1]) / n) / 1000)
for f in ('4jan1726', '7jan1726', '9jan1726', '12jan1726', 'no29', '12mar1726'):
    s = open(f'{D}/wien160-{f}.md', encoding='utf-8').read().split('\n', 4)[4]
    for v in V:
        s = s.replace('{' + v + '}', v)
    c = [0] * 4
    for b in re.findall(r'\*\*([^*]+)\*\*', s):
        for w in b.split():
            if re.search(r'\w', w):
                c[3 if '‹' in w else 2 if '[' in w else 1 if '{' in w else 0] += 1
    out(f, c)
    T = [a + b for a, b in zip(T, c)]
out('together', T)
