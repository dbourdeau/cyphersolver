"""Polite fetch: checks robots.txt for "*", ClaudeBot, anthropic-ai; one request per 2 s (or Crawl-delay) per host.
usage: get.py <outdir> <url> [outname]"""
import sys, os, json, time, subprocess, urllib.parse as U, urllib.robotparser as R, re
out, url = sys.argv[1], sys.argv[2]
host = U.urlsplit(url).netloc
os.makedirs(out, exist_ok=True)
rb = os.path.join(out, 'robots_' + host + '.txt'); st = os.path.join(out, 'last.json')
last = json.load(open(st)) if os.path.exists(st) else {}
def curl(u, f):
    d = time.time() - last.get(host, 0); w = max(2, delay)
    if d < w: time.sleep(w - d)
    r = subprocess.run(['curl', '-sL', '--compressed', '-m', '110', '-A', 'Mozilla/5.0 (compatible; research script)', '-o', f, '-w', '%{http_code} %{content_type} %{size_download} %{url_effective}', u], capture_output=True, text=True)
    last[host] = time.time(); json.dump(last, open(st, 'w')); return r.stdout
delay = 0
if not os.path.exists(rb):
    print('robots', curl(f'https://{host}/robots.txt', rb))
t = open(rb, encoding='utf-8', errors='replace').read() if os.path.exists(rb) else ''
if '<html' in t.lower(): t = ''
p = R.RobotFileParser(); p.parse(t.lstrip('\ufeff').splitlines())
for a in ('ClaudeBot', 'anthropic-ai', 'Claude-User', '*'):
    if not p.can_fetch(a, url): print('REFUSED by robots for', a); sys.exit(2)
delay = p.crawl_delay('*') or 0
name = sys.argv[3] if len(sys.argv) > 3 else re.sub(r'\W+', '_', url)[-80:]
f = os.path.join(out, name); print(curl(url, f), f)
