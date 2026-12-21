"""CHECKS_papers.tsv = the filed checks (CHECKS_jan1717, CHECKS_k2) for the counter plus the nine places of RULE_NUMBERS.md settled by reader C."""
from pathlib import Path
H=Path(__file__).resolve().parent.parent; K=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/reading'
C=[('0053L','6','26','238','sure'),('0056R','2','19','238','sure'),('0056R','3','23','180','likely, {180|280}'),('0056R','4','17','238','sure'),('0058L','4','1','x210','read as struck 210'),('0058L','8','39','363','likely'),('0068R','5','35','239','sure'),('0068R','7','0','339','likely, {339|239}'),('0068R','10','15','239','sure')]
o='page\trun\tgroup\tverdict\tvalue\tnote\n'
for f in('jan1717','k2'):
    h=None
    for l in open(K/f'CHECKS_{f}.tsv',encoding='utf-8'):
        if l[0]=='#':continue
        c=l.rstrip('\n').split('\t')
        if h is None: h=c;continue
        d=dict(zip(h,c)); o+='\t'.join([d['page'],d['run'],d['group'],d['verdict'],d.get('value',''),d['note']])+'\n'
for p,r,g,v,n in C: o+=f'{p}\t{r}\t{g}\tmisread\t{v}\tour misreading: blind reader C ({n}), numcheck/THREE_C.tsv, rule RULE_NUMBERS.md, 21 Dec 2026\n'
# RULE_LOOKS.md: reader C, strips T1-T3
D=[('0110R','1','7','x218'),('0110R','2','14','x212'),('0110R','2','41','x208'),('0088R','3','18','x210'),('0088R','3','33','x218')]
L=[l for l in o.split('\n') if not l.startswith(('0110R\t2\t41\t','0110R\t3\t55\t'))]; o='\n'.join(L)
for p,r,g,v in D: o+=f'{p}\t{r}\t{g}\tmisread\t{v}\tour misreading: blind reader C (sure), numcheck/HUNDREDS_T.tsv, rule RULE_LOOKS.md, 21 Dec 2026\n'
for p,r,g,q in [('0088R','3','72','Q059'),('0110R','3','43','Q070'),('0110R','3','55','Q066')]:
    o+=f'{p}\t{r}\t{g}\tslip\t\twritten as transcribed: judge B1, settle/CALLS_Q3.tsv {q}, rule RULE_LOOKS.md (second set), 21 Dec 2026\n'
(H/'pkg/reading/CHECKS_papers.tsv').write_text(o)
