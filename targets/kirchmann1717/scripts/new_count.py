"""new_count.py: the four letters of 0026R-0036L and 0070R-0079L (22 Dec 2026, Claude Opus 5.5). Run from the target folder.

Reads transcriptions/new_2026-12-22/settled/<page>.tsv (settled under RULE_C55.md, stamped), cuts the cipher runs of each letter (a run that goes
over a page break stays one run, since the cancel rule works across it), counts reading/new_readings.tsv with scripts/count_reading.py
(key keys/R5075_key.tsv; one-digit slips only where reading/CHECKS_new.tsv records a look at the ink), then takes a hole as given by the office
when the office's words written between the lines over that run (GLOSSES_A.tsv and GLOSSES_H.tsv, both readers) have it.
Writes reading/new_runs.tsv, reading/COUNT_new.txt, READING_new_words.md."""
import csv,re,sys,os,subprocess,tempfile,unicodedata
from pathlib import Path
H=Path(__file__).resolve().parent.parent; N=H/'transcriptions/new_2026-12-22'
sys.path.insert(0,str(H/'scripts')); import count_reading as cr
LETTERS={'M1':'0026R 0027L 0027R 0028L 0029R 0030L 0030R 0031L 0032R 0033L 0033R 0034L 0035R 0036L'.split(),
 'M2':'0070R 0071L 0071R'.split(),'M3':'0072R 0073L 0073R 0074L'.split(),'M4':'0075R 0076L 0076R 0077R 0078L 0078R 0079L'.split()}
TITLE={'M1':'Manteuffel to Flemming, Berlin, 2 Jan 1717','M2':'Manteuffel to Flemming, Berlin, 5 Jan 1717, P.S.',
 'M3':'Manteuffel to Flemming, Berlin, 5 Jan 1717, second letter','M4':'Loss to Manteuffel, The Hague, 27 Dec 1716 (copy)'}
CLEARNUM={('0073L','6')}   # "N. 1. et 2." numbered enclosures
NUM=r'(?:\{[x?\d|~]+\}|~?x?\d+)'
def clean(w):   # a stroke on 10-199 is dropped: the key has no struck value for them (RULE_C55.md 1)
    def f(o):
        m=re.fullmatch(r'(~?)x(\d+)',o); return m[1]+m[2] if m and 10<=int(m[2])<200 else o
    if w.startswith('{'):
        os_=[]
        for o in w[1:-1].split('|'):
            if f(o) not in os_: os_.append(f(o))
        return os_[0] if len(os_)==1 else '{'+'|'.join(os_)+'}'
    return f(w)
