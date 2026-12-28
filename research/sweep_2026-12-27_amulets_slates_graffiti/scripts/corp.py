"""corp.py file...: passages of epigraphic corpora where the editor gives a text up (Latin, German, French, English)."""
import sys,re
sys.stdout.reconfigure(encoding='utf-8')
R=re.compile(r"Geheimschrift|Geheimalphabet|Kryptogr|unverständlich|unerklärlich|unerklärt|nicht zu (deuten|entziffern|enträ)|räthselhaft|rätselhaft|sinnlos|unentziffer|nicht entziffert|spottet jeder"
 r"|cryptograph|indéchiffrable|inexplicable|inintelligible|énigmat|ne puis (lire|expliquer|deviner)|n.ai pu (lire|expliquer|déchiffrer)|caractères inconnus|sans signification"
 r"|non intelleg|non intellig|quid (sibi velint|significent|lateat)|aenigma|legi nequ|explicare non|interpretari non|notae? (ignota|arcana|secreta)|litterae? (ignota|arcana|incerta)|obscur(a|um) (sunt|est|manet)"
 r"|undecipher|unintelligib|unexplained|cypher|cipher|cryptic|unknown (characters|letters|alphabet)|not been (deciphered|explained|read)|defied|baffled",re.I)
for f in sys.argv[1:]:
    s=re.sub(r'\s+',' ',re.sub(r'[-¬]\s*\n\s*','',open(f,encoding='utf-8',errors='replace').read())); e=-1; n=0
    out=[]
    for m in R.finditer(s):
        if m.start()<e: continue
        e=m.end()+150; n+=1; out.append('* %d %s'%(m.start(),s[max(0,m.start()-190):m.end()+190]))
    print('=====',f.split('/')[-1],n); print('\n'.join(out))
