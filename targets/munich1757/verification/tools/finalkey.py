"""Final key = tested key + revisions made after the test, with counts from both copies."""
import sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from runs import runs
REV={ # number:(value,grade,where) set after images 015 and 025 were opened
'16':('et','B','024L Germain et; 013L Germain et de ce que'),
'193':('ar (qu-ar-ti-er)','A','013L, 013R, 025L quartier; 024R quartum'),
'655':('qu (qu-ar-ti-er)','A','013L, 013R, 025L quartier; 024R quartum'),
'1097':('ti','A','013L, 013R, 025L quartier; 024L tertium'),
'530':('ter','B','024L tertium'),
'1086':('tu','B','024R quartum'),
'177':('um, m','A','022R primum; 024L tertium; 024R quartum; 026L septimum'),
'1016':('ze','A','013R, 025R zele; 026L Sandizel'),
'72':('le','A','023R le bien; 025R zele; 026L pour'),
'572':('de','A','023R de Baviere twice; 025L'),
'201':('Bavar-, Bavier-','A','023R twice; 025L; 027L'),
'521':('port','B','025R rapport; 026L portrait'),
'826':('rap[?]','C','025R rapport'),
'769':('idee','B','025L cette idee'),
'902':('di','B','023R, 025R dire; 026L Sandizel'),
'747':('re','B','023R, 025R dire'),
'1118':('(M. le Comte) de Preysing','A','013R; 025L; 025R; copied 1114 in places'),
'918':('main','A','013L sous main, Germain; 014R, 015L demain; 024R Germain'),
'1070':('Ger','A','013L, 024R Germain'),
'1046':('pres','B','014R, 015L apres; 026R pres de'),
'876':('tra','B','026L-R portrait'),
'1006':('it','C','026R portrait'),
'1015':('ment','C','013L comment; does not fit 013R'),
'451':('fin','B','025R, 027L enfin'),
'9':('des','B','013L des subsides; 014R bien des choses'),
'613':('troupes','C','023L'),
}
DROP={'1114','215','970'}
def table():
    base={}
    for l in open('cle-test.tsv',encoding='utf-8').read().splitlines()[1:]:
        g,v,gr,m,w=l.split('\t')
        if g in DROP: continue
        base[g]=(v,{'A':'A','B':'B','C':'B','D':'C'}[gr],w,'tested')
    for g,(v,gr,w) in REV.items(): base[g]=(v,gr,w,'after the test')
    return base
if __name__=='__main__':
    t=table(); cnt=[]
    for fs in(('copies/k1.txt','copies/k3.txt'),('copies/k2.txt','copies/k4.txt')):
        c=collections.Counter()
        for f in fs:
            for r in runs(f,('006R',)): c.update(x.rstrip('~') for x in r['n'])
        cnt.append(c)
    print('# Munich to Paris, January 1757, BayHStA Gesandtschaft Paris 16, images 13-15 and 22-28. Values cut from the clear text written between the lines in 1757.')
    print('# A = same value in two places or more; B = one place, or two weak ones; C = doubtful, not counted. seen = times in copy 1 / copy 2. from: "tested" = in the key measured on images 15 and 25, "after the test" = set or changed later.')
    print('number\tgrade\tvalue\tseen\tfrom\twhere')
    for g in sorted(t,key=int):
        v,gr,w,s=t[g]; print('\t'.join([g,gr,v,'%d/%d'%(cnt[0][g],cnt[1][g]),s,w]))
    k={g for g in t if t[g][1] in 'AB'}
    for c in cnt: print('# groups',sum(c.values()),'with A or B value',sum(n for g,n in c.items() if g in k),'distinct',len(c),file=sys.stderr)
