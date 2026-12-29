from pick import *
BASE=dict(erzo='reçu',ezi='pas',driko='suis',drilo='es',drimo='est',flero='lettre',fleros='lettres',larco='jour',drivo='veux',larso='bon',frapa='amour',flebo='voyage',miro='mon',miso='ton',mito='mes',esbo='sans',erbo='envoie',driso='espère',erxo='dire',
 fraxa='lèvres',drixo='être',galko='souvenir',drito='fais',migo='avec toi',lardo='triste',larto='froid',larmo='désolé',frata='baisers',frada='temps',mico='à toi',mivo='de toi',mifo='en toi',larpo='merci',drijo='serai',larko='content',drido='voir',galbo='bouche')
AL=dict(erdo="chérie|t'adore|adorée|aimée|toujours|partout|t'aime|adore|t'embrasse|ange|amie",erco="t'aime|t'adore|bonheur|ange|chérie|amie|t'embrasse|aime|amour|toujours|espoir",
 mixo="toute|t'aime|t'adore|bien|encore|mille|te|t'embrasse|beaucoup|tout|partout",larzo="partout|fou|seule|follement|toujours|partout partout|passionnément|ardemment|folle",
 milo="à toi|avec toi|en toi|près de toi|toi|dans toi|t'aime|pour toi|toute",mijo="à toi|avec toi|en toi|près de toi|toi|là|pour toi|fidèle",mizo="avec toi|à toi|près de toi|toi|sans toi|moi|nous",
 larvo="heureux|délicieuse|délicieux|merci|bonne|longue|adorable|ravi|charmante|exquise|content",erfo="écris|embrasse|donne|aime|reçu|pense",erso="lu|reçu|vu|aimé",ervo="embrasse|baise|donne|aime|t'embrasse",erto="affreux|passe|long|triste|reviens",
 drico="attends|arrive|aurai|reçois|espère|recevras|annonce|reçu|compte sur",dribo="pars|arrive|suis|ai|rentre|puis|reviens|ai été",apo="bientôt|demain|hier|lundi|ce soir|tantôt|ta",ano="hier|matin|demain|soir|encore|ce matin|aujourd'hui|enfin|ici",azo="soir|matin|nuit|ce soir|midi|demain|jour",
 capro="demain|enfin|pour|hier|donc|ce soir|aujourd'hui|déjà",fraza="cheveux|photo|mèche|lettre|portrait|fleurs|boucle",nufa="réponse|lettre|photo|nuit|prochaine|dépêche|longue lettre|adresse",galda="coeur|corps|sexe|queue|bouche|âme|verge|membre|langue",frasa="caresses|caresse|lèvres|fleurs|pensées|tendresses|baisers|seins|langue",frava="coeur|âme|corps|tendresse|petit|yeux|seins|adoré",
 flego="nouvelles|revoir|retour|réponse|rendez-vous|repos|lettre",nuba="nuit|chambre|attention|santé|promenade|toilette|prudence|journée",larjo="longue|bien|grande|bonne|très|attention|long",cagro="car|te|et|je|mais|parce que|puisque|si|quand",cabro="car|et|mais|si|quand|pour|puisque",cacro="comme|et|mais|que|si|quand",desvo="que|es|toi|toujours|loin|pour|c'est toi|tu es",nula="longue|intime|très|si|chère|bonne|hier",drizo="être|vivre|jouir|embrasser|baiser|dormir|coucher|sentir")
AL={k:v.split('|') for k,v in AL.items() if k in OCC}
P=prior(sorted({p for v in AL.values() for p in v}),'pri2.json')
def cont(e):
    try:return bool(e)
    except:return 0
V=[dict(BASE),dict(BASE,erdo="t'adore",erco="t'aime",larzo='fou',milo='à toi',mijo='à toi'),dict(BASE,erdo='chérie',erco='amie',larzo='partout',milo='à toi',mijo='à toi')]
for w in AL:
    print('%-5s %2d '%(w,len(OCC[w])),' || '.join(' '.join('%s:%.1f'%(p,s-v[0][0]) for s,p in v[:5]) for v in (judge(w,AL[w],d,P) for d in V)),flush=True)
