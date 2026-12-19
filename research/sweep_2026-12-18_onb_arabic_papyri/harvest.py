"""Harvest ONB papyrus-collection records (Alma SRU) for one query into JSON lines.
usage: python harvest.py <out.jsonl> <cql query>   e.g.  alma.all_for_ui="A.P."
Polite: one request a second; resumable (counts lines already written)."""
import json, os, re, subprocess, sys, time, urllib.parse
out, q = sys.argv[1], sys.argv[2]
BASE = 'https://obv-at-oenb.alma.exlibrisgroup.com/view/sru/43ACC_ONB?version=1.2&operation=searchRetrieve&maximumRecords=50'
TAGS = ('041', '245', '246', '264', '300', '340', '500', '520', '546', '591', '650', '856', 'AVA', '980')
def fetch(start):
    u = BASE + '&startRecord=%d&query=%s' % (start, urllib.parse.quote(q))
    for i in range(4):
        r = subprocess.run(['curl', '-s', '-m', '90', u], capture_output=True)
        x = r.stdout.decode('utf8', 'replace')
        if '<searchRetrieveResponse' in x: return x
        time.sleep(5 * (i + 1))
    raise SystemExit('failed at %d' % start)
def parse(x):
    recs = []
    for rec in re.findall(r'<recordData>(.*?)</recordData>', x, re.S):
        d = {'id': (re.findall(r'tag="001">(.*?)<', rec) or [''])[0], 'rz': (re.findall(r'tag="009">(.*?)<', rec) or [''])[0]}
        for tag, body in re.findall(r'<datafield[^>]*tag="(\w+)"[^>]*>(.*?)</datafield>', rec, re.S):
            if tag in TAGS:
                sf = re.findall(r'<subfield code="(.)">(.*?)</subfield>', body, re.S)
                d.setdefault(tag, []).append({a: b for a, b in sf})
        recs.append(d)
    return recs
done = sum(1 for _ in open(out, encoding='utf8')) if os.path.exists(out) else 0
x = fetch(1)
total = int(re.search(r'<numberOfRecords>(\d+)', x).group(1))
print('total', total, 'have', done, flush=True)
start = done + 1
with open(out, 'a', encoding='utf8') as f:
    while start <= total:
        x = fetch(start) if start != 1 else x
        recs = parse(x)
        if not recs: print('empty page at', start, flush=True); break
        for r in recs: f.write(json.dumps(r, ensure_ascii=False) + '\n')
        f.flush(); start += len(recs)
        if start % 1000 < 50: print(start, flush=True)
        time.sleep(1)
print('done', start - 1, flush=True)
