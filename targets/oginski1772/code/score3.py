# first-pass judgements for TEST3, written after reading the decodes (one reader); key = line.pos
J={
't3_1_s165R':{'P':'1.16 1.18 1.6 1.14 3.5 3.6 3.7 3.8 3.9 3.10 3.11 3.13 3.15 4.6 4.8 4.9 4.11 6.10 6.11 6.13 6.14 6.15 6.16 6.17 7.18 8.1 8.2',
              'N':'1.10 1.15 3.12 3.14 4.10 6.12'},
't3_2_s167R':{'P':'1.3 1.8 2.3 2.4 2.5 2.6 2.7 2.8 2.9 2.12 2.13 2.14 2.15 2.16 2.17 2.18 2.19 4.3 6.1 7.6 8.6 8.7 8.10 8.16 8.17',
              'N':'2.10 2.11 8.9'},
't3_3_s285R':{'P':'','N':'ALL'},
}
for f,jj in J.items():
    P=set(jj['P'].split()); N=set(jj['N'].split())
    c={'S':0,'P':0,'N':0,'NULL':0}; rows=[]
    for l in open(f'result_test3/DECODE_{f}.tsv'):
        x=l.rstrip('\n').split('\t')
        if len(x)<5: continue
        lab,i,g,v,s=x; key=f"{int(lab[3:])}.{i}"
        if s=='NULL': cl='NULL'
        elif 'ALL' in N or key in N or s=='N' or v.startswith('['): cl='N'
        elif key in P or s!='S' or '?' in g: cl='P'
        else: cl='S'
        c[cl]+=1; rows.append('\t'.join(x+[cl]))
    open(f'result_test3/LEDGER_{f}.tsv','w').write('line\tpos\tgroup\tvalue\tkeystatus\tledger\n'+'\n'.join(rows)+'\n')
    d=c['S']+c['P']+c['N']
    print(f"{f}: S {c['S']} + P {c['P']} + N {c['N']} + NULL {c['NULL']} = {sum(c.values())}; strict = {c['S']}/{d} = {100*c['S']/d:.1f}%")
