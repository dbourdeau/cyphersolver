"""The two impressions have the same field numbers, even at damaged groups."""
def decode(keys, witnesses):
    for label, groups in witnesses.items():
        assert len(groups)==57
        for i,g in enumerate(groups):
            if g.isdigit() and len(g)==6:
                v=(int(g)-int(keys['subtract'][i%2]))%1000000
                digits=f'{v:06}'
                pairs=[digits[j:j+2] for j in (0,2,4)]
            else:
                pairs=['??']*3
            yield 'edition' if label.startswith('Pluton') else label, i+1, [g], pairs

def check(rows, n, literal):
    text,relay=[''.join(v for m,_,_,_,v in rows if m==name) for name in ('edition','Hughes_8_initial')]
    assert len(text)==len(relay)==171 and text.count('?')==7
    assert text[66:69]=='нрч' and text[120:123]=='ьзп'
    assert len(literal)==26
    pos=0
    tail=[]
    same=[]
    for w in literal:
        pos=text.index(w,pos)
        if pos>=37*3:
            tail.append(w)
        if relay[pos:pos+len(w)]==w:
            same.append(w)
        pos+=len(w)
    assert len(tail)==len(same)==11
    print('Groups 38–57 on manuscript:',*tail)
    print('Identical on initial relay transcription:',*same)
