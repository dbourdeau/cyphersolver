"""key.tsv: values set by hand from align.txt (learning letters N16 N17 N8 N9), plus values inferred from the regular rows (status grid)."""
import collections
rows={1:'sa se si so su',6:'tu to ti te ta',11:'ja je ji jo ju',16:'ma me mi mo',20:'bu bo bi be ba',25:'da de di do du',30:'ga ge gi go gu',35:'hu ho hi he ha',40:'ua ue ui uo uu',45:'ya ye yi yo yu',50:'cu co ci ce ca',55:'fa fe fi fo fu',60:'na ne ni no nu',65:'pu po pi pe pa',70:'ru ro ri re ra',75:'za ze zi zo zu',80:'lu lo li le la',85:'blu blo bli ble bla'}
key={}
for a,v in rows.items():
    for i,s in enumerate(v.split()): key[str(a+i)]=s
for i,v in enumerate('u o i e a'.split()):
    key[f'{65+i}~']='pl'+v; key[f'{70+i}~']='x'+v; key[f'b{70+i}']='tr'+v
W='''20~ mu;V e;E e;90 e;90_ a;303 a;r o;96 o;d u;98 u;m i;99 y;q n;94 l;95 m;97 s;289 s;311 r;f r;D d;C x;A c;& a
100 qua;101 que;102 qui;500 que;501 que;502 que;504 de;505 de;pe bre;sa dra;se dre;le cre;te: fre;Ke pre;Ko pro;xu gra
sas rey de francia;res rey;dir francia;pes rebelde;212 estado;231 orden;tros conde;des mas;gar fuerza;172 duque;174 duque de lorena;177 duque de mantua;134 galera;136 gente;140 guerra;dar flandes;bus mando;que caso;192 efecto;144 dicho;vu como;xos servicio;Ja bien;ros reyno;tos reyno;mes necesario;mes_ necesario;gor fortificacion;237 para;238 para que;rir_ intenta;be_ alli;124 daño;na camino;na_ encamina;219 obediencia;tus sede apostolica;Jus muy;per infanteria;qua carta;280 quando;rer inteligencia;nu catolico;por inglaterra;pir ingles;112 conforme;gal voluntad;123 cuidado;ce adelante;ga aviso;cil tiempo;166 diligencia;Jer_ hermana;ris reyna;189 ducado;mis negocio;fe assi;mas necesidad;162 dinero;vi comision;fu autoridad;251 platica;233 otro;pas razon;ror intencion;240 parte;bol tambien;gol vuestra;274 prudencia;Jal vos
L a;Zz a;302 c;303 a;305 e;306 l;307 o;310 i;503 que;506 de;505 de;72: rri;81x llo;84x lla;he archiduque alberto;hi cri;fe assi;cas manera;ga_ avisa;be alla;ca aca;gil_ vuestra
Zx a;507 de;li cri;yer italia;Lus muy;223 ocasion;242 paz;210 esperanza;285 quietud;206 esguizaro;yas socorro;gus mucho;qui castillo;143 hombre;ful virrey;129 despacho;250 plaza;Jir herege;bes lugar;Jer italia'''
for p in W.replace('\n',';').split(';'):
    t,v=p.split(' ',1); key[t]=v
def toks(n): return [t for l in open(f'transcriptions/{n}_cipher.txt') for t in l.split() if t!='/' and t[-1] not in '^@']
cnt=collections.Counter(t for n in('N16','N17','N8','N9','N6','N19','N20','N23','N7') for t in toks(n))
if __name__=='__main__':
    with open('key.tsv','w') as f:
        f.write('group\tvalue\tn_learning\tstatus\n')
        for t,v in key.items(): f.write(f"{t}\t{v}\t{cnt[t]}\t{'grid' if not cnt[t] else 'attested' if cnt[t]>1 else 'once'}\n")
    print(len(key),collections.Counter('grid' if not cnt[t] else 'attested' if cnt[t]>1 else 'once' for t in key)); print({t:n for t,n in cnt.items() if t not in key and t.rstrip(':') not in key}); print(sum(cnt.values()))
