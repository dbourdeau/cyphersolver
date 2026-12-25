"""Two looks added AFTER the result of compare_1739.py was seen; they decide nothing.
1. The main count again without the Williams rows, i.e. only tables published before the 1735 key of 5 Dec 2026 (WAINUT 3 Nov, Gupta 1 Dec).
2. What the 1739 table gives for the codes open on images 00170 and 00171L (rounds 28 and 37), beside the context values proposed there."""
import compare_1739 as c
g = {k: v for k, v in c.G39.items() if c.SRC[k] != 'Williams'}
n, cov, _ = c.exact(g)
o = [f'1. Gupta + WAINUT only, {len(g)} codes: words exact {n}/{len(c.W)} ({100*n/len(c.W):.1f}%), {cov} words with every group valued']
o.append('2. code\tproposed 1735\t#3553\t1739 table\tsource')
for k, p in (('1001','na'),('1708','hy'),('1684','fred'),('1188','hwar'),('1014','tt'),('1099','-'),('1669','-'),('1103','-'),('1114','-'),('1545','-'),('1615','ssadeurs (key)'),('1559','null (key)')):
    o.append(f'   {k}\t{p}\t{c.ADD.get(k,"-")}\t{c.G39.get(k,"-")}\t{c.SRC.get(k,"-")}')
(c.H/'after_the_fact.out').write_text('\n'.join(o)+'\n', encoding='utf-8', newline='\n'); print('\n'.join(o))