def letter_runs(L):
    R=[];prev=False;last=''
    for p in LETTERS[L]:
        for r in csv.DictReader(open(N/'settled'/f'{p}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
            if (p,r['line']) in CLEARNUM: prev=False; continue
            t=re.sub(r'<\d+>|\[gl\]|\^\(|\)\^',' ',r['text'])
            t=re.sub(r'(?<![x{|\d])(\d{4})(?=\D|$)',r'#\1',t)
            t=re.sub(r'(?<![x{|\d])(\d{1,4})(?=\s?[.,]\s?\)?(\s|$)(?!$))',lambda m:'#'+m.group(1) if (int(m.group(1))<32 or int(m.group(1))>=1000) else m.group(1),t)
            t=re.sub(r'(?<![x{|\d])(\d)(?=e\b)',r'#\1',t)
            for w in re.findall(r'#\d+\.?|'+NUM+r'|[^\s\d{}#]+',t):
                if prev and w.startswith('#') and 10<=int(w[1:].rstrip('.'))<1000: w=w[1:].rstrip('.')
                if re.fullmatch(NUM,w):
                    if not prev: cur=dict(page=p,run=len(R)+1,anchor=last.strip(),nums=[],lines=[]); R.append(cur)
                    cur['nums'].append(clean(w))
                    if p+':'+r['line'] not in cur['lines']: cur['lines'].append(p+':'+r['line'])
                    prev=True
                elif re.search(r'\w',w): last=(last+' '+w)[-40:]; prev=False
    return R
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    return ''.join(c for c in s if c.isalnum()).replace('j','i').replace('v','u')
NAMEKEYS={'le vice chancelier schaphiroff':['schap','schp'],'tolstoy':['tolst'],"le roy d'angleterre":['angl'],"le roi d'angleterre":['angl'],'le czaar':['czaar','czar'],
 'la suede':['suede'],"mr d'ilgen":['ilgen'],'la cour de vienne':['uienne'],'alliance':['alliance'],'breme et verde':['brehm','breme'],'la hollande':['hollande'],
 'le roi de danemarc':['dann','danem'],'paix particuliere':['particuliere'],'le roy de prusse':['prusse'],'le roi de prusse':['prusse'],'le roy':['roy'],
 'la france':['france'],'negotiation':['nego'],'3':['3'],'paix':['paix'],'s.e. le feldm. flemming':['ue'],'s.e. le feldmarechal c. de flemming':['ue'],
 'le roy de pologne':['pol'],'le roy de suede':['suede'],'le baron de manteuffel':['manteuffel'],'le b. de manteuffel':['manteuffel'],"la cour d'hannovre":['hannou'],
 'guerre':['guerre'],'mr de kniphausen':['kniph']}
def main():
    R={L:letter_runs(L) for L in LETTERS}
    with open(H/'reading/new_runs.tsv','w') as g:
        g.write('letter\trun_no\tpage\tlines\tanchor\tnumbers\n')
        for L,rs in R.items():
            for r in rs: g.write(f"{L}\t{r['run']}\t{r['page']}\t{','.join(r['lines'])}\t{r['anchor']}\t{' '.join(r['nums'])}\n")
    (H/'decode/new').mkdir(parents=True,exist_ok=True)
    plain,struck=cr.load_key(H/'keys/R5075_key.tsv')
    for L,rs in R.items():   # unedited key output, run by run: a letter, [a name], {options} where the transcription keeps them
        o=[f'# {L}: {TITLE[L]}; key DECODE R5075 (keys/R5075_key.tsv) with its cancel rule, applied to transcriptions/new_2026-12-22/settled/; unedited.','']
        for r in rs:
            sy=[]
            for v,i,vals in cr.decode(r['nums'],plain,struck):
                sy.append(v if v is not None and len(v)<3 else (f' {v} ' if v is not None else '{'+'/'.join(x or '?' for x in vals)+'}'))
            o.append(f"run {r['run']} ({r['page']}, lines {','.join(x.split(':')[1] for x in r['lines'])}): {' '.join(r['nums'])}")
            o.append('  '+''.join(sy).strip())
        (H/'decode/new'/f'{L}.txt').write_text('\n'.join(o)+'\n')
    td=Path(tempfile.mkdtemp())
    for L,rs in R.items():
        with open(td/f'{L}_settled.tsv','w') as g:
            g.write('run_no\tnumbers\n'); [g.write(f"{r['run']}\t{' '.join(r['nums'])}\n") for r in rs]
    with open(td/'readings.tsv','w') as g:
        g.write('page\trun\treading\n')
        for r in csv.DictReader(open(H/'reading/new_readings.tsv'),delimiter='\t'): g.write(f"{r['letter']}\t{r['run']}\t{r['reading']}\n")
    out=subprocess.run([sys.executable,str(H/'scripts/count_reading.py'),str(H/'keys/R5075_key.tsv'),str(td),str(td/'readings.tsv'),'-',str(H/'reading/CHECKS_new.tsv'),'--detail'],capture_output=True,text=True).stdout
    G={'A':{},'H':{}}
    for w,f in (('A',N/'GLOSSES_A.tsv'),('H',N/'GLOSSES_H.tsv')):
        for r in csv.DictReader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE):
            t=re.sub(r'~[^~]*~','',r['gloss']); t=re.sub(r'\{([^|}]*)\|[^}]*\}',r'\1',t)
            G[w].setdefault((r['page'],r['line']),[]).extend(norm(x) for x in re.split(r"[\s'.:,;]+",t) if norm(x))
    RUN={(L,str(r['run'])):r for L,rs in R.items() for r in rs}
    def gw(w,run): return [x for pl in run['lines'] for x in G[w].get(tuple(pl.split(':')),[])]
    def given(word,run):
        if word.startswith('<'):
            ks=NAMEKEYS.get(word.strip('<>').lower())
            return bool(ks) and all(any(x.startswith(k) for k in ks for x in gw(w,run)) for w in 'AH')
        n=norm(word); return bool(n) and all(n in gw(w,run) for w in 'AH')
    tot={};rows=[]
    for line in out.splitlines():
        if not re.match(r'M\d\t',line): continue
        L,run,txt=line.split('\t'); r=RUN[(L,run)]
        for m in re.finditer(r'(<[^>]+>|\S+?)(\((hole|read-doubt|read-slip|read-gloss|fragment, read|fragment, hole)\))?(?=\s|$)',txt):
            w,cls=m[1],m[3] or 'read'
            if cls.startswith('fragment'): continue
            t=tot.setdefault(L,dict(words=0,key=0,doubt=0,slip=0,office=0,hole=0)); t['words']+=1
            if cls=='read': t['key']+=1; c='key'
            elif cls=='read-doubt': t['doubt']+=1; c='key (one-digit doubt)'
            elif cls=='read-slip': t['slip']+=1; c='slip seen on the image'
            elif given(w,r): t['office']+=1; c='office, between the lines'
            else: t['hole']+=1; c='hole'
            rows.append((L,run,r['page'],','.join(x.split(':')[1] for x in r['lines']),w,c))
    lines=['# Four letters in key R5075 from 0026R-0036L and 0070R-0079L: count of 22 Dec 2026 (scripts/new_count.py)','',
           'Layers: key alone (with the one-digit doubt rule); + slips seen on the image and the office\'s words between the lines; holes.','']
    S=dict(words=0,key=0,doubt=0,slip=0,office=0,hole=0)
    for L,t in tot.items():
        for k in S: S[k]+=t[k]
        k1=t['key']+t['doubt']; k2=k1+t['slip']+t['office']
        lines.append(f"{L} ({TITLE[L]}): {t['words']} cipher words; key alone {k1} ({k1/t['words']:.3f}); with slips {t['slip']} and the office's words {t['office']}: {k2} ({k2/t['words']:.3f}); holes {t['hole']}")
    k1=S['key']+S['doubt']; k2=k1+S['slip']+S['office']
    lines.append(f"ALL: {S['words']} cipher words; key alone {k1} ({k1/S['words']:.3f}); with slips {S['slip']} and the office's words {S['office']}: {k2} ({k2/S['words']:.3f}); holes {S['hole']}")
    (H/'reading/COUNT_new.txt').write_text('\n'.join(lines)+'\n\nPer run (count_reading.py --detail):\n'+out)
    md=['# Word ledger: the four letters of 0026R-0036L and 0070R-0079L (22 Dec 2026)','',
        'Written by `scripts/new_count.py`. Readings by an AI agent (Claude Opus 5.5); no person has checked them. Names in < > as the key gives them.','',
        '| Letter | Run | Page | Lines | Word | Class |','|---|---|---|---|---|---|']+[f'| {a} | {b} | {c} | {d} | {e} | {f} |' for a,b,c,d,e,f in rows]
    (H/'READING_new_words.md').write_text('\n'.join(md)+'\n')
    print('\n'.join(lines))
if __name__=='__main__': main()
