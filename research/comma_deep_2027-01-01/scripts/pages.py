import gzip,glob,json,sys
want={'f52j3q07eikq':['f62'],'btv1b9067915p':['f15'],'btv1b90667289':['f102'],'btv1b8470211g':['f366'],'btv1b6000373m':['f259'],'btv1b55013484n':['f325'],'btv1b54100412j':['f295'],'btv1b90591729':['f208'],'btv1b6000793r':['f145'],'btv1b9063805q':['f310'],'btv1b9067151s':['f188'],'btv1b100364598':['f80'],'f9958awzr9uq':['f262'],'btv1b6000571g':['f134'],'f6i8b1f9p7x3':['f169'],'f4f8w9tr00wk':['f6'],'btv1b10023467f':['f192'],'btv1b52514085k':['f20']}
for f in sorted(glob.glob('C:/Users/dbour/comma_data/deep/*.gz')):
    for s in gzip.open(f,'rt',encoding='utf8'):
        k=[w for w in want if w in s[:3000]]
        if not k:continue
        j=json.loads(s);k=[w for w in k if w in j['man']]
        for w in k:
            print('#####',w,j['id'],j.get('d0'),str(j.get('bib'))[:200])
            for p in j['pages']:
                if p['p'].split('-')[0] in want[w]:
                    print('== ',p['p'])
                    for l in sorted((l for l in p['l']),key=lambda l:(l[0],l[3]))[:60]:print('  ',l[0],l[6][:70])
            sys.stdout.flush()
