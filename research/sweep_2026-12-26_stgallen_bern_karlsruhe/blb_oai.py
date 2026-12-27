"""Harvest the BLB Karlsruhe manuscript set by OAI-PMH: python blb_oai.py <out.tsv>  (id<TAB>title<TAB>date<TAB>identifiers)."""
import sys, re, html, subprocess, time, urllib.parse
base = 'https://digital.blb-karlsruhe.de/oai?verb=ListRecords'
url = base + '&metadataPrefix=oai_dc&set=blbhs'
n = 0
with open(sys.argv[1], 'w', encoding='utf8') as f:
    while url:
        t = subprocess.run(['curl', '-s', '--http1.1', '-m', '60', '-A', 'Mozilla/5.0', url], capture_output=True).stdout.decode('utf8', 'replace')
        recs = re.findall(r'<record>(.*?)</record>', t, re.S)
        if not recs: print('no records', t[:200]); break
        for r in recs:
            g = lambda k: ' | '.join(html.unescape(x) for x in re.findall(rf'<dc:{k}[^>]*>(.*?)</dc:{k}>', r, re.S))
            f.write('\t'.join([re.search(r':(\d+)</identifier>', r).group(1), g('title'), g('date'), g('identifier'), g('source')]).replace('\n', ' ') + '\n')
        f.flush(); n += len(recs)
        m = re.search(r'<resumptionToken[^>]*>([^<]+)<', t)
        url = base + '&resumptionToken=' + urllib.parse.quote(html.unescape(m.group(1))) if m else None
        time.sleep(2.3)
print(n)
