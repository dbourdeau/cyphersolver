"""Compte du vivier eligible (sans lire le clair : seulement sa presence). Diagnostic de faisabilite, pas de tirage."""
import json, subprocess, os, sys
C = "/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/cyphersolver-pr/clone"
REF = "d8ac608093e1149f9456eaa2c99bb456ca0abc92"
E = "/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/ljs51-echelle/transcriptions/"
def show(p): return subprocess.run(["git","-C",C,"show",f"{REF}:{p}"],capture_output=True,text=True,check=True).stdout
chains = {c['chain_id']: c for c in json.loads(show("targets/ljs51corpus/chains_all.json"))}
names = [n for n in subprocess.run(["git","-C",C,"ls-tree","--name-only",REF,"targets/ljs51corpus/keys_eye/"],capture_output=True,text=True).stdout.split() if n.endswith('.json')]
X2 = set(open(E+"EXCLUES-deux-dossiers.txt").read().split()); XA = set(open(E+"EXCLUES-autres-pistes.txt").read().split())
def lines_of(d):
    cl = d.get('cipher_lines') or {}
    if not isinstance(cl,(dict,list)): return []
    vals = list(cl.values()) if isinstance(cl,dict) else list(cl)
    return [' '.join(v) if isinstance(v,list) else v for v in vals]
def has_plain(cid):
    c = chains.get(cid); return bool(c and isinstance(c.get('plaintext'),dict) and c.get('answered')=='yes' and c['plaintext'].get('text'))
rows=[]
for n in names:
    cid = os.path.basename(n)[:-5]; d = json.loads(show(n)); L = lines_of(d)
    toks=[t for l in L for t in l.split() if t!='|']; sep=any('|' in l for l in L)
    rows.append((cid,len(toks),sep,has_plain(cid),cid in X2, any(p in XA for p in cid.split('+'))))
for lo,hi in ((40,55),(56,70),(71,85),(86,100)):
    b=[r for r in rows if lo<=r[1]<=hi and r[3]]
    print(lo,hi,'clair',len(b),'sep',sum(r[2] for r in b),'sep-X2',sum(r[2] and not r[4] for r in b),'sep-X2-XA',sum(r[2] and not r[4] and not r[5] for r in b),'nosep-X2-XA',sum((not r[2]) and not r[4] and not r[5] for r in b))
