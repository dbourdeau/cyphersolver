# Are V's weather words on days that fit? Daily means 1896 (MeteoSwiss homogeneous series; GHCN-Daily). Usage: wtest.py <folder with sw/, g1896.csv.gz, st.txt>
import csv,glob,gzip,collections,datetime as D,sys,re,numpy as np
R=sys.argv[1];o=lambda m,d:(D.date(1896,m,d)-D.date(1896,8,1)).days;N=o(10,31)+1
X={}
for f in glob.glob(R+'/sw/*.csv'):
    r=list(csv.reader(open(f,encoding='latin1'),delimiter=';'))
    if len(r)<9:continue
    i=r[0].index('ths200d0');a=np.full(N,np.nan)
    for x in r[1:]:
        k=o(int(x[1][3:5]),int(x[1][:2]))
        if 0<=k<N and x[i]:a[k]=float(x[i])
    X['CH-'+r[1][0]]=a
st={l[:11]:l[41:71].strip() for l in open(R+'/st.txt',encoding='latin1')};t=collections.defaultdict(dict)
for l in gzip.open(R+'/g1896.csv.gz','rt'):
    a=l.split(',')
    if a[0][:2] in('AU','FR','GM','IT','EZ','BE','UK','HR','HU','DA','SW','NO','SP') and a[2] in('TMAX','TMIN') and '0801'<=a[1][4:]<='1031':t[a[0]][o(int(a[1][4:6]),int(a[1][6:])),a[2]]=int(a[3])/10
for s,v in t.items():
    a=np.array([(v.get((k,'TMAX'),np.nan)+v.get((k,'TMIN'),np.nan))/2 for k in range(N)])
    if np.isnan(a).sum()<5:X[s[:2]+'-'+st[s]]=a
A={}
for s,a in X.items(): # remove the season: straight line fitted to that station
    k=np.arange(N);g=~np.isnan(a);A[s]=a-np.polyval(np.polyfit(k[g],a[g],1),k)
ads=[(int(l[:2]),int(l[2:4])) for l in open('transcription.txt',encoding='utf-8') if re.match(r'\d{4}[ b]',l)];ads=np.array(sorted({o(m,d) for m,d in ads}))
good=[o(8,16),o(8,26)];bad=[o(8,13),o(8,28),o(8,29),o(10,16)];rng=np.random.default_rng(1)
if __name__=='__main__':
    print(len(A),'stations;',len(ads),'ad dates');out=[]
    pick=np.array([rng.choice(ads,6,replace=False) for _ in range(20000)])
    for lag in(0,1,2,3):
        P=[];Z=[]
        for s,a in A.items():
            sc=np.nanmean(a[np.array(good)-lag])-np.nanmean(a[np.array(bad)-lag]);z=np.nanmean(a[pick[:,:2]-lag],1)-np.nanmean(a[pick[:,2:]-lag],1);p=(z>=sc).mean();P.append((p,s,sc));Z.append(z)
        P.sort();sw=[p for p,s,_ in P if s[:2]=='CH'];mz=np.nanmean([z for z,s in zip(Z,A) if s[:2]=='CH'],0);ms=np.mean([c for _,s,c in P if s[:2]=='CH'])
        print('written %d day(s) before print: Swiss average gap good-bad %.1f C, chance %.4f'%(lag,ms,(mz>=ms).mean()));print('   best ',[(s[:22],round(c,1),round(p,4)) for p,s,c in P[:14]]);print('   worst',[(s[:16],round(c,1),round(p,2)) for p,s,c in P[-6:]])
    sw=np.nanmean([a for s,a in A.items() if s[:2]=='CH'],0)
    print('\nSwiss mean anomaly, rank among the',len(ads),'ad dates (1 = coldest), written the day before')
    v=sw[ads-1];
    for n,d in [('larto froid 13/8',o(8,13)),('larto+neige 28/8',o(8,28)),('larto touj 10/9 (no "temps")',o(9,10)),('lardo 29/8',o(8,29)),('erto 16/10',o(10,16)),('larso bon 16/8',o(8,16)),('larso bon 26/8',o(8,26)),('larjo 9/8',o(8,9)),('larjo 14/8',o(8,14)),('rhhm arbo 19/8',o(8,19))]:print('  %-30s %.1f  rank %d'%(n,sw[d-1],(v<=sw[d-1]).sum()))
