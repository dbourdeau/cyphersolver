"""Splits transcription_2.txt into words, applies key v4 unchanged and checks each word against its groups. word:groups[:note]"""
import csv, pathlib
H=pathlib.Path(__file__).resolve().parent
KF=next(p for p in (H.parent.parent/'key_sperling1679_v4.tsv',) if p.exists())
K={r['code']:r['value'] for r in csv.DictReader(open(KF,encoding='utf-8'),delimiter='\t')}
W={'N':('00143L','''[stå]:1:end_of_a_word_begun_on_142R,_not_counted i:1 lägret:3 för:2 Landskrona:1 dheras:3 förråd:4 på:1 fourage:4 skal:3 vara:2 stor:2 och:1 at:1 alt:2 ähr:2 ansedt:3 på:1 Malmö:1
medh:2 säkerhet:5 at:1 expediera:5:key_gives_expedira K.M:t:1 trompetare:5 om:1:first_figure_overwritten de:1 under:3 tiden:3 sändes:4 öfver:3 Tunbyholm:6'''),
'H':('00135R','''som:2 migh:2 synes:3 declinera:5 de:1 gierna:3 til:2 at:1 svara:3 och:1 imedlertidh:6 sökia:3 dhe:2
deras:3 vanlige:4 konster:4 at:1 debauchera:6 folket:4 til:2 at:1 taga:2 tienst:3''')}
T={'N':[],'H':[]}
for l in open(H/'transcription_2.txt',encoding='utf-8'):
    if l[0]=='#': continue
    p=l.split()
    T[p[0][0]]+=[(p[0],g) for g in p[1:] if g!='/']
for k,(leaf,w) in W.items():
    i=0; n=0
    with open(H/f'reading_{leaf}.tsv','w',encoding='utf-8') as f:
        f.write('line\tword\tgroups\tkey_v4_output\tnote\n')
        for x in w.split():
            q=x.replace('K.M:t','K.M;t').split(':'); word=q[0].replace(';',':'); c=int(q[1]); note=q[2].replace('_',' ') if len(q)>2 else '-'
            gs=T[k][i:i+c]; i+=c; n+=word[0]!='['
            f.write('\t'.join([gs[0][0],word,' '.join(g for _,g in gs),''.join(K.get(g,f'<{g}>') for _,g in gs),note])+'\n')
    assert i==len(T[k]),(k,i,len(T[k]))
    print(leaf,'groups',i,'words',n)
