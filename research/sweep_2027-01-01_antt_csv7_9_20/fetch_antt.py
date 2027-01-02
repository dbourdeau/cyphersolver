"""Fetch DigitArq scans of one record, one at a time, 3 s apart; keep a 1400 px copy.
Usage: python fetch_antt.py <record id> <outdir> <first> <last>   (1-based positions in the scan list)
Stops at the first 403, 429 or 503."""
import json, subprocess, sys, os, time
from PIL import Image
rid, out, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
UA = 'cyphersolver sweep (willwilliams111)'
os.makedirs(out, exist_ok=True)
lst = json.loads(subprocess.run(['curl','-s','-m','90','-A',UA,f'https://digitarq.arquivos.pt/api/rdigital/{rid}?fromIndex=0&max=3000'],capture_output=True,text=True).stdout)['results']
for i in range(a, min(b, len(lst)) + 1):
    f = lst[i-1]; p = f'{out}/{i:04d}.jpg'
    if os.path.exists(p): continue
    for tries in range(3):
        code = subprocess.run(['curl','-s','-m','120','-A',UA,'-o',p+'.part','-w','%{http_code}',
            f'https://digitarq.arquivos.pt/api/rdigital/dissemination?fileId={f["id"]}'],capture_output=True,text=True).stdout
        if code in ('403','429','503'): sys.exit(f'stopped at {i}: HTTP {code}')
        if code == '200':
            try:
                im = Image.open(p+'.part'); im.thumbnail((1400,1400)); im.convert('RGB').save(p, quality=85); os.remove(p+'.part'); break
            except Exception: pass
        time.sleep(30)
    print(i, f['name'], code, flush=True); time.sleep(3)
print('done', flush=True)
