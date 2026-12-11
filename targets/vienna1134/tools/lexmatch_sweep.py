import re,sys
src=open('transcription_E.md',encoding='utf8').read()
lines=re.findall(r'dipl\. `([^`]*)`',src)
G={'a':'z','b':'bʰь','c':'σ','d':'∂ꝺ','e':'∂','f':'ꝼꞩ','g':'8g','h':'hʰ','i':':','l':'ꞁ','m':'ɯ','n':'nυuɥ','o':'ꝍ','p':'ʔ','q':'ꝗ','r':'ɥz','s':'ꞩꝼ','t':'ꞁt','u':'uυ','v':'uυ'}
words="""miel vin uin sel cire oile ais aus porion sage sauge rue ache betone plantain ortie mauve malue fenoul fenouil comin enchens encens vinaigre aisil lait saim sain oint fer cuire cuis cuit triblier tribler broier broie emplastre metre mete met sor loier loie tant que ior ieun jun puevre poivre ouef oef aue eaue garra garist boive boiue bure blanc lonc caud caut cier pren mal ieus oeus dolor dolour chief cief dens ventre toux tous plaie fievre fieure goute gote piere rose chancre cancre verm vers morsure chien cien orge auoc auec avoec farine forment flor pain pouldre poudre pure puree ius jus sanc sanq sanc oignement onguent ongnement uerte uert vert herbe herbes racine raine fuelles fueilles fuelle foille fuelle mirre mente menthe persil peresil yerre ierre lis lys rose roses cumin poree poreau ail aillie garlic auloine aloine aluine absinthe sauine sabine olive oliue cendre cendres fiel fel miel mel chaut chaude caude froide froit seche sec fres fresche nuef noef tiede tieve cler clere boulir bolir boile boillie destemprer destrempe destempre tempre mesle meslee meller ensamble ensanle ansamble puis apres matin soir trois ior iors jors nuit vespre lavera lave laue lever ventouse saigne sainier pissier piss pisse urine orine ardor ardour arsure brulure brusleure escaudure espine fistle festre festle cancre lepre rogne teigne tigne gale galle roigne gratele grate dartre emoroides morois flux menisom menison vomir toussir tous rume reume esternuer nes narines oreilles orelles oreille dent dens gencives gorge squinance esquinancie col pis mamele mameles cuer cuers foie fie rate ventre boiele boiaus vessie rains rein reins matrice marris nature flors fleurs enfant femme feme home homme cheval caval pie piet coltsfoot mellisse eruca senevé seneve moustarde mostarde poivre gingembre canele cannelle girofle comin anis saffran safran ris lin linuise lineuse semence grain grains grainne fourment orge auaine avaine segle feves pois lentilles veces chol cols chou coles porees ortie ortrie urtie
""".split()
words=sorted(set(words))
def toks(l):
    l=l.replace('~','').replace('^','').replace('.:.','|').replace(':::','|')
    l=re.sub(r'\[[^\]]*\]','?',l)
    out=[]
    for ch in l:
        if ch in ' .,':
            continue
        out.append(ch)
    return out
for li,l in enumerate(lines,1):
    t=toks(l); s=''.join(t); hits=[]
    for w in words:
        if len(w)<4: continue
        L=len(w)
        for i in range(len(t)-L+1):
            mm=0
            for k,c in enumerate(w):
                g=t[i+k]
                if g=='?': mm+=0.5; continue
                if g not in G.get(c,''): mm+=1
                if mm>(1 if L>=6 else 0): break
            if mm<=(1 if L>=6 else 0):
                hits.append((i,w,''.join(t[i:i+L]),mm))
    print(f'l.{li}:',' '.join(f'{w}@{i}[{g}]{"*" if m else ""}' for i,w,g,m in hits))
