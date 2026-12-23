"""Final table: values set by hand from align.txt / key_auto.tsv (learning letters V6, V7, V8 only), with the count of occurrences in them."""
import collections
from learn import cipher
K='''80 a;81 a;82 e;83 e;84 i;85 i;86 o;87 o;88 u;89 u;fa a;fi i;fo o;fu u;yi i;yo o
21 b;79 b;78 c;mo c;77 d;24 f;76 f;75 g;25 g;74 h;mu j;27 l;73 l;28 m;72 m;29 n;71 n;10 p;12 r;20 r;13 s;19 s;22 s;14 t;ma t;15 x;18 j;17 z;16 y
67 as;68 es;69 is;70 os;far us
ra ba;re be;ri bi;ro bo;ru bu
xa ca;xe ce;xi ci;xo co;xu cu
Ja da;Je de;Ji di;Jo do;Ju du
58 fe;59 fi;61 fu
52 ga;55 go;56 gu
62 cha;65 cho
na la;ne le;ni li;no lo;nu lu
la ma;le me;li mi;lo mo;lu mu
ba na;be ne;bi ni;bo no;bu nu
47 pa;48 pe;49 pi;50 po;51 pu
32 ra;33 re;34 ri;35 ro
37 sa;38 se;39 si;40 so;41 su
42 ta;43 te;44 ti;45 to;46 tu
pe ya;pi ye;pu yo;X yu
12^ rr;20^ rr;32^ rra;73^ ll;27^ ll;71^ ñ
fir que;fer que;fir# qui;fer# qui
101 aviso;103 assi;115 alguno;115_ alguna;117 agora;118 adelante;124 bien;135 bueno;140 suspension;141 su magestad;146 sospecha;150 servicio;151 señor;158 saboya;167 tanto;170 tambien;174 vuestra excelencia
99 aunque;go como;bri duque;pun marques;ful dios;Zal qual;Zel quanto;Zi quando;hol carta;yan otro;yan_ otra;lis nuestro;lis_ nuestra;lan_ ninguna;lin necesario;lin_ necesaria;pra mente;plo luego;lun nueva;xin despues;dor castigo;fan_ engaña;gru consideracion;f prudencia;lasp mande;ben don francisco de castro;cor roma;H proposicion;I platica;Zen rey de francia;Zil rey;V principe;x piamonte;B para que;fel daño;ble discurso;gil consejo;pli lugar;pri muy;pru mismo;fle embaxador;Jan dara;xil dicho;dan conviene;yun ocasion;yol opinion
97~ libertad;38~ francia;37~ fuerte;32~ fuerza;89~ italia;81~ invencion;16~ estado;13~ españa;14~ esperanza;138~ español;66~ gente;71~ hombre;39~ flandes;18~ exercito;52~ fundamento;96~ licencia;24~ frances;12~ esguizaro;79~ inteligencia;200~ 200;22~ 22;4~ 4;6~ 6'''
DOUBT={'ma','mu','mo','22','28','24','far','Jan','gil','lun','X','ben','158','Zi','99','I','14~','fan_','I','yan_','62','46','xu','fu','fi','yi','yo','69','85','87','89','25','20^','32^','27^','71^'}
cnt=collections.Counter(t for n in('V6','V7','V8') for p in cipher(n) for t in p)
key={}
for part in K.replace('\n',';').split(';'):
    t,v=part.split(' ',1); assert t not in key,t; key[t]=v
if __name__=='__main__':
    with open('key.tsv','w') as f:
        f.write('group\tvalue\tn_learning\tstatus\n')
        for t,v in key.items():
            n=cnt[t]; st='probable' if n<2 or t in DOUBT else 'attested'
            f.write(f'{t}\t{v}\t{n}\t{st}\n')
    print(len(key),'values; groups of the learning letters without value:',{t:n for t,n in cnt.items() if t not in key}); print('in key, absent from learning:',[t for t in key if not cnt[t]])
