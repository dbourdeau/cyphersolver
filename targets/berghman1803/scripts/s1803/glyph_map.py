"""glyph_map.py: from CONTROL words only (words that decode exactly at their phase, words/S1803_slips/align1.tsv dist 0, equal letter count),
tabulate which key letter each reader's letter name stands for. A reader letter maps to key letter k if >=90% of its control
occurrences (min 3) are k; otherwise it is ambiguous (set of key letters with >=10%). Letter names are case-sensitive (a reader's capital L is its own name). Writes words/S1803_slips/glyph_map.json. Declared 26 Dec 2026
after the readings were in, before re-scoring; uses no doubt word."""
import json,re,sys,collections
sys.argv=[sys.argv[0],'transcription/S1803_readerA.txt','transcription/S1803_readerB.txt']
exec(open('scripts/s1803/score_readers.py').read().split("A=collect(sys.argv[1])")[0])
A_=collect('transcription/S1803_readerA.txt'); B_=collect('transcription/S1803_readerB.txt')
al=[l.rstrip('\n').split('\t') for l in open('words/S1803_slips/align1.tsv')][1:]
ctrl={int(r[0]):r[3] for r in al if r[8]=='0' and int(r[0])!=2}
out={}
for nm,per in (('A',A_),('B',B_)):
    C=collections.defaultdict(collections.Counter)
    for n,v in ctrl.items():
        for w in per.get(n,[]):
            f=re.sub(r'\[(.)[^\]]*\]',r'\1',w['raw']).replace('j','i').replace('J','I')
            if w['cut'] or len(f)!=len(v): continue
            for g,k in zip(f,v): C[g][k]+=1
    m={}
    for g,c in sorted(C.items()):
        tot=sum(c.values()); top,tn=c.most_common(1)[0]
        m[g]={'n':tot,'dist':dict(c),'maps':[top] if (tn/tot>=0.9 and tot>=3) else sorted(k for k,x in c.items() if x/tot>=0.1)}
    out[nm]=m
    print(nm,' '.join(f"{g}->{''.join(v['maps'])}({v['n']})" for g,v in m.items() if v['maps']!=[g]))
json.dump(out,open('words/S1803_slips/glyph_map.json','w'),indent=1)
