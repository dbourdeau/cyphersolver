"""Count the words of reading_personal_letter.txt by the read bar: a word with any [...] mark is a hole; [..N ...]
counts N words. Row-end hyphens join a word split across rows; clear text in < > is left out."""
import os, re
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reading_personal_letter.txt')
lines = [l for l in open(p, encoding='utf-8').read().split('\n') if l.strip() and not l.startswith('#')]
body = ' '.join(l.split(':', 1)[1] for l in lines)
body = re.sub(r'<[^>]*>', '', body)
body = re.sub(r'-\s+', '', body)
words = re.findall(r'(?:\[[^\]]*\]|[^\s\[])+', body)
tot = holes = 0; hl = []
for w in words:
    m = re.search(r'\[\.\.(\d+)', w)
    n = int(m.group(1)) if m else 1
    tot += n
    if '[' in w:
        holes += n; hl.append(w)
print('cipher words %d, holes %d, read %d = %.1f%%' % (tot, holes, tot - holes, 100.0 * (tot - holes) / tot))
print('holes: ' + ' '.join(hl))
