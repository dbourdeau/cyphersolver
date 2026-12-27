"""Polite fetcher: python fetch.py <outdir> <listfile>   (list: name<TAB>url). 2.3 s per request, stops at the first 403/429."""
import sys, os, subprocess, time
out, lst = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
for line in open(lst, encoding='utf8'):
    if not line.strip(): continue
    name, url = line.rstrip('\n').split('\t')[:2]
    p = os.path.join(out, name)
    if os.path.exists(p) and os.path.getsize(p): continue
    r = subprocess.run(['curl', '-s', '-L', '--http1.1', '-m', '90', '-A', 'Mozilla/5.0', '-o', p, '-w', '%{http_code} %{size_download}', url],
                       capture_output=True, text=True).stdout
    print(name, r, flush=True)
    if r[:3] in ('403', '429'): print('STOP'); break
    if r[:3] != '200' and os.path.exists(p): os.remove(p)
    time.sleep(2.3)
