"""After inspection only. Count the support for the second council, keeping training pairs fixed."""
from control import part, table
from replay import SLIPS, segments, text, digits
import random

def evidence():
    tr,te = part(False,False),part(False,True)
    seen = {c for row in tr for c in row}
    words = list(segments())
    proposed = words[4][3].replace('[с]','с')[:-1]
    first = [c for c,v in words[4][1]][:-1]
    second = te[1][:te[1].index('08')]
    assert second == [c for c,v in words[10][1]]
    assert len(first)==len(second)==len(proposed)
    def hits(key):
        return sum(key[c]==a for c,a in zip(second,proposed))
    print('Retrospective stem comparison. Positions counted from one.')
    print('pos training-pair training-raw proposed test-pair test-raw previously-in-370-training')
    for i,(a,b,c) in enumerate(zip(first,proposed,second),1):
        print(i,a,table[a],b,c,table[c],c in seen)
    print('matches',hits(table),'/',len(second),'different pairs',sum(a!=b for a,b in zip(first,second)))
    print('test-only pairs in the stem',sorted(set(second)-seen))
    # This conditioning tests transfer within 370. Some unseen pairs are known
    # from 974. The choice of comparison was made AFTER seeing the output.
    pool = [k for k,v in table.items() if len(v)==1 and v.isalpha() and k not in seen]
    for sub in [False,True]:
        groups = [[c for c in pool if (table[c] in 'аиоуыюэяе')==v] for v in (True,False)] if sub else [pool]
        rng = random.Random(370+int(sub))
        n = 10000
        ge = 0
        for _ in range(n):
            key = table.copy()
            for row in groups:
                vals = [table[c] for c in row]
                rng.shuffle(vals)
                key.update(zip(row,vals))
            ge += hits(key)>=hits(table)
        print('unseen cells shuffled',len(pool),'vowel-fixed',sub,'as many matches',ge,'/',n)
    # Test what each one-digit proposal allows without using language.
    for i,span,raw,word,grade in words:
        if i not in SLIPS:continue
        j,c,new = SLIPS[i]
        alternatives = [k for k in table if table[k]==table[new] and sum(a!=b for a,b in zip(k,c))==1]
        print('word',i,'position',j,c,table[c],'to',table[new],'by',alternatives)
    print('Sister text, exact runs shared with the gloss')
    gloss = ['короп,глухов,','лучшии_документ_','евреев,инженеров,','денег_']
    for reserve in (False,True):
        for r in part(True,reserve):
            for s in gloss:
                p = ''.join(table[c] if len(table.get(c,''))==1 else '#' for c in r).find(s)
                if p>=0:
                    print('974','check' if reserve else 'train',s,' '.join(r[p:p+len(s)]))
    visible = text('tape.txt').splitlines()
    stream = ''.join(c for line in visible for c in line if c.isdigit())
    opening = ''.join(c for line in visible[:3] for c in line if c.isdigit())
    print('Digits on 370',len(stream),'first three strips',len(opening),'sixes there',opening.count('6'))
    changes = [(new,old) for _,old,new in SLIPS.values()]
    for j,(c,v) in enumerate(zip(second,proposed)):
        if table[c]!=v:
            assert c=='46' and v==table['45']
            changes.append(('45',c))
    print('Conjectured intended -> tape',changes)
    print('Changes involving 6',sum('6' in (a,b) for new,old in changes for a,b in zip(new,old) if a!=b))
    print('Comparison only, TsDAHOU 1/18/48, two sheets (former 9614)')
    runs=[]
    for line in text('korosten.tsv').splitlines()[1:]:
        ref,groups,out = line.split('\t')
        tokens=groups.split()
        if ref=='5.07':
            assert tokens[-3:]==['с.','у.','сбор.']
            tokens=tokens[:-3]+['[…]']
        result=''.join(table[t] if t.isdigit() else digits[t.upper().strip('.')]
                       if t!='[…]' else t for t in tokens)
        assert result==out,ref
        runs.append(result)
    print(''.join(runs))
    assert runs[9].endswith('про') and runs[10].startswith('шу')
    assert 'коростень_вагон_' in ''.join(runs) and ''.join(runs).endswith('карпенко.')
if __name__=='__main__':
    evidence()
