import sys
key = {'4':'a','Cb':'b','7':'c','pi':'d','Qe':'e','sig':'f','Hg':'g','th':'h','ell':'i','Kk':'k','beta':'l','phi':'m','En':'n','Fo':'o','2':'r','5':'s','9':'t','3':'u','Delta':'v','xi':'w','Hz':'z'}
extra = {'BigH':'[BigH]','BigHH':'[BigHH]','CK':'[CK]','II':'[II]','|':'|'}
out=[]; nsig=0; nunc=0; nextra=0
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#') or line.startswith('passage'): continue
    p,img,ln,signs = line.rstrip('\n').split('\t')
    words=[]
    for w in signs.split(' / '):
        s=''
        for t in w.split():
            unc = t.endswith('?') and t!='?'
            b = t.rstrip('?')
            if b in key: s += key[b] + ('?' if unc else ''); nsig+=1; nunc+=unc
            elif b in extra:
                s += extra[b]
                if b!='|': nextra+=1
            else: s += '[%s]'%t
        words.append(s)
    out.append('%s\t%s' % (p, ' '.join(words)))
print('\n'.join(out))
print('# key signs: %d (of which uncertain: %d); signs not on key: %d' % (nsig, nunc, nextra))
