"""Are the Palma expedition code, the prime minister's cabinet code and the colonial treasury code one alphabetical dictionary?
Counts pairs (word a in book A, word b in book B) whose alphabetical order disagrees with the order of their numbers, for every shift of B.
Offline. Values: hunt_2026-12-22/mpr/keys.json, hunt_2026-12-21/iberia_latam/README.md (Palma) and records 51414 and 51419 (cabinet, both glossed); draft = record 136000, the clear draft with the groups written above the words
(doubtful readings and the inflected forms are given by their dictionary word)."""
import unicodedata, random
nrm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha())
palma={8776:'agora',9818:'aqui',12322:'causa',14877:'deliberar',15698:'dever',15794:'dificil',16721:'enfraquecer',20379:'inimigos',22426:'metropole',23959:'partir',24025:'patria',24039:'patriotico',24288:'permanecer',25051:'primeiro',26154:'republica',26608:'sacrificar',27230:'situacao',28344:'transporte',29082:'vida',27137:'seu',20124:'incomodo',25196:'pronta',22281:'melhora',23181:'noticias',17484:'estado',23613:'organizacao',17912:'expedicao'}
cab={22395:'mesquita',22887:'nada',18247:'fazer',23132:'nomeacao',25317:'publicada',20990:'julgar',18130:'falar',17797:'excelencia',26003:'regressar',12384:'cedo',22049:'mantas',17709:'eu',20723:'ir',10460:'auto',21100:'la',16653:'encontrar',23114:'noite',26886:'seguinte',27454:'sousa',25450:'quatorze',18411:'ficar',16360:'ele',18124:'falar',25534:'questoes',20950:'jornal',15709:'deva',24909:'preocupar',26154:'republica'}
draft={11141:'boato',12755:'cifra',15746:'dia',26003:'regresso',18247:'fazer',24086:'pedido',24090:'pedir',23850:'para',10556:'avisar',27900:'tempo',18638:'forma',29170:'vir',20737:'ir',11469:'buscar',27244:'sob',26191:'reserva',27015:'ser',24846:'preciso',24777:'pouco',13945:'contente',19197:'governador',27024:'ser',12554:'chamado',18446:'fileira',22516:'ministro',10554:'avisado',27849:'telegrafar',17451:'esse',26219:'respeito',16091:'dizer'}
trea={4868:'adicionais',4918:'administracao',6158:'apresentar',6657:'assuntos',9787:'competencia',10190:'conselho',10484:'convocara',11180:'decreto',12448:'diuturnidade',14257:'exercicio',14870:'findo',15599:'governador',15606:'governo',17577:'lancados',17983:'liquidacao',18497:'marco',18645:'medidas',18916:'ministro',19601:'novas',19999:'ordenar',20611:'percepcao',20740:'pertence',21599:'promulgar',22191:'receitas',22610:'resolucao',23436:'sejam',24366:'tenham',24562:'tomadas',24867:'trinta'}
def bad(A,B,d):
    n=t=0
    for x,a in A.items():
        for y,b in B.items():
            a_,b_=nrm(a),nrm(b)
            if a_==b_: t+=1; n+=abs(x-y-d)>40; continue
            t+=1; n+=((x<y+d)!=(a_<b_))
    return n,t
if __name__=='__main__':
    print('internal order errors: palma',bad(palma,palma,0),'cabinet',bad(cab,cab,0),'treasury',bad(trea,trea,0))
    print('palma v cabinet, shift 0:',bad(palma,cab,0)); 
    r=sorted((bad(palma,cab,d)[0],d) for d in range(-8000,8001,10)); print(' best shifts',r[:8])
    print('same group and same word in both books:',[(k,palma[k]) for k in palma if cab.get(k)==palma[k]])
    print('palma+cabinet v draft 136000:',bad({**palma,**cab},draft,0))
    both={**palma,**cab,**draft}
    r=sorted((bad(both,trea,d)[0],d) for d in range(-9000,9001,10)); print('palma+cabinet v treasury, of',bad(both,trea,0)[1],'best shifts',r[:15],'shift 0:',bad(both,trea,0))
    rnd=random.Random(1); res=[]
    for _ in range(200):
        w=list(cab.values()); rnd.shuffle(w); c=dict(zip(cab,w)); res.append(bad(palma,c,0)[0])
    print('cabinet words shuffled, 200 runs: min',min(res),'median',sorted(res)[100])
