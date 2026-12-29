import os
D=os.path.dirname(os.path.abspath(__file__))
rows=[l.split('\t') for l in open(D+'/key_v2.tsv',encoding='utf8').read().splitlines()[1:]]
K={r[0]:[r[1],'glose marginale' if r[4]!='predicted' else 'prediction',r[4],int(r[2])+int(r[3])] for r in rows}
# cases predites puis rencontrees
conf_p7='og in ix oy uy 40 94'.split()
conf_d='44 80 87 99 46 39 41 on el ug af az 78'.split()
for s in conf_d: K[s][1]='prediction confirmee par le Descifrado'; K[s][2]='confirmed'
for s in conf_p7: K[s][1]='prediction confirmee par la glose (p. 7)'
for s in('ul','ux'): K[s][2]='predicted_doubtful'
# valeurs tirees du Descifrado (ff. 176r-177r), n = occurrences alignees
new=[('{z}','a',20,'attested_2plus'),('4','u',2,'attested_2plus'),('10','t',3,'attested_2plus'),('21','g',2,'attested_2plus'),('22','f',1,'single'),('24','d',4,'attested_2plus'),
('50','e',1,'single'),('51','i',2,'attested_2plus'),('62','ch',3,'attested_2plus'),('68','en',1,'doubtful'),('71','VE',2,'attested_2plus'),
('101','casa',1,'single'),('105','arma',1,'single'),('112','aque',1,'single'),('114','assegura',1,'single'),('116','algun',1,'single'),('176','nuestro',1,'single'),('184','noticia',1,'single'),('195','luego',1,'single'),
('202','respond',1,'doubtful'),('216','tanto',1,'single'),('242','españa',1,'single'),('257','embiad',1,'doubtful'),('268','principe',2,'attested_2plus'),('279','francia',1,'doubtful'),('302','S. Mag[esta]d',3,'attested_2plus'),
('333','orden',2,'attested_2plus'),('376','holanda',1,'single'),('377','hasta',1,'single'),('388','quenta',1,'single'),('392','frances(es)',1,'single'),('399','fuerça',1,'single'),('422','ministro',1,'single'),('428','particularmente',1,'single'),('436','italia',4,'attested_2plus'),('447','interes',1,'single')]
for s,v,n,st in new: K[s]=[v,'Descifrado ff. 176r-177r',st,n]
K['61'][2]='attested_2plus' if False else 'doubtful'; K['52']=['o','glose (2v) + Descifrado','attested_2plus',4]
K['60'][0]='ll(a)'; K['60'][1]='glose + Descifrado (grillos, valles = ll)'
K['64'][0]='que/qu'; K['@']=['l','glose (2 fois) + Descifrado','attested_2plus',3]; K['@t']=['r','glose + Descifrado','attested_2plus',6]
with open(D+'/key_v3.tsv','w',encoding='utf8') as f:
    f.write('sign\tvalue\tprovenance\tstatus\tn\n')
    for s in sorted(K,key=lambda s:(not s[0].isdigit(),int(s) if s.isdigit() else 0,s)): v=K[s]; f.write(f'{s}\t{v[0]}\t{v[1]}\t{v[2]}\t{v[3]}\n')
import collections
print(len(K),collections.Counter(v[2] for v in K.values()),collections.Counter(v[1] for v in K.values()))
