# C04 — validation par crib indépendant : passages de la lettre du 1/5/1714 cités par Malmström 1901 (pdf p. 39, 43, 44, 47),
# comparés au décodage de la table C03 (gelée AVANT la lecture de Malmström). Valeur C04 = valeur exigée par le mot de Malmström.
# python3 -I crib_malmstrom.py
import os
H = os.path.dirname(os.path.abspath(__file__)); C3 = os.path.join(H, '..', 'c03')
tab = {}
for fn in ('train_pairs.tsv', 'recon_pairs.tsv'):
    for l in open(os.path.join(C3, fn), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        f = l.rstrip('\n').split('\t')
        if f[1] == '-': tab.pop(f[0], None); continue
        tab[f[0]] = f[1].lower()
# (ligne, mot de Malmström, [(groupe, valeur exigée)])
W = [('700.9','svenska',[('53','s'),('179','we'),('47','n'),('292','ska')]),('700.9','nationen',[('741','nation')]),
 ('700.10','obeskrifligt',[('48','o'),('100','be'),('920','skrif'),('274','lig')]),
 ('700.11','skamlösa',[('917','skam'),('45','l'),('30','ö'),('168','sa')]),
 ('700.11','segervisor',[('169','se'),('259','ger'),('180','wi'),('171','so'),('80','r')]),
 ('700.13','Gud',[('583','gud')]),('700.13','stäcke',[('57','st'),('66','ä'),('35','c'),('132','k'),('39','e')]),
 ('700.14','föraktliga',[('550','för'),('320','ak'),('301','tliga')]),('700.14','högmod',[('42','h'),('30','ö'),('75','g')]),
 ('702.3','baron',[('99','ba'),('166','ro'),('81','n')]),('702.3','Görtz',[('1087','görtz')]),('702.3','kokat',[('130','ko'),('133','ka'),('59','t')]),
 ('702.3','holsteinska',[('292','ska')]),('702.3','interesset',[('630','in')]),('702.4','Tönning',[('59','t'),('30','ö'),('47','n'),('282','ning'),('245','en')]),
 ('702.4','i grund',[('43','i'),('581','grund')]),('702.4','raseradt',[('165','ra'),('169','se'),('284','radt')]),
 ('702.5','konungen af',[('653','konung'),('319','af')]),('702.6','Danmark',[('66','danmark')]),
 ('703.8','tigga',[('175','ti'),('41','g'),('119','ga')]),('703.8','fred',[('552','fred')]),('703.8','nesligt',[('149','ne'),('39','e'),('87','s'),('274','lig')]),
 ('703.8','hofvet',[('592','hof'),('309','wet')]),('703.9','alltför stolt',[('550','för'),('57','st'),('48','o'),('79','l'),('93','t')]),
 ('703.9','till dato',[('997','til'),('169','da'),('176','to'),('232','')]),
 ('703.12','prostituera',[('49','p'),('166','ro'),('53','s'),('175','ti'),('177','tu'),('248','era')]),
 ('703.13','gloire',[('41','g'),('121','lo'),('43','i'),('164','re')]),('703.13','mun',[('731','mun')]),('703.13','ej',[('39','e'),('97','y')]),
 ('703.13','öppna velat',[('29','ö'),('19','p'),('148','na'),('179','we'),('138','la'),('59','t')]),
 ('706.2','jag att min',[('618','iag'),('366','at'),('717','min')]),('706.3','undanflykt',[('1019','undan'),('40','f'),('79','l'),('97','y'),('30','k'),('59','t')]),
 ('706.3','torde E.',[('1002','tor'),('110','de'),('500','eders')]),('706.3','rätt',[('86','r'),('32','ä')]),
 ('706.4','något mål skada',[('759','något'),('46','m'),('33','å'),('70','h'),('45','l'),('914','skad'),('65','a')]),('706.4','jag',[('618','iag')]),
 ('706.5','jag ser … mitt … fångenskap',[('618','iag'),('169','se'),('86','r'),('145','mi'),('59','t'),('40','f'),('33','å'),('81','n'),('260','gen'),('293','skap')]),
 ('706.6','min välfärds',[('717','min'),('61','w'),('66','ä'),('45','l'),('74','f'),('32','ä'),('52','r'),('38','d'),('87','s')]),
 ('706.7','och lyckas',[('764','och'),('79','l'),('63','y'),('35','c'),('133','ka')]),('706.8','min likkista',[('717','min'),('685','lik'),('135','k'),('295','ista')])]
ok = wrong = unk = 0; out = []
norm = lambda v: v.replace('w','v').replace('j','i')
for lid, mot, gs in W:
    for g, v in gs:
        c3 = tab.get(g)
        if v == '': continue
        if c3 is None: unk += 1; out.append(f'{lid} {mot}: {g} non résolu en C03 → {v}')
        elif norm(c3) == norm(v) or (v in ('lik',) and False): ok += 1
        else: wrong += 1; out.append(f'{lid} {mot}: {g} C03 « {c3} » ≠ Malmström « {v} »')
n = ok + wrong + unk
print(f'groupes couverts par les citations de Malmström : {n} ; C03 juste {ok} ({ok/n:.0%}) ; faux {wrong} ({wrong/n:.0%}) ; non résolus {unk} ({unk/n:.0%})')
print(f'précision C03 sur les groupes qui avaient une valeur : {ok}/{ok+wrong} = {ok/(ok+wrong):.0%}')
print('\n'.join(out))
