"""Alignment of the 1866 numbers with the French prints (Niox 1874 p. 659; Girard 1930 pp. 117-118). A = between anchors where numbers and words agree one to one;
B = one or two words must share a number; C = count does not fit, value is a guess or empty."""
import sys,collections
seg=[
('A',"2209=l'empereur Maximilien|613=paraît|562=vouloir|273=rester|15=au|2214=Mexique|580=mais|232=on|301=ne|419=peut|984=y|70=compter|1814=l'évacuation|572=devant"),
('B',"350=être|360=terminée|56=en|1487=mars|311=il est|2266=urgent|182=que les|1207=transports"),
('A',"260=arrivent|95=nous|477=pensons|135=que|819=le|1578=régiment|214=étranger|2003=doit|884=être|1181=aussi|76=embarqué|623=quant|69=aux|997=officiers|10=et|1189=soldats|603=français|1592=détachés|89=aux|162=corps|2214=mexicains"),
('C',"1521=|764=|954=|66=|1967=|35=|1115=|1114=|64=|3=|809=|30=|207=|571=|87=la|919=mission"),
('-',"Campbell=Campbell|&=et|Sherman=Sherman"),
('A',"260=arrivée|572=devant|2324=Vera Cruz"),
('B',"1628=le 29|1110=novembre|1939=partie|263=le 3|507=décembre|1188=semble|788=disposée|655=à|6=solution|1781=pacifique|2042=elle|604=ne|307=donne|1030=pas moins"),
('A',"280=appui|1756=moral|89=aux|2257=Juaristes|358=par|642=la|49=déclaration|754=du"),
('B',"2076=gouvernement fédéral")]
D=sys.argv[1]
G=[g for l in open(D+'/groups.tsv',encoding='utf8') for g in l.rstrip('\n').split('\t')[1].split()]
R=[(c,*x.split('=')) for c,s in seg for x in s.split('|')]
assert [r[1] for r in R]==G, 'order differs from groups.tsv'
n=collections.Counter(c for c,g,w in R if g.isdigit()); print(dict(n),'total',sum(n.values()),'with value',sum(1 for c,g,w in R if g.isdigit() and w))
with open(D+'/key.tsv','w',encoding='utf8') as f:
    f.write('number\tword\tlevel\n')
    for c,g,w in R:
        if g.isdigit() and w: f.write(f'{g}\t{w}\t{c}\n')
two=collections.defaultdict(set)
for c,g,w in R:
    if w and g.isdigit(): two[w].add(g)
print('words with two numbers:',{w:s for w,s in two.items() if len(s)>1})
