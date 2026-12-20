# Scores the 18 Dec 2026 blind reading by the rules in PREREG.md (finish_prague1611, Claude Opus 5.5).
import sys, json, re
KEY = {'a':'o','b':'w','c':'x','d':'p','e':'k','f':'i','g':'y','h':'z','i':'f','j':'f','k':'e','l':'r','m':'n','n':'m','o':'a',
       'p':'d','q':'u','q̈':'ü','r':'l','s':'t','t':'s','u':'q','w':'b','x':'c','y':'g','z':'h','ä':'ö','ö':'ä','ü':'q','ꝛ':'l','5':'z'}
def fold(w):
    w = w.lower().replace('dz', 'das').replace('ds', 'das')
    for a, b in (('ä','a'),('ö','o'),('ü','u'),('v','u'),('j','i'),('y','i'),('ÿ','i'),('ß','s'),('ſ','s')): w = w.replace(a, b)
    w = re.sub(r'[^a-z]', '', w)
    return re.sub(r'(.)\1+', r'\1', w)
def ed(a, b):
    d = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, cb in enumerate(b, 1): p, d[j] = d[j], min(d[j]+1, d[j-1]+1, p+(ca != cb))
    return d[-1]
def tol(t): return 0 if len(t) <= 3 else (1 if len(t) <= 6 else 2)
def decode(signs):
    out=[]; i=0
    while i < len(signs):
        if signs[i:i+2] == 'q̈': out.append('ü'); i += 2; continue
        out.append(KEY.get(signs[i], '?')); i += 1
    return ''.join(out)
TARGET = {'01':('n1','Von'),'02':('n9','gemütlicher'),'03':('n10','versöhnung'),'04':('n20','kein'),'05':('n26','Herrn'),
 '06':('n28','darbey'),'07':('n30','Malart|Molart'),'08':('n34','in'),'09':('n58','gern'),'10':('n62','ins'),'11':('n73','solcher'),
 '12':('n80','zu dienen'),'13':('n81','es'),'14':('n83','einer'),'15':('n105','diesen'),'16':('n108','künftigen'),'17':('n110','differirt')}
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith(('place','#'))]
P = {r[0][1:]: r for r in rows if r[0].startswith('P')}; Q = {r[0][1:]: r for r in rows if r[0].startswith('Q')}
print('place\tn\tword\tblind_german\tconf\tbasis\tdist\troute_b\tblind_signs\tkey_on_signs\troute_a')
for k, (n, word) in TARGET.items():
    p = P[k]; bw, conf, basis = p[3], p[5], p[6]
    words = word.split('|'); cand = re.sub(r'\(.*?\)|\.\.\..*', '', bw)
    if n == 'n62': ok_forms = [fold(x) for x in ('ins','in das','in dz','in ds')]
    else: ok_forms = [fold(w) for w in words]
    dist = min(ed(fold(cand), f) for f in ok_forms)
    t = 0 if n == 'n62' else min(tol(fold(w)) for w in words)
    b = dist <= t and conf in ('high','medium') and basis != 'context' and '?' not in cand.strip()
    q = Q[k]; signs, doubt = q[1], q[2].strip()
    kd = decode(signs); a = (fold(kd) in [fold(w) for w in words]) and not doubt and q[3] != 'low'
    print('\t'.join([k, n, word, bw, conf, basis, str(dist), 'agreed' if b else 'no', signs, kd, 'agreed' if a else 'no']))
