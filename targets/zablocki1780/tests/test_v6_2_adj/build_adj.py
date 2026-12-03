import csv,re,collections
norm=lambda g: re.sub(r'[\^~_?.x]','',g)
adj=list(csv.DictReader(open('<workdir>/zab_ho2_adj/ADJ.tsv'),delimiter='\t'))
diffs=list(csv.DictReader(open('<workdir>/zablocki_compare_ho2/DIFFS.tsv'),delimiter='\t'))
sup=collections.Counter(); rep={}
for a,d in zip(adj,diffs):
    assert (a['despatch'],a['line'],a['pos'])==(d['despatch'],d['line'],d['pos'])
    r,c=a['reading'],a['confidence']
    if (d['line'],d['pos'])==('s100L17','15'): c='doubtful'; r='3374?'  # adjudicator counted without interlinear groups; its note gives 3374 at this count
    k='first' if norm(r)==norm(d['first']) else 'blind' if norm(r)==norm(d['blind']) else 'neither'
    sup[(c,k)]+=1
    g=r if c=='sure' else (norm(r).rstrip('?')+'?' if '?' not in r else r)
    if c!='sure' and not g.endswith('?'): g=re.sub(r'\?','',g)+'?'
    rep[(d['despatch'],d['line'],int(d['pos']))]=g.replace('x','0')
print(dict(sup)); print('sure',sum(v for (c,_),v in sup.items() if c=='sure'),'doubtful',sum(v for (c,_),v in sup.items() if c=='doubtful'))
for n in ['108','162','185']:
    out=[]
    for l in open(f'<workdir>/zab_ho2_cipher/CIPHER_No{n}.txt',encoding='utf-8'):
        if l.startswith('#') or not l.strip(): out.append(l.rstrip('\n')); continue
        body,_,com=l.rstrip('\n').partition(' #'); t=body.split(); lab=t[0]; pos=0; nt=[lab]
        for tok in t[1:]:
            if tok.startswith('{') or tok.endswith('}') or (nt and '{' in ' '.join(nt) and '}' not in ' '.join(nt[nt.index(next((x for x in nt if '{' in x),lab)):])) and False: pass
            nt.append(tok)
        # positions count tokens excluding {..} clear spans, same as compare.py
        clean=re.sub(r'\{[^}]*\}',' ',body).split()[1:]
        groups=[];i=0
        for tok in clean:
            i+=1; groups.append(rep.get((n,lab,i),tok))
        if '{' in body:
            pre,_,rest=body.partition('{'); ins,_,post=rest.partition('}'); np=len(pre.split())-1
            line=lab+' '+' '.join(groups[:np])+' {'+ins+'} '+' '.join(groups[np:])
        else: line=lab+' '+' '.join(groups)
        out.append(line.replace('  ',' '))
    open(f'<workdir>/zablocki_test_v6_2_adj/CIPHER_ADJ_No{n}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
