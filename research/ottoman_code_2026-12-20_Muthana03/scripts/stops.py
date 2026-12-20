# Which frequent groups behave like sentence separators?  A separator is followed by "sentence-initial" groups.
# Sentence-initial set I (defined without reference to the candidate): groups found (a) at position 0 of a telegram,
# (b) immediately after the opening-formula terminator (H1 4995 / H2 9071).
from corp import *
def run(h,term,top=30):
    c=counter(h); I=collections.Counter()
    for k,gs in H[h].items():
        if gs: I[gs[0]]+=1
        for i,g in enumerate(gs[:-1]):
            if g==term: I[gs[i+1]]+=1
    Iset={g for g,n in I.items()}
    base=sum(c[g] for g in Iset)/sum(c.values())
    print(h,'sentence-initial set: %d groups, covering %.1f%% of all tokens'%(len(Iset),100*base))
    rows=[]
    for g,n in c.most_common(top):
        if g==term: continue
        suc=[gs[i+1] for gs in H[h].values() for i,x in enumerate(gs[:-1]) if x==g]
        last=sum(1 for gs in H[h].values() if gs and gs[-1]==g)
        hit=sum(1 for s in suc if s in Iset and s!=g)
        rows.append((hit/max(1,len(suc)),g,n,hit,len(suc),last))
    for r in sorted(rows,reverse=True)[:12]: print('   %s n=%d: %d/%d successors sentence-initial (%.0f%%), last group of a telegram %d times'%(r[1],r[2],r[3],r[4],100*r[0],r[5]))
run('H1','4995'); run('H2','9071')
