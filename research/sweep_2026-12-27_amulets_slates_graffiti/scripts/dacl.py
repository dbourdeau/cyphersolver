"""dacl.py <ocr folder>: passages of the DACL volumes that call a text unread, cryptic or in unknown characters."""
import sys,re,glob
sys.stdout.reconfigure(encoding='utf-8')
R=re.compile(r"cryptograph|cryptogramm|écriture secr[eè]te|caract[eè]res (inconnus|myst|énigm|secrets|bizarres|étranges)|(inscription|lettres|ligne|texte|mots?|signes|formule)[^.]{0,60}(indéchiffrable|énigmatique|inexpliqué|inintelligible|incompréhensible)|(pas|point|jamais|encore|non) (été |encore été )?(déchiffr|expliqué)|résisté? [àa] (toute|tout)|n.?a (pu|su) (déchiffrer|lire|expliquer)|défi(e|é) (toute|la sagacit)|alphabet (secret|inconnu|de convention)",re.I)
n=0
for f in sorted(glob.glob(sys.argv[1]+'/dictionnaire_darch*.txt')):
    s=re.sub(r'\s+',' ',re.sub(r'[-¬]\s*\n\s*','',open(f,encoding='utf-8',errors='replace').read())); e=-1
    v=f[-30:-4]; print('=====',v)
    for m in R.finditer(s):
        if m.start()<e: continue
        e=m.end()+150; n+=1; print('*',m.start(),s[max(0,m.start()-170):m.end()+190])
print(n)
