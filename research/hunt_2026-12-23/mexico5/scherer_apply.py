"""Applies scherer_1912_values.tsv to catalogue 11445-11447; words without a value get their alphabetical neighbours (the book runs in one alphabet)."""
import bisect,re,sys
sys.stdout.reconfigure(encoding='utf-8')
V={l.split('\t')[0]:l.split('\t')[1] for l in open(sys.path[0]+'/scherer_1912_values.tsv',encoding='utf8') if l.strip()}; K=sorted(V)
T={'11445 (28.13, 20 June 1913, 11.4)':'offulsit zwaarder matronly getulo +and perjurio sucedera +before molligo nakland reproch +but penanza +que zumbelin +help zwaarder +to insume shroud +otherwise mesmeric mysiarum +stop zwaarder tanipeza monkeyer +than hydridae +stop zarpaba timists +hoy_in_this_sense_to +Justicia +stop vieron maruja gewasch pedamen micyllus',
'11446 (28.14, 20 June 1913, 11.5)':'+second thumbed +may threissa milyadum negandum +already sexatrus ziehen zinsbuch promover kaulbach micula ostiola godenot pedamen +finis',
'11447 (28.19, 12 June 1913)':'minetis milyadis sansuga obtextos +last_days glutinar kantzuil zochten kantonal +now_matter_did_not_come_to_knowledge_public'}
for n,t in T.items():
    c=h=0; print('==',n)
    for w in t.split():
        if w[0]=='+': print('   clear  ',w[1:].replace('_',' ')); continue
        c+=1
        if w in V: h+=1; print('   VALUE  ',w,'=',V[w])
        else:
            i=bisect.bisect(K,w); print('   open   ',w,'  between',K[i-1],'=',V[K[i-1]],'and',(K[i]+' = '+V[K[i]]) if i<len(K) else '-')
    print('   exact values:',h,'of',c)
