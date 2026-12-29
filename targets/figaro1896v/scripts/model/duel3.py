import re
s=open('duel.py',encoding='utf-8').read();exec(s[:s.index('AL=dict(')])
N=dict(BASE,larvo='adorable',erdo="t'aime",erco="t'adore",milo='en toi',mijo='avec toi',mifo='pour toi',galda='sexe',galbo='sexe',mito='tes',larjo='long',larto='froid',drijo='reste');N.pop('larmo')
N2=dict(N,larjo='longue',nuba='nuit',galda='coeur',galbo='bouche',larpo='ravi',drito='souhaite')
AL=dict(larjo="long|longue|bien|beau|doux|affreux|mauvais|grand|triste|calme",lardo="triste|mauvais|affreux|long|sombre|maussade",erto="affreux|passe|neige|mauvais|long|horrible|change|m'ennuie",
 nuba="nuit|nuits|santé|chambre|promenade|journée|patience|soirée|absence",nula="photo|portrait|fleur|fleurs|longue|carte|violette|dépêche|boucle|hier|bague",nufa="lettre|photo|nouvelles|réponse|portrait|fleurs|dépêche|nuit",nuda="femme|amant|maîtresse|amie|épouse|âme|mari|fiancée",
 larxo="longue|bonne|chère|petite|intime|dernière|tendre",larfo="fatigué|malade|seul|heureux|content|inquiet|souffrant",rufa="reçue|hier|matin|demain|soir|aujourd'hui")
AL={k:v.split('|') for k,v in AL.items() if k in OCC};P=prior(sorted({p for v in AL.values() for p in v}),'pri2.json')
for w in AL:print('%-5s %2d '%(w,len(OCC[w])),' || '.join(' '.join('%s:%.1f'%(p,s-v[0][0]) for s,p in v[:6]) for v in (judge(w,AL[w],d,P) for d in(N,N2))),flush=True)
