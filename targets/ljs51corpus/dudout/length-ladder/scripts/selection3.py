"""Tirage des chaines de l'echelle (ljs51-echelle). N'affiche jamais le clair.
Regle (fixee avant tout resultat) :
  eligible = keys_eye present, separateurs presents, clair du compilateur present (chains_all plaintext.text,
  answered == 'yes'), 40 <= signes <= 100 ; hors toute chaine citee dans ljs51-aveugle (sauf inventaire.tsv,
  inventaire global du volume) et ljs51-22r1-61r3 (EXCLUES-deux-dossiers.txt) ; hors chaines citees par les autres
  pistes LJS 51 (EXCLUES-autres-pistes.txt, sources listees) ; hors prefixes de folios des pistes en cours.
  Une chaine reunie (a+b) est exclue si l'une de ses parties l'est.
  Tranches : 40-55, 56-70, 71-85, 86-100. Dans chaque tranche, ordre aleatoire random.Random(2812).shuffle sur la liste
  triee par chain_id ; on retient les 7 premieres dont la fuite 12-grammes <= 5 % (corpus du modele 4-grammes OU du
  lexique), les autres sont notees 'fuite'. Si la tranche a moins de 7 eligibles, on prend tout ce qui passe."""
import json, subprocess, sys, os, random
sys.path.insert(0, "/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/ljs51-aveugle/scripts")
from common import words, strip_meta, CORPUS, TRAIN
C = "/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/cyphersolver-pr/clone"
REF = "d8ac608093e1149f9456eaa2c99bb456ca0abc92"
E = "/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/ljs51-echelle/"
LEXCORP = "/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/ljs51-22r1-61r3/modele/CORPUS-LM2.txt"
OUT = E + "transcriptions/"
SEED, PER = 2812, 7
BINS = ((40,55),(56,70),(71,85),(86,100))
def show(p): return subprocess.run(["git","-C",C,"show",f"{REF}:{p}"],capture_output=True,text=True,check=True).stdout
X = set(open(OUT+"EXCLUES-deux-dossiers.txt").read().split()) | set(open(OUT+"EXCLUES-autres-pistes.txt").read().split())
X |= {"14v.7","22v.9","37v.12","48r.8","3v.12","98v.10","1r.2","30v.7","47r.1","20r.8",
      "6v.11","10v.13","11v.11","12v.8","37r.11","40v.5","64r.3","65r.5","73r.5","78r.12"}
EXCL_PREFIX = ("12v.","106v.","63v.","21r.","37v.","38r.","38v.","3v.","4r.","98v.","22v.","23r.","14v.","48r.","30v.","1r.")
chains = {c['chain_id']: c for c in json.loads(show("targets/ljs51corpus/chains_all.json"))}
names = sorted(n for n in subprocess.run(["git","-C",C,"ls-tree","--name-only",REF,"targets/ljs51corpus/keys_eye/"],capture_output=True,text=True).stdout.split() if n.endswith('.json'))
def lines_of(d):
    cl = d.get('cipher_lines') or {}
    if not isinstance(cl,(dict,list)): return []
    vals = list(cl.values()) if isinstance(cl,dict) else list(cl)
    return [' '.join(v) if isinstance(v,list) else v for v in vals]
def plain_of(cid):
    c = chains.get(cid)
    if not c or not isinstance(c.get('plaintext'),dict) or c.get('answered') != 'yes': return None
    return c['plaintext'].get('text') or None
def excluded(cid): return any(p in X or p.startswith(EXCL_PREFIX) for p in cid.split('+'))
elig = {b: [] for b in BINS}
for n in names:
    cid = os.path.basename(n)[:-5]
    if excluded(cid) or plain_of(cid) is None: continue
    d = json.loads(show(n)); L = lines_of(d)
    toks = [t for l in L for t in l.split() if t != '|']
    if not any('|' in l for l in L): continue
    for b in BINS:
        if b[0] <= len(toks) <= b[1]: elig[b].append((cid, len(toks), len(set(toks)), L))
order = {}
for b in BINS:
    lst = sorted(elig[b], key=lambda r: r[0]); random.Random(SEED).shuffle(lst); order[b] = lst
need = {}
for b in BINS:
    for cid, s, K, L in order[b]:
        p = ''.join(words(plain_of(cid))); need[cid] = [p[i:i+12] for i in range(len(p)-11)]
allg = set(g for v in need.values() for g in v); found = set()
LEXF = open(LEXCORP).read().strip().split(',')
for f in sorted(set(TRAIN) | set(LEXF)):
    t = ''.join(words(strip_meta(open(CORPUS + f, encoding='utf8', errors='ignore').read())))
    for i in range(len(t)-11):
        g = t[i:i+12]
        if g in allg: found.add(g)
rows = []
for b in BINS:
    kept = 0
    for cid, s, K, L in order[b]:
        lk = sum(g in found for g in need[cid]) / max(1, len(need[cid]))
        if kept < PER and lk <= 0.05:
            st = 'M'; kept += 1
            open(OUT + cid + '.sig', 'w').write('\n'.join(L) + '\n')
        elif lk > 0.05 and kept < PER: st = 'fuite'
        else: st = '-'
        rows.append((cid, s, K, f"{b[0]}-{b[1]}", round(lk,4), st))
with open(OUT + 'SELECTION.tsv', 'w') as f:
    f.write("chaine\tsignes\tclasses\ttranche\tfuite12\tstatut\n")
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
print(open(OUT + 'SELECTION.tsv').read())
