"""Write texts/cpg597_recipe_cipher.md: every enciphered word of ff. 7r-22r and 46r-61r, folio by folio, decoded
from recipe_signs.txt with the set D values, and count words and signs. python mk_texts.py"""
import re
from compare_readers import load1,V,dec
CORR={'12v.13':['PF DT','BA CO BB','CV PF SH CO D3 PF PO','LO SQ RI','BA CO BB'],'21r.b9':['SQ BB O2','CU TB O2','D3 PF BA BA PF CU RI PF PO','BA SQ CU T2','D3 CO BA O2 TB CU CO PF H8 PO'],'20v.17':['BA SQ CU T2','PO CO OM','D3 PF H8','PF H8 BA O2 PF PO','D3 CO BA O2 TB CU SQ T2 CO TB PO','PF CO PO','FL CU PF CO PO'],'21r.13':['SQ D3 PF H8 PO','LO HK O2','CV PF RC CO PO O2'],'21v.b4':['D3 PF PO','LO SQ CU DT','D3 TB H8 T2 HK'],
 '21v.3':['FL HK OM PO PF H8','D3 PF HK PO CV'],'22r.6':['FL RC CO PO O2 SQ','BA PF PO BA CO SQ'],
 '54r.b12':['D3 PF H8','H8 SQ CO PO','BA SQ HK PF H8','BA PF CO'],
 '57v.b5':['O2 CO CV DT','FL RC PF FL BA CO CU RI PF H8 DT','T2 HK','CV HK O2 PF OM OM','FE PF CO PO PO','BA CO CU RI PF H8']}
# words whose letters are sure but whose sense is not, or whose signs are doubtful
OPEN={('60v.4','akwa'),('14v.6','nohen')}
ctx={}
for l in open('recipe_signs.txt',encoding='utf8'):
    if l[0]!='#' and l.count('|')>=2: a=l.split('|'); ctx[a[0].strip()]=a[2].strip()
ctx['12v.13']='.. das es .. ganz und gar'
A=load1('recipe_signs.txt'); out=[]; nw=ns=bad=0
for f,rows in A.items():
    out.append(f'\n**f. {f}**\n')
    for ref,ws in rows:
        if ref in CORR: ws=[w.split() for w in CORR[ref]]
        p=[]
        for w in ws:
            d=dec(w); nw+=1; ns+=len(w)
            if any(r==ref and d.startswith(o) for r,o in OPEN): d+=' (?)'; bad+=1
            p.append(d)
        out.append(f'- {ref.split(".")[1]}: '+' / '.join(p)+(f'  — {ctx[ref]}' if ctx.get(ref) else ''))
print('words',nw,'signs',ns,'open words',bad,'read %.1f%%'%(100*(nw-bad)/nw))
open('texts/cpg597_recipe_cipher.md','w',encoding='utf8',newline='\n').write(
f'''# Cod. Pal. germ. 597: the enciphered words of the recipes, ff. 7r-22r and 46r-61r

Decoded sign by sign from `recipe_signs.txt` with the values of set D (`texts/key.md`) by `mk_texts.py`; nothing is
respelled. Line numbers count from the top of the page, or from the foot when they begin with b (h = heading); they
are finding aids, not an edition's numbering. After the dash: clear German words around the cipher, for orientation
(".." marks where cipher stands), not a full transcription. (?) = signs or sense doubtful. A word split over a line
end stands in two parts. Struck words are left out. {nw} words, {ns} signs.
'''+'\n'.join(out)+'\n')

strip=lambda p:open(p,encoding='utf8').read().rstrip()
open('texts/cpg597_transcription.md','w',encoding='utf8',newline='\n').write("""# Cod. Pal. germ. 597: the cipher transcribed sign by sign

Written by `mk_texts.py` from `passage_signs.txt` (connected passages) and `recipe_signs.txt` (recipe leaves). The codes
name shapes; `key.md` lists them. Each block was written down before its reading was drawn up; later corrections are
listed at the end of the second block, not made in the lines. The second reader's transcription of the recipe leaves is
`recipe_signs_reader2.txt`.

## Connected passages

```
"""+strip('passage_signs.txt')+"""
```

## Recipe leaves, ff. 7r-22r and 46r-61r

```
"""+strip('recipe_signs.txt')+"""
```
""")
