"""Writes the full reading from words_*.txt and the ledger.
usage: python3 make_reading.py out.md "title line" name words.txt ledger.tsv "heading" [name words.txt ledger.tsv "heading" ...]"""
import sys,re
o=[f'# {sys.argv[2]}\n','**Bold** = in cipher, read by the key. **[word]** = in cipher, not given by the key, taken from the clear of the time at the same place. **{word}** = the same, but the letters that the key gives do not all fit it, or the clear differs beside it (see the ledger). **<x>** = code without a known word; **<word?>** = our proposal, no clear at that place: a hole. Plain text = in clear on the sheet. The spelling is that of the sheet and of the cipher; a code gives a word without its ending, so *Gesandter* can stand for *Gesandten*. A slash in the sheet is not shown.\n']
a=sys.argv[3:]
for n in range(0,len(a),4):
    name,fw,fl,h=a[n:n+4]; L=[l.split('\t') for l in open(fl,encoding='utf8').read().splitlines()[1:]]; q=0; T=[]
    for l in open(fw,encoding='utf8').read().splitlines()[1:]:
        def f(m):
            global q
            w=m[1] or ''
            if w[:1]=='=': return w[1:]
            if not w: return ''
            r=L[q]; q+=1; assert r[3]==w,(r,w); s=w.replace('_',' ')
            return {'key':s,'clear':f'[{s}]','wide':'{'+s+'}','place':'{'+s+'}','hole':w if w[0]=='<' else f'<{s}?>'}[r[6]]
        c='{' in l and l.rstrip().endswith('}') and not re.match(r'\D+ \{',l)
        t=re.sub(r'(\S+?)?\{([^}]*)\}',f,l).strip()
        T.append(f'**{t}**' if c else t)
    assert q==len(L)
    s=' '.join(T).replace('~','')
    s=re.sub(r'\s+',' ',s); s=re.sub(r' (?=(I{1,3}\./|IV\./|V\./|a\.\)|Ich ersterbe|In Ansehung der letztern|Ich bitte U|Luciain|Auf dem \*\*|Die von mir|Lord Corn|Da die \*\*|Durchl[aä]u?chtigster Herzog,? Gn))','\n\n',s)
    o.append(f'## {h}\n\n{s}\n')
open(sys.argv[1],'w',encoding='utf8').write('\n'.join(o))
