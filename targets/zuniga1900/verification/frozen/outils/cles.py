"""Écrit final/cle-Z.tsv, cle-P.tsv, cle-G.tsv (groupe, valeur, n, grade). Sources : pièces à clair seulement."""
import sys;L=sys.argv[1];sys.path.insert(0,L+'/outils')
from contextes import *
from collections import Counter
C,T,sd=prep(L);V,A=apprend(C,T,Z,sd);K=cle(V);N={g:sum(1 for k in Z for t in C[k] if t[0]=='g' and t[1]==g) for g in K}
def d(s):
    s=s.split();return {a:b for a,b in zip(s[::2],s[1::2])}
FIX=d('''31 b 39 bli 57 clu 64 cha 76 dre 85 eg 87 el 9 ac 14 ag 97 et 102 ez 103 fe 106 fi 107 fo 108 fu 115 fre 119 g 128 gle 132 gra 135 gro 136 gru
141 ho 148 ie 153 il 154 im 161 il 165 iz 171 ju 197 ña 200 ño 204 ob 213 ol 219 os 223 oy 233 pli 235 plu 251 rre 252 rri 253 rro 274 tri 275 tro 287 ul 299 v 306 x 314 ye 318 z
326 ado 334 ciones 335 dad 336 sion 346 esa 366 advertido 371 anterior 372 antecedente 376 aprehensiones 387 ayer 397 casa 398 carcel 399 causa 407 conforme 413 cuando 418 desde 437 favor
466 juez 477 mañana 480 menos 484 mucho 486 con 487 muy 488 nada 490 necesario 497 oficina 499 ordenes 506 preso 511 publicacion 524 segun 526 sinembargo 534 tanto 555 camara 559 congreso 561 contador
565 general 567 gobiernogeneral 571 jefe 573 juzgado 578 magistrado 603 tesoreria 604 tesorero 606 tribunalsuperior 608 portelegrafo 609 porcorreo 640 contestacion 654 mexico 593 presidente 43 bre 243 qui 144 ia 67 cho 59 cre 47 c''')
DROP=set('8 30 137 163 164 216 231 273 295 308 342 359 374 90 496 515 315 614 704 755 246x 278 301x 27x 19 3 10 262x'.split())
with open(L+'/final/cle-Z.tsv','w') as f:
    f.write('groupe\tvaleur\tn_groupe\tn_aligne\tgrade\n')
    for g in sorted(set(K)|set(FIX),key=int):
        if g in DROP or int(g)>700:continue
        v=FIX.get(g,K.get(g));k=V[g][v];n=N.get(g,0)
        f.write(f"{g}\t{v}\t{n}\t{k}\t{'confirmee' if k>=2 else 'unique'}\n")
PK='''58 cion 1 81 a 3 92 al 1 93 an 1 97 ar 1 106 ba 1 108 bi 1 109 bo 1 121 c 3 124 ci 2 125 co 9 126 cu 2 138 da 2 139 de 5 143 dra 1 137 d 1 147 d 1 148 e 2 158 el 1 191 go 2 199 gre 1 205 he 1 207 cho 1
219 im 1 229 iz 1 236 k 1 237 l 6 238 la 2 239 le 1 240 li 2 241 lo 1 243 m 1 244 ma 3 246 mi 2 249 n 5 250 na 1 251 ne 1 253 no 2 254 nu 1 261 o 1 289 po 1 299 pro 1 302 que 3 304 r 4 306 re 3 307 ri 1 310 rra 6 315 s 5 316 sa 1
317 se 1 319 so 2 320 su 1 322 ta 3 323 te 5 324 ti 2 325 to 1 326 tu 1 332 tra 1 353 us 1 360 va 1 361 ve 1 362 vi 1 372 ya 1 373 ye 1 375 yo 2 377 z 1 405 presidente 3 445 sonora 1 164 es 1 64 ento 1'''.split()
with open(L+'/final/cle-P.tsv','w') as f:
    f.write('groupe\tvaleur\tn\tgrade\n')
    for a,b,n in zip(PK[::3],PK[1::3],PK[2::3]):f.write(f"{a}\t{b}\t{n}\t{'confirmee' if int(n)>1 else 'unique'}\n")
t='noticiasdeultimahorahacenesperarqueanimossetranquilicenconvienequeprensaamigamoderesusataques'
g=[x[1] for x in C['17420']];print(len(t),len(g))
if len(t)==len(g):
    G={}
    for a,b in zip(g,t):G.setdefault(a,Counter())[b]+=1
    print({a:dict(c) for a,c in G.items() if len(c)>1})
    with open(L+'/final/cle-G.tsv','w') as f:
        f.write('groupe\tvaleur\tn\n')
        for a in sorted(G,key=int):f.write(f'{a}\t{G[a].most_common(1)[0][0]}\t{sum(G[a].values())}\n')
