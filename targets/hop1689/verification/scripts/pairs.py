import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
def cut(st,a=None,b=None):
    """keep C tokens; a/b: start after W containing a, stop at W containing b"""
    out=[];on=a is None
    for p,n,k,v in st:
        if k=='W':
            if a and a in v: on=True; continue
            if b and b in v and on: break
            continue
        if on: out.append(v)
    return out
S1c="ouvertures die hem wegens den keyser waeren gedaen tot een seer naeuwe alliantie met den staet nyet alleen geduyrende den jegenwoordigen oorlogh maer oock nae dat deselve door een vrede sal wesen getermineert tot"
S2c="en verseeckerheyt vande selve vrede"
S3c="aentebieden om met deselve aentegaen een offensive ende defensive alliantie jegens den koningh van vranckryck ende syne adherenten geduyrende desen jegenwoordigen oorlogh ende voorts na het eyndigen van denselven oorlogh een perpetuele defensive alliantie jegens denselven konigh tot stricte observantie vande vrede die na t eyndigen van den voorsz oorlogh sal wesen gemaeckt"
S4c="op dat daer door de voorsz alliantie te efficacieuser ende syne keyserlyke mayt te bequamer gemaeckt werde om den oorlogh nevens haer hoog mog des te kragtiger jegens den koningh van vranckryck haren gemenen vyand te konnen voeren ende sal tot dien eynde"
S5c="toegesonden werden een behoorlyck pouvoir ende sal desen mitsgaders d articulen volgende hier nae aen t eynde deser geinsereert hem dienen voor instructie behoudelyck dat hy soo veel doenl sal trachten de sake soodanigh te beleyden dat het articul spreeckende van het persuaderen van de heeren churfursten by minnelyke wegen om den koningh van hungarien tot rooms koningh te eligeren om alle jalousies in t ryck voortekomen niet in het tractaet werde geinsereert maer dat syne mayt sigh late contenteren dat haer hoog mog tselve tsy by missive ofte andersints syne keyserlyke mayt toeseggen ende beloven ende indien tselve niet doenlyck ofte uytwerckelyck mochte syn dat in allengevalle het selve articul benevens het naest voorgaende en volgende articul meldende vande successie van monarchie van spagnen in het auguste huys van syne keyserlyke mayt ende het beletten vande wettige electie die op den koningh van hungarien soude mogen vallen apart verhandelt ende by wege van separate en secrete articulen buyten het tractaet van alliantie geteeckent en gesegelt mogen werden ende in gevalle het mochte komen te gebeuren dat de vrede met den teurcksen keyser voor het aengaen vande voorsz alliantie niet soude mogen wesen gesloten dat in sulcken gevalle den voorn heere hop voor al sal besorgen dat haer hoog mog door de diversie van syne keyserlyke mayts wapenen jegens den turcsen keyser het effect vande voorsz alliantie jegens den koningh van vranckryck niet kome te verliesen ende mitsdien sal stipuleren dat syne keyserlyke mayt geduyrende den voorsz oorlogh met den turck gehouden sal wesen jegens den koningh van vranckryck boven syne guarnisoenen effectivelyck te onderhouden ende in tvelt te brengen soodanigen aental van militie soo te voet als te paert daer tselve meest van noden sal syn als tot den meesten afbreuck ende krencking vande vyant tot bereyckinge van het oogwit vande voorsz alliantie en het effect van de munsterse osnabrugse en pyreneesche tractaten in deselve gemelt sal werden gerequireert"
def get():
    body=stream('0179D',8,'0180D',9)
    s1=cut(stream('0179D',8,'0179D',11),'bericht','bevestinge')
    s2=cut(stream('0179D',11,'0179D',12),'bevestinge','breeder')
    s3=cut(stream('0179D',15,'0179D',21),'Majt','wyders')
    s4=cut(stream('0179D',25,'0180G',2),'sluyten','gem.')
    s5=cut(stream('0180G',3,'0180D',9),'Hop',None)
    LA=open(R+'clair-isole/L1_A.txt',encoding='utf8').read().split('\n')
    A1=[l for l in LA[:160] if not l.startswith('#')]; A2=[l for l in LA[160:172] if not l.startswith('#')]
    an1=cut(stream('0181D',1,'0183D',4)); an2=cut(stream('0183D',5,'0183D',25))
    return [(s1,norm(S1c)),(s2,norm(S2c)),(s3,norm(S3c)),(s4,norm(S4c)),(s5,norm(S5c))],[(an1,norm(' '.join(A1))),(an2,norm(' '.join(A2)),True)]
if __name__=='__main__':
    b,a=get()
    for x in b+a: print(len(x[0]),len(x[1]),x[0][:6],x[1][-4:])
