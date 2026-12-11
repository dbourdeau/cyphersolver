#!/usr/bin/env python3
"""R3-019 census of numeric (verse book-cipher) passages in Mazzini's Epistolario OCR.
Usage: python3 -I census.py <searchtext.txt> <pageindex.json> <vol_label>  -> TSV rows on stdout
Frozen v1.0. Rules:
  group  = Roman numeral (I..L, OCR variants 1/l/i for I) or 1-2 digit number, followed by '.'
  run    = >= 4 consecutive groups, at least 3 of them Arabic numbers in 1..45
  passage= runs on the same page whose gap is <= 200 characters (merged)
  status = INLINE if a [..] bracket follows within 40 chars of any run in the passage
           NOTE   if the same page or the next page has a footnote-like line ("(" within first 4 chars)
                  containing a cue (cifr|chiave|decifr|va letto|si legg|leggasi|svelat|significa)
           BARE   otherwise
"""
import sys, re, json, gzip

GROUP = r'(?:[IVXLivxl1]{1,5}|\d{1,2})\s?\.'
RUN = re.compile(r'(?<![\w.])(?:' + GROUP + r'\s*(?:[—–-]+\s*)?){4,}')
NUM = re.compile(r'(?:[IVXLivxl1]{1,5}|\d{1,2})(?=\s?\.)')
CUE = re.compile(r'cifr|chiave|decifr|va\s+lett|si\s+legg|leggasi|svelat|significa', re.I)

def is_arabic(g):
    return g.isdigit()

def load(txtpath, pipath):
    op = gzip.open if txtpath.endswith('.gz') else open
    with op(txtpath, 'rt', encoding='utf-8', errors='replace') as f:
        text = f.read()
    op = gzip.open if pipath.endswith('.gz') else open
    with op(pipath, 'rt') as f:
        pi = json.load(f)
    return text, pi

def page_of(pos, pi):
    for i, row in enumerate(pi):
        if row[0] <= pos < row[1]:
            return i
    return -1

def main():
    txt, pi, vol = sys.argv[1], sys.argv[2], sys.argv[3]
    text, pidx = load(txt, pi)
    runs = []
    for m in RUN.finditer(text):
        groups = NUM.findall(m.group(0))
        arab = [g for g in groups if is_arabic(g) and 1 <= int(g) <= 45]
        if len(groups) >= 4 and len(arab) >= 3:
            runs.append((m.start(), m.end(), groups))
    # merge into passages
    passages = []
    for r in runs:
        pg = page_of(r[0], pidx)
        if passages and passages[-1]['page'] == pg and r[0] - passages[-1]['end'] <= 200:
            p = passages[-1]; p['end'] = r[1]; p['groups'] += r[2]; p['runs'] += 1
        else:
            passages.append({'start': r[0], 'end': r[1], 'groups': list(r[2]), 'runs': 1, 'page': pg})
    for p in passages:
        after = text[p['end']:p['end'] + 40]
        inline = bool(re.search(r'\[', after)) or bool(re.search(r'\]\s', text[p['start']:p['end'] + 40]))
        note = False
        for pg in (p['page'], p['page'] + 1):
            if 0 <= pg < len(pidx):
                s, e = pidx[pg][0], pidx[pg][1]
                for line in text[s:e].split('\n'):
                    if '(' in line[:4] and CUE.search(line):
                        note = True
        status = 'INLINE' if inline else ('NOTE' if note else 'BARE')
        snippet = re.sub(r'\s+', ' ', text[max(0, p['start'] - 60):p['end'] + 60])
        print('\t'.join([vol, str(p['page']), str(p['start']), str(len(p['groups'])), str(p['runs']), status, snippet]))

if __name__ == '__main__':
    main()
