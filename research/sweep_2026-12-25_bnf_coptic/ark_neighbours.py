"""Shelfmark behind a BnF ark number; the check letter is computed (formula fitted on 43 known arks). Args: 8-digit numbers"""
import subprocess,json,sys
from concurrent.futures import ThreadPoolExecutor as TP
X='0123456789bcdfghjkmnpqrstvwxz'
def ark(n): s=str(n); return f'btv1b{n}'+X[(13+sum((6+i)*int(d) for i,d in enumerate(s)))%29]
def go(n):
    a=ark(n)
    d=subprocess.run(['curl','-s','-m','20','-A','Mozilla/5.0',f'https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/{a}/manifest.json'],capture_output=True).stdout
    try: r=json.loads(d)
    except Exception: return a,'no json',len(d)
    m=json.dumps(r.get('metadata',''),ensure_ascii=False); import re
    return a,len(r.get('items',[])),json.dumps(r.get('label'),ensure_ascii=False)[:90],re.findall(r'Copte \d+[^"]{0,12}',m)[:2]
with TP(3) as ex:
    for r in ex.map(go,map(int,sys.argv[1:])): print(*r,flush=True)
