# booklist.py out.md : the "books seen" lists of the README, counted from the image folders (img, img2, img3, full)
import json,os,re,sys,glob
O=json.load(open('early.json',encoding='utf-8')); D={l.split('\t')[1]:(l.split('\t')[0],l.rstrip('\n').split('\t')[-1]) for l in open('done.txt',encoding='utf-8')}
S={}
for r in ('img','img2','img3','full'):
    for p in glob.glob(r+'/*/*.jpg'):
        b,f=p.replace('\\','/').split('/')[-2:]; b=re.sub('^Frankf_(Fragm)',r'Frankf_\1',b)
        S.setdefault(b,set()).add(f[:4])
X={'Marbur_Ms_375_17':('Ms. 375,17–18','9 images'),'Marbur_Ms_375_28':('Ms. 375,28–31','16 images'),'Marbur_corveyx':('Leipzig, Rep. I 57a (one leaf, on the Corvey site)','8 images')}
out=[]
for c,t in (('Kassel','Kassel'),('Frankf','Frankfurt'),('Dillin','Dillingen'),('Marbur','Marburg'),('Mainz','Mainz')):
    rows=[]; ni=0
    for b in sorted(S,key=lambda b:[int(x) if x.isdigit() else x for x in re.split(r'(\d+)',b)]):
        if not b.startswith(c): continue
        n=len(S[b]); ni+=n
        if b in X: rows.append(X[b][0]); continue
        if b=='Kassel_2_Ms_theol_60': rows.append(f'2° Ms. theol. 60 ({n} of 331)'); continue
        i,N=D[b]; N=max(int(N),n); rows.append(O[i]['sh']+(f' ({n} of {N})' if n<N else f' ({n}, all)'))
    out.append(f'- **{t}**, {len(rows)} books and fragments, {ni} images: '+'; '.join(rows)+'.')
open(sys.argv[1],'w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n'); print([o[:70] for o in out])
