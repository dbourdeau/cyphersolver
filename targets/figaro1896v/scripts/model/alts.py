from pick import *
ALT={
'galda':'coeur|corps|amour|bouche|sexe|membre|queue|ventre|gorge|langue|seins',
'galbo':'bouche|corps|coeur|sexe|bijou|ventre|gorge|nid|petit|langue|seins',
'milo':"à toi|en toi|toi|près de toi|avec toi|t'aime|t'adore|pour toi|fou|dans toi|sur toi",
'mijo':"à toi|en toi|toi|près de toi|avec toi|t'aime|t'adore|pour toi|fou|là|aimé",
'mico':"à toi|en toi|toi|près de toi|avec toi|t'aime|t'adore|pour toi|fou|tien|fidèle",
'mifo':"pour toi|en toi|à toi|avec toi|toi|ma|moi|pour moi|en moi|mille",
'migo':"avec toi|pour toi|à toi|toi|avec moi|près de toi|de toi|souvent",
'mivo':"de toi|avec toi|à toi|pour toi|demain|ici|prochaine",
'mizo':"avec toi|à toi|toi|près de toi|mari|sans toi|te|nous|moi|enfin",
'mixo':"mille|encore|toute|tout|t'aime|t'adore|bien|moi|te|bon|beaucoup|toi",
'mito':'mes|tes|mille|les|des','miso':'ton|mon|ta|ma|ce|un','miro':'mon|ton|ma|un',
'frata':'baisers|baiser|caresses|baise|tendresses|embrasse',
'frasa':'caresses|baisers|tendresses|caresse|lèvres|langue|fleurs|seins|pensées',
'fraxa':'lèvres|langue|yeux|seins|bras|mains|pieds|cheveux|baise|jambes',
'frava':'coeur|âme|tendresse|corps|amour|petit|caresses|ami|seins|bras',
'fraza':'cheveux|mèche|photo|lettre|fleurs|poils|nouvelles|portrait|dépêche',
'frada':'temps|voyage|ciel|jour|séjour|journée|santé|trouve',
'frapa':'amour|coeur|bonheur|ange|âme',
'erdo':"chérie|adorée|partout|toujours|ange|aimée|amour|mignonne|amie|et",
'erco':"ange|chérie|adorée|amie|bonheur|amour|espoir|trésor|aimée|t'aime",
'larzo':"fou|partout|toujours|follement|seule|ardent|passionnément|tendrement|entière",
'larvo':"heureux|délicieux|délicieuse|adorable|chère|bonne|longue|charmant|ravi|merci|content",
'larmo':"triste|inquiet|désolé|malade|seul|ennuyé|pas|pauvre|navré|malheureux",
'larpo':"merci|reconnaissant|ravi|heureux|content|touché|bonne|longue|fier",
'larko':"content|heureux|ravi|sage|libre|tranquille|calme|fier",
'larso':"bon|beau|bonne|belle|grand|long|attention|doux",
'larjo':"longue|long|grand|grande|bonne|bon|beau|bien|très|triste|superbe",
'larto':"froid|mauvais|triste|affreux|beau|chaud|sombre|inquiet",
'lardo':"long|triste|dernier|mauvais|doux|gris|pluie|vilain|affreux|trop",
'larxo':"mauvaise|longue|pas|mieux|seul|bien|sans|entière|perdu|petite",
'larco':"jour|matin|soir|jours|journée|ennui|chagrin|lettre",
'galko':"souvenir|photo|portrait|parfum|lettre|baiser|pensée|goût|fleur|dépêche|rêve",
'drito':"fais|fait|faire|faites|avoir|aurai|ai|dis",
'driko':"suis|reste|bien|et",
'drijo':"serai|être|suis|toujours|resterai|sera|sois",
'drimo':"est|sera|reste|bat|toujours",'drilo':"es|sois|est|être|seras",
'driso':"espère|crois|pense|sais|sens|puis|suis|attends",
'drico':"attends|arrive|reçois|espère|pars|aurai|viens|écris|donne",
'dribo':"pars|arrive|ai|suis|viens|reçois|puis|été|rentre",
'drivo':"veux|voudrais|désire|vais|peux|rêve|viens",
'drixo':"être|vivre|rester|dormir|venir|coucher|aller|mourir",
'drizo':"être|vivre|jouir|baiser|coucher|dormir|prendre|dévorer|embrasser|sentir|caresser|rester",
'drido':"venir|voir|être|avoir|baiser|vivre|viens|aller|embrasser|écrire|penser",
'dripo':"rêve|dors|pense|dormir|vivre|passé|penser|écris|très|avoir",
'flebo':"voyage|retour|séjour|repos|départ",
'flego':"nouvelles|lettre|revoir|retour|réponse|espoir|voir|repos",
'nufa':"réponse|lettre|photo|nuit|nouvelles|dépêche|prochaine|longue|pensée|adresse",
'nuba':"nuit|prudence|attention|toilette|promenade|chambre|course|lettre|santé|prière|journée",
'nula':"longue|intime|bonne|douce|très|lettre|matin|hier|chère|si",
'nuda':"amant|mari|femme|maîtresse|coeur|bonheur|plaisir|vie",
'ano':"hier|matin|demain|soir|ici|encore|midi|enfin",
'apo':"bientôt|demain|hier|avoir|matin|après|recevoir|lundi|tout",
'azo':"soir|matin|nuit|jour|midi|demain|prochain|ici",
'capro':"demain|enfin|hier|soir|matin|pour|bientôt|déjà|donc",
'cagro':"car|et|mais|si|que|parce que|quand|puisque|te|je",
'cabro':"car|et|mais|si|que|parce que|quand|puisque|pour|donc",
'cacro':"comme|et|si|que|car|mais|quand|pour|puisque|combien",
'desvo':"que|toujours|es|loin|chez|pour|jusque|toi|dans|jour|est",
'erbo':"envoie|donne|voici|reçois|couvre|embrasse|veux|caresse",
'erxo':"dire|dis|crois|jure|toi|tu|sache|donne",
'erzo':"reçu|pas|lu|eu|ai",'esbo':"sans|de|avec|pour|pas|donne",
'frama':"pourquoi|comment|combien|quand|quoi|donc|ne",
'mufa':"prochain|bientôt|ensemble|seul"}
ALT={w:[a for a in v.split('|')] for w,v in ALT.items() if w in OCC}
if __name__=='__main__':
    seed=int(sys.argv[1]);rng=random.Random(seed);t=time.time();P=prior(sorted({p for v in ALT.values() for p in v}))
    DIC=dict(NEW) if seed==0 else {w:(rng.choice(v) if rng.random()<.6 else None) for w,v in ALT.items()}
    if seed: DIC.update(erzo='reçu',ezi='pas',driko='suis',drilo='es',fleros='lettres',flero='lettre')
    ws=list(ALT);R={}
    for r in range(4):
        ch=0;rng.shuffle(ws)
        for bl in range(4):
            for w in ws[bl::4]:R[w]=judge(w,ALT[w],DIC,P)
            for w in ws[bl::4]:
                if DIC.get(w)!=R[w][0][1]:ch+=1
                DIC[w]=R[w][0][1]
        print('round',r,'changes',ch,'%.0fs'%(time.time()-t),flush=True)
        json.dump({w:[(p,s-v[0][0]) for s,p in v] for w,v in R.items()},open('rd%d.json'%seed,'w',encoding='utf-8'),ensure_ascii=False)
