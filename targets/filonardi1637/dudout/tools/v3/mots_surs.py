# Recompte selon la convention de Daniel (README, 19/11/2026) : seuls les mots SÛRS comptent comme lus
# (un {probable}, un [restitué], un ‹irrésolu› = trou). Réutilise fiche3.py sans le modifier ; aucune mesure.
# Usage : python3 -I mots_surs.py <dossier ms437> <sortie.json>
import sys,os,json,tempfile
here=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(here,'fiche3.py')).read()
src=src.replace("    wr=sum(1 for w in words if all(c in 'SP' for c in w))",
                "    wr=sum(1 for w in words if all(c in 'SP' for c in w)); ws=sum(1 for w in words if all(c=='S' for c in w))")
src=src.replace("'words':len(words),'words_read':wr,","'words':len(words),'words_read':wr,'words_sure':ws,")
assert 'words_sure' in src
B,out=sys.argv[1],sys.argv[2]
d=tempfile.mkdtemp()
sys.argv=['fiche3.py',B,os.path.join(d,'x.md'),os.path.join(d,'x.json')]
sys.path.insert(0,here)
g={'__name__':'__main__','__file__':os.path.join(here,'fiche3.py')}
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src,'fiche3+mots_surs','exec'),g)
R=json.load(open(os.path.join(d,'x.json')))
res=[{'page':r['page'],'words':r['words'],'words_sure':r['words_sure'],'words_sure_or_probable':r['words_read'],
      'letters':r['letters'],'letters_sure':r['counts']['S'],'letters_sure_or_probable':r['read']} for r in R]
T={k:sum(x[k] for x in res) for k in res[0] if k!='page'}; T['page']='ensemble'; res.append(T)
json.dump(res,open(out,'w'),ensure_ascii=False,indent=1)
for x in res: print(x['page'][:22],'mots sûrs %d/%d = %.1f %%'%(x['words_sure'],x['words'],100*x['words_sure']/x['words']),'| s+p %d'%x['words_sure_or_probable'],'| lettres sûres %d/%d = %.1f %%'%(x['letters_sure'],x['letters'],100*x['letters_sure']/x['letters']))
