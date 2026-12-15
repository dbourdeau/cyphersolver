"""Parse B-files (gloses alignées) et A-files (nombres)."""
import re, unicodedata
def norm(w):
    w = w.lower().replace('ß','ss')
    w = unicodedata.normalize('NFD', w)
    w = ''.join(c for c in w if 'a' <= c <= 'z')
    return w.replace('y','i').replace('th','t').replace('ck','k').replace('c','k').replace('ff','f').replace('tz','z')
def parse_B(path):
    out = []  # (page, line, nums[list], word or None, flags)
    page = None
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('# v'): page = ln[2:].split()[0]; continue
        m = re.match(r'(L\d+):\s*(.*)', ln)
        if not m or page is None: continue
        for item in m.group(2).split('|'):
            item = item.strip()
            if '=>' not in item: continue
            a, b = item.split('=>', 1)
            nums = [t for t in a.split() if re.fullmatch(r'\d{1,3}\*?', t)]
            nums = [t.rstrip('*') for t in nums]
            b = b.strip()
            if not nums: continue
            if b in ('∅', ''): word = None
            else:
                word = b.lstrip('~').strip()
            out.append((page, m.group(1), nums, word, '~' in b or '{' in b))
    return out
def parse_A(path):
    out = {}
    page = None
    for ln in open(path, encoding='utf-8'):
        if ln.startswith('# v'): page = ln[2:].split()[0]; out[page] = []; continue
        m = re.match(r'(L\d+):\s*(.*)', ln)
        if m and page: out[page].append((m.group(1), m.group(2).split()))
    return out
