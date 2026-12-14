"""OeNB Alma SRU sweep (8 Dec 2026): every hit for each term, kept when the record is not a printed book.

python sweep.py terms.txt out.jsonl     (one CQL term per line; '#' comments)
A record is kept when field 980 names a collection other than the print stock (ONB-HANNA, papyri, ...),
or it carries manuscript fields (340 material, 561 provenance, 563 binding) and no 020/ISBN.
Polite: one request every 2 s.
"""
import sys, json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET

BASE = ('https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve'
        '&maximumRecords=50&startRecord=%d&query=%s')
M = '{http://www.loc.gov/MARC21/slim}'
NS = {'s': 'http://www.loc.gov/zing/srw/'}


def fetch(q, start):
    u = BASE % (start, urllib.parse.quote(q))
    for attempt in range(4):
        try:
            x = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read()
            return ET.fromstring(x)
        except Exception as e:  # retry politely
            time.sleep(10 * (attempt + 1))
    raise RuntimeError('failed ' + u)


def rec2dict(rec):
    d = {}
    for f in rec:
        tag = f.get('tag')
        if f.tag.endswith('controlfield'):
            d.setdefault(tag, []).append(f.text)
            continue
        if tag in ('035', '040', '042', '049', '970', '971', '998', '999', 'AVA', 'AVE', '983', '984'):
            continue
        d.setdefault(tag, []).append(' | '.join('%s:%s' % (s.get('code'), s.text) for s in f))
    return d


def keep(d):
    coll = ' '.join(d.get('980', []))
    if 'ONB-HANNA' in coll or 'PAP' in coll.upper():
        return True
    if '020' in d:
        return False
    return any(t in d for t in ('340', '561', '563'))


def main():
    terms = [l.strip() for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith('#')]
    out = open(sys.argv[2], 'a', encoding='utf-8')
    for t in terms:
        q = 'alma.all_for_ui="%s"' % t
        start, n, kept = 1, None, 0
        while True:
            r = fetch(q, start)
            if n is None:
                n = int(r.findtext('s:numberOfRecords', namespaces=NS) or 0)
            recs = list(r.iter(M + 'record'))
            for rec in recs:
                d = rec2dict(rec)
                if keep(d):
                    kept += 1
                    out.write(json.dumps({'term': t, 'rec': d}, ensure_ascii=False) + '\n')
            out.flush()
            start += 50
            time.sleep(2)
            if not recs or start > n or start > 2000:
                break
        print('%-28s N=%5d kept=%d%s' % (t, n, kept, '  (capped at 2000)' if n > 2000 else ''), flush=True)


if __name__ == '__main__':
    main()
