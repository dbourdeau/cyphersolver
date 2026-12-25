"""Sets the words of the period gloss beside the frozen readings of 134 and 157L (rule: GLOSS_RULE.md). The readings are not edited.
Gloss word lists: '-' = the glossator wrote nothing for this word; a trailing '!' = word or form differs.
In 157L the glossator has the two nouns the other way round (artillery, infantry); here 368 is set beside 'infanteriet' because the artillery is spelled out in cipher."""
import csv, collections, pathlib
H=pathlib.Path(__file__).resolve().parent
G={}
G['00134']='''när min ùth sände ifrån lÿbeck - infinner
och tro dee meste att dhet will gälla Malmö låter iag effter möÿligheten medh all flÿt sättia alt i sådant skick
medh gudz mechtige! bÿstånd tillbörligen kunna taga emot dhem och giöra een kräfftig motwärn
af alt dedh som K:Mtt allernådigst befaller låtas! uthùr acht ùthan alt behörigen observeras hwadh som till säkerheten och defension! requireras fouragen minskas - handen
materien till at brijnna der medh afftager iag låter nù ùnder prætext af at giöra någon provision för Kongl:Mtt armé ùthdela 1000 tunnor sädh åt borgarne
genast skole förwandla till tort brödh på slottet har iag redan till en 3000 liß:lb af det slaget till redz förutan inemot 300 tunnor miöhl som der och äre
om något föreFaller skall brödet intet trÿta
annan provision will iag effter möÿligheten förwara på slottet
intett kunna hindra eller divertera folcket ifrån defensionen stÿckerne äre desponerade@ at fienden skole! få nog at giöra innan han får post när under festningen ammunitionen har iag så fördelt
icke allenast medh gudz hielp kan wara wäll förwarat ùthan och altÿdh widh handen in summa här skall intet fela på almenskligh försorg
willia wÿ förwenta af gudz handh och intet tenckia på annat än hùrù wÿ troligen kunna tiena Kongl:Mtt så lenge wÿ lefwa
besegla samma trohet - wårt lif och blodh'''.replace('äre desponerade@','äre - desponerade')
G['00157L']='''uthaf dem! Danske trompetaren dette kunnat uthleta at fiendens fullkåmbtlige dessein är at tentera här på Malmö så snart Wattnet blir reent och då skall fotfolcket medh ammunition och artolleriet under faveur af flottan debarqveras widh Limhambn
mihl härifrån
cavalleriet gå landwägen frå Helsingborg och Landscrona och om Kongl:Mtt kommer oss till secours kunna de således deste snarare salvera infanteriet och artolleriet på skeppen och - taga retraiten åth Landzcrona
ruinera staden medh eeldh
alla brennande materier skohle feela dem tÿ hùsen blifwa tohma nogh
fiendens dessein är at komma allenast medh a men! till denne Entreprise!'''
T={}
for k in G:
    R=list(csv.DictReader(open(H.parent/f'reading_{k}.tsv',encoding='utf-8'),delimiter='\t')); g=G[k].split()
    assert len(R)==len(g),(k,len(R),len(g),[(r['word'],x) for r,x in zip(R,g)][-30:])
    out=[]; c=collections.Counter()
    for r,x in zip(R,g):
        s='not glossed' if x=='-' else 'differs' if x[-1]=='!' else 'agrees'
        out.append([r['line'],r['word'],r['groups'],r['key_v4_output'],r['status'],x.rstrip('!'),s]); c[r['status'],s]+=1
    with open(H/f'compare_{k}.tsv','w',encoding='utf-8') as f:
        f.write('line\tword\tgroups\tkey_v4_output\tstatus_in_frozen_reading\tperiod_gloss\tresult\n'+''.join('\t'.join(o)+'\n' for o in out))
    print(k,len(R),dict(c))
    print([(o[1],o[5]) for o in out if o[6]!='agrees'])
