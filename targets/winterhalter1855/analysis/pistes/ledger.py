"""Write the original ciphertext, unabbreviated key output and a separate editorial reading."""
from data import *
from alphabet import infer, decrypt, ABC
from roster import sections, marks, compare, who, notes
from replay import load_reading, word_coverage
labels=[str(i+1) for i in range(9)]+codes

def write():
    (key,)=infer(P)
    raw=[decrypt(key,r) for r in P+M]
    value=dict(zip(key,ABC))
    roster=compare(raw[:9])
    dump('roster.json',roster)
    evidence=list(csv.DictReader((orig/'signes.csv').open()))
    assert [int(r['lecture_photo'])for r in evidence]==flat(P+M)
    assert [int(r['releve_numerique_reconstitue'])for r in evidence]==flat(W+F)
    transcript=[];table=[];views=[];count=Counter()
    for i,(ident,r,orth) in enumerate(zip(labels,P+M,sections+raw[9:])):
        data=iter(marks(orth))
        pieces=[];cells=[];plain=''
        for j,t in enumerate(r):
            rec=evidence[len(table)]
            assert (rec['ligne_ou_groupe'],int(rec['position']))==(ident,j+1)
            if dot(t)==2:
                ch='·';status='remplissage'
            else:
                ch,unclear=next(data)
                assert ch==value[t]
                status='réserve' if unclear else 'lettre'
                plain+=ch
            pieces.append(ch);count[status]+=1
            cells.append(dict(v=t,ch=ch,s=status,q=rec['note']))
            table.append([rec['page_photo'],ident,j+1,f'{t:02d}',G[shape(t)],dot(t),rec['releve_numerique_reconstitue'],rec['note'],ch,status,int(status!='réserve')])
        assert next(data,None) is None and plain==raw[i]
        transcript.extend(['# '+ident,fmt(r),' '.join(f'{v:>2}'for v in pieces),plain,''])
        views.append(dict(id=ident,letter=plain[0],raw=plain,spaced=orth,cells=cells))
    for k,item in enumerate(views[:9]):
        item.update(who=who[k],note=notes[k],side=codes[raw[9:].index(item['letter'])])
    dump('reading.json',views)
    with open('readings.csv','w',encoding='utf-8',newline='')as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['page','ligne','position','signe','forme','points','variante_friedman','remarque','sortie_brute','statut','sens_retenu'])
        w.writerows(table)
    with open('key.csv','w',encoding='utf-8',newline='')as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['signe','forme','points','bas','marges','sortie_brute','statut'])
        for t in list(key)+[token(shape(k),2)for k in key[::2]]:
            count1=flat(P).count(t);count2=flat(M).count(t)
            support=('absent, prédit' if not count1+count2 else 'remplissage probable' if dot(t)==2 else
                      'extrapolation fragile' if t in (3,32,42) else 'lettre')
            w.writerow([f'{t:02d}',G[shape(t)],dot(t),count1,count2,value.get(t,'·'),support])
    Path('ciphertext.txt').write_text(''.join(f'# {ident}\n{fmt(r)}\n'for ident,r in zip(labels,P+M)))
    Path('decryption.txt').write_text('# Friedman 1040   /   Catalogue 787   /   Mechanical output\n'
        '# One dot per proposed null. Each block gives signs, values, then the unsmoothed string.\n'
        '# See readings.csv for reservations, including K, Y and Z. No emendations here.\n\n'+'\n'.join(transcript))
    with open('reading.txt','w')as f:
        print('# Friedman 1040   /   Labels and list of names\n'
              '# Literal letters with editorial spaces and apostrophe. Brackets flag doubtful raw output.\n'
              '# Identifications below are editorial. They do not supply missing letters to the count.\n',file=f)
        for k,r in enumerate(sections):
            print(str(k+1)+'   '+r,file=f)
        print('\n# Margins in photographic order',file=f)
        for name,letter in zip(codes,raw[9:]):print(name+'   '+letter,file=f)
        print('\n# Historical identifications from Compiègne MMPO 941. These are comparison names.',file=f)
        for a,b in zip(ABC,who):print(a+'   '+b,file=f)
    full=len(table)
    dump('coverage.json',dict(total=full,letters=count['lettre'],flagged=count['réserve'],fillers=count['remplissage'],
        retained=sum(t[-1] for t in table),words=word_coverage(load_reading()),
        lines={k:sum(r[1]==k for r in table) for k in labels},
        uncertain=sum(bool(r['note']) for r in evidence),
        flagged_positions=[str(r[1])+'.'+str(r[2]) for r in table if not r[-1]]))
if __name__=='__main__':write()
