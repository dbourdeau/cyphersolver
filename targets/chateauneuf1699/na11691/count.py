"""Word counts of the readings. Plain word = sure; [?word] = probable; [...] = unresolved. An elision (j', qu') counts
as a word of its own, inside [?d'Orange] too, as in the first count of 22 Dec 2026. Run in this folder: python count.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
def count(name):
    out, page = {}, None
    text = (H / name).read_text(encoding='utf-8').split('## English')[0]
    for l in text.splitlines():
        if l.startswith('### '): page = l[4:]; out[page] = [0, 0, 0]
        elif l.startswith('- ') and page:
            for w in re.findall(r"\[\?[^\]]*\]|\[\.\.\.\]|[^\s\[\]']+'?", l[2:]):
                out[page][2 if w == '[...]' else 1 if w[0] == '[' else 0] += 1 + (w[0] == '[' and "'" in w)
    return out
for f in ('reading_0248_frozen_key.md', 'reading_1693-06-03.md', 'reading_1693-06-15.md'):
    c = count(f); tot = [sum(x) for x in zip(*c.values())]
    for k, v in [*c.items(), ('total', tot)]:
        n = sum(v); print(f, '|', k, '| sure', v[0], 'probable', v[1], 'unresolved', v[2], 'of', n,
                          '| sure %.1f%%, sure+probable %.1f%%' % (100 * v[0] / n, 100 * (v[0] + v[1]) / n))
