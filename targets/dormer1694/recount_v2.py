"""Strict count of the readings (only words the key gives count as read), and check of each plain word against the
mechanical decryption v2. Run from this folder: python recount_v2.py"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def text(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


def decoded(name):
    """decoded letters per view, clear text removed, line ends joined"""
    out = {}
    for line in text(name).splitlines():
        m = re.match(r'v(\d+)\.\S* (.*)', line)
        if m:
            s = re.sub(r'«[^»]*»?|^[^«]*»|#\d+', ' ', m.group(2))
            out[m.group(1)] = out.get(m.group(1), '') + re.sub(r'[^A-Z?…]', '', s)
    return out


def sections(name):
    for part in text(name).split('\n## ')[1:]:
        head, body = part.split('\n', 1)
        m = re.search(r'[Vv]iew (\d+)', head)
        if m:
            yield m.group(1), body.strip()


total = [0, 0]
for doc in ('slip', 'passages'):
    dec = decoded(f'decryption_{doc}_v2.txt')
    sub = [0, 0]
    for view, body in sections(f'reading_{doc}.md'):
        words = re.findall(r'\[[^\]]*\]|[A-Za-z]+', re.sub(r'«[^»]*»', ' ', body))
        holes = [w for w in words if w.startswith('[')]
        pos, missing = 0, []
        for w in words:
            if w.startswith('['):
                continue
            at = dec[view].find(w.upper(), pos)
            if at < 0:
                missing.append(w)
            else:
                pos = at + len(w)
        n, h = len(words), len(holes)
        sub[0] += n
        sub[1] += h
        ok = h <= max(2, 0.05 * n) if n < 40 else h <= 0.05 * n
        print(f'{doc} view {view}: {n} words, {h} holes, {100 * (n - h) / n:.1f}% {"read" if ok else "read in part"}'
              f'{" (floor)" if ok and h > 0.05 * n else ""}; plain words not in the decryption: {missing or "none"}')
        if holes:
            print('   holes:', ' '.join(holes))
    print(f'{doc}: {sub[0]} words, {sub[1]} holes, {100 * (sub[0] - sub[1]) / sub[0]:.1f}%')
    total[0] += sub[0]
    total[1] += sub[1]
print(f'all: {total[0]} words, {total[1]} holes, {100 * (total[0] - total[1]) / total[0]:.1f}%')
