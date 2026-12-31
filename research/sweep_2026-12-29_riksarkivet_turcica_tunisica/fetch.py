"""Fetch every image of one Riksarkivet IIIF manifest at a reduced size, one at a time.
Usage: python fetch.py <manifest id, e.g. R0002230> <outdir>
Stops at the first 403, 429 or 503. Images stay in <outdir>, outside the repository."""
import json, subprocess, sys, os
rid, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
m = json.loads(subprocess.run(['curl', '-s', '--max-time', '200', f'https://lbiiif.riksarkivet.se/arkis!{rid}/manifest'],
                              capture_output=True, text=True).stdout)
for i, c in enumerate(m['items'], 1):
    base = c['items'][0]['items'][0]['body']['service'][0]['id']
    code = subprocess.run(['curl', '-s', '--max-time', '120', '-o', f'{out}/{i:03d}.jpg', '-w', '%{http_code}',
                           f'{base}/full/!1400,1400/0/default.jpg'], capture_output=True, text=True).stdout
    if code in ('403', '429', '503'):
        sys.exit(f'stopped at image {i}: HTTP {code}')
    print(i, code, flush=True)
