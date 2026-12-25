G="49 et;25 dis;662 si;1049 pe;750 la;266 crain;1178 te;784 que;363 quon;537 ne;771 trait;107 ât;10 à;837 notre;541 in;1231 sçu;146 ces;1335 vingt;1326 un;347 baillages;1277 forme;51 ba;590 ss;454 e;M276 Baviere;412 quil;566 y;923 au;543 ra;3 ce;460 sujet;D121 la Cour I.;1009 les;468 pre;491 ves;160 four;570 ni;342 es"
D="865 le;992 de;942 nous;962 en;722 du;674 che;867 tri;828 une;1250 restitution;1001 d';1173 des;621 ri;735 occup;478 dans;100 c;976 pla;1314 trois;472 plu;1021 garantie;1164 etat"
P="1209 con;139 siste;95 sion;636 faire;921 n;18 accommodement;1304 cours;860 mediat;109 sur;1284 ta;1151 pi;35 rien;512 esperer;721 entier;306 faut;1038 der;1258 parti;846 quel;526 con;1039 maison;585 tro;726 e;1072 change;834 contre;34 t;851 partage;1322 mille;1315 cent;1324 cinquante;832 qui;1044 tu;896 doi;906 ouv;376 eux;789 sommes"
with open("cle-gelee.tsv","x") as f:
    f.write("nombre\tvaleur\tgrade\n")
    for g,s in(("G",G),("D",D),("P",P)):
        for x in s.split(";"):
            n,v=x.split(" ",1); f.write(f"{n}\t{v}\t{g}\n")
print(len(G.split(";")),len(D.split(";")),len(P.split(";")))
