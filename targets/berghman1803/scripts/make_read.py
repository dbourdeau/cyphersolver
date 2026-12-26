"""make_read.py SETTLED -> reading/R_<id>.tsv : one row per cipher word: n, cipher, decodes, tier, reading.
Tier (auto, to be checked by eye; '?' rows are judged by hand and the judgement written in the tier column with a note):
 R  = no doubtful sign, decode is a word (lexicon of the archive's own clear text)
 B  = doubtful sign(s) listed before decoding; exactly the listed alternative(s) give a word
 ?  = not in lexicon: judge by hand -> R (word not in lexicon but a real word/name), B, S (needs one skipped key letter), 1 (one sign differs), N (not read)."""
import re,sys,os
sys.path.insert(0,'code'); from tiers import alts,LEX,prep,decode_run
from decode import runs,dec_run
FREQ={l.split('\t')[0]:int(l.split('\t')[1]) for l in open('work/lexicon.txt')}
f=sys.argv[1]; id=re.sub(r'^(M3_|M_|S_)','',os.path.basename(f)[:-4])
t=prep(open(f).read())
if id.startswith(('98A','B0')):   # Berghman's hand: clarifications 3 and 6
    def bh(m):
        w=m.group(1)
        w=re.sub(r'(^|\(|\|)([ITFSJCEGKLZ])(?![\]|])',lambda m:m.group(1)+'[itfscegklz]',w)
        w=re.sub(r'\[[^\]]*\]|[gq]',lambda n: n.group(0) if (n.group(0)[0]=='[' and not set(n.group(0))&set('gq')) else ('[gq]' if len(n.group(0))==1 else '['+''.join(dict.fromkeys(n.group(0).strip('[]')+'gq'))+']'),w)
        return '{'+w+'}'
    t=re.sub(r'\{([^}]*)\}',bh,t)
rows=[];n=0
for r in runs(t):
    for w,A,res,gd,o in decode_run(r):
        outs=[x for _,x in res]; n+=1
        if o in LEX:
            ln=[x for a,x in res if x in LEX and len(x)==len(o)]
            o=max(ln,key=lambda g:(FREQ.get(g,0),g==o)) if ln else o
        if o in LEX and len(A)==1: tier,rd='R',o
        elif o in LEX: tier,rd='B',o
        else: tier,rd='?',o
        rows.append(f'{n}\t{w}\t{"/".join(sorted(set(outs)))[:80]}\t{tier}\t{rd}\t')
out=f'reading/R_{id}.tsv'
if os.path.exists(out) and '--force' not in sys.argv: print('exists, not overwritten:',out); sys.exit()
open(out,'w').write('n\tcipher\tdecodes\ttier\treading\tnote\n'+'\n'.join(rows)+'\n'); print(out,n)
