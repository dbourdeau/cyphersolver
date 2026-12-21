"""summarize.py : before/after held-out table. before = round-1 LOO (six old pairs) + round-1 key blind on new pairs; after = round-2 LOO."""
import csv,re
def P(s):
    d=dict(re.findall(r'(\w+)=([\d.]+)',s)); return {k:float(v) for k,v in d.items()}
def load(p):
    out={}
    for r in csv.DictReader(open(p,encoding='utf-8'),delimiter='\t'):
        cov=P(r['coverage'])
        out[r['doc']]={'cov':cov,'h':P(r['1808HIGH']),'s':P(r['strong']),'s1':P(r['plus_single']),'s2':P(r['plus_conflict'])}
    return out
B={**load('../data/ho_round1_reproduced.tsv'),**load('../data/blind1_results.tsv')}
A=load('../data/ho2_results.tsv')
LAB={'P0086':'68/1806','P0090':'69/1806','P0142':'84/1806','P0148':'85/1806','P0152':'87/1806','P0164':'91/1806','P0176':'94/1806',
     'P0378':'49/1807','P0387':'52/1807','P0424':'62/1807','P0445':'66/1807','P0459':'70/1807','P0530':'91/1807','P0534':'92/1807'}
print('| held out | groups | strong cov before→after | words decoded before→after (of clear) | precision before→after | control max after | 1808 HIGH prec (words) |')
print('|---|---|---|---|---|---|---|')
agg={k:[0,0,0] for k in ('b','a','h','b1','a1')}
rows=[]
for d in A:
    a=A[d]; b=B.get(d)
    if not b: continue
    w=a['s']['mots_clair']
    rows.append((d,a,b))
    print('| %s | %d | %.0f%% → %.0f%% | %d → %d (%d) | %.2f → %.2f | %.2f | %.2f (%d) |'%(LAB.get(d,d),a['cov']['groups'],b['cov']['strong'],a['cov']['strong'],b['s']['mots_decodes'],a['s']['mots_decodes'],w,b['s']['score'],a['s']['score'],a['s']['ctrl_max'],a['h']['score'],a['h']['mots_decodes']))
    for k,x in (('b',b['s']),('a',a['s']),('h',a['h']),('b1',b['s1']),('a1',a['s1'])):
        agg[k][0]+=x['score']*x['mots_decodes']; agg[k][1]+=x['mots_decodes']; agg[k][2]+=x['mots_clair']
def line(name,keys,docs):
    pass
for name,sel in (('six round-1 pairs',lambda d:not d.startswith('P')),('14 new pairs',lambda d:d.startswith('P')),('all 20',lambda d:True)):
    out=[]
    for k in ('b','a','b1','a1','h'):
        m=c=w=0
        for d,a,b in rows:
            if not sel(d): continue
            x={'b':b['s'],'a':a['s'],'b1':b['s1'],'a1':a['s1'],'h':a['h']}[k]
            m+=x['score']*x['mots_decodes']; c+=x['mots_decodes']; w+=x['mots_clair']
        out.append('%s: prec %.3f, decoded %d/%d words (%.0f%%), correct ~%d (%.0f%% of clear)'%(k,m/c,c,w,100*c/w,m,100*m/w))
    gs=sum(a['cov']['groups'] for d,a,b in rows if sel(d))
    sb=sum(b['cov']['strong']*b['cov']['groups'] for d,a,b in rows if sel(d))/gs; sa=sum(a['cov']['strong']*a['cov']['groups'] for d,a,b in rows if sel(d))/gs
    ub=sum(b['cov']['unseen']*b['cov']['groups'] for d,a,b in rows if sel(d))/gs; ua=sum(a['cov']['unseen']*a['cov']['groups'] for d,a,b in rows if sel(d))/gs
    print('\n**%s** (groups %d): strong coverage %.1f%% → %.1f%%; unseen %.1f%% → %.1f%%'%(name,gs,sb,sa,ub,ua)); [print('  ',o) for o in out]
cm=[a['s']['ctrl_max'] for d,a,b in rows]; print('\ncontrol max range after (strong):',min(cm),max(cm))
cm=[b['s']['ctrl_max'] for d,a,b in rows]; print('control max range before (strong):',min(cm),max(cm))
