"""Read the sign passages of catalogue 11455 with ONE fixed value per element.
Each sign = onset + vowel foot [+ coda]. A dot means the slot is empty."""
from collections import Counter
CONS = {'I':'l','HOOKL':'d','HOOKR':'t','HOOKRBAR':'tr','LOOPR':'p','LOOPL':'b','LOOPLBAR':'br','LOOPLTHRU':'j',
        'MIDL':'n','MIDR':'m','ARMR':'r','UP':'v','SLASH':'k','J':'s','C':'z'}
VOW = {'.':'e','CURVE':'a','CURVEN':'an','VEE':'è','VEEN':'in','LOOP':'o','LOOPN':'on',
       'PEAK':'é','FLAT':'u','FLATUP':'ui','ACUTE':'i','ACUTELOOP':'io'}
T = {
'Charel':  """./ACUTE I/CURVE ./PEAK HOOKR/PEAK ./VEEN HOOKRBAR/FLAT HOOKL/CURVEN I/CURVEN J/ACUTE ./VEEN HOOKL/ACUTELOOP J/VEE/C
 HOOKL/. HOOKR/FLAT/I LOOPR/FLATUP HOOKL/CURVEN J/. I/FLATUP HOOKL/. I/ACUTE MIDR/LOOP/LOOPLTHRU
 MIDL/PEAK HOOKR/VEE SLASH/LOOP MIDL/FLAT ./CURVEN =1802. SLASH/. LOOPR/CURVE/ARMR J/LOOPN ./VEEN HOOKRBAR/FLAT C/LOOPN =,
 ./VEE J/LOOPN MIDL/VEEN SLASH/LOOPN HOOKL/FLATUP HOOKR/. J/FLATUP UP/CURVEN MIDR/. LOOPLBAR/ACUTE UP/CURVE/I""",
'Charles': "MIDL/VEE LOOPR/CURVE HOOKRBAR/LOOP LOOPL/LOOPN J/FLAT LOOPLTHRU/VEE",
'Charraing':"./CURVE LOOPR/LOOP/J HOOKR/CURVE LOOPR/CURVEN HOOKL/CURVEN I/CURVE ARMR/PEAK UP/LOOP I/FLAT J/LOOPN"}
if __name__=='__main__':
    c,v,k=Counter(),Counter(),Counter(); n=0
    for name,t in T.items():
        out=[]
        for s in t.split():
            if s[0]=='=': out.append(s[1:]); continue
            p=s.split('/'); n+=1
            if p[0]!='.': c[p[0]]+=1
            v[p[1]]+=1
            if len(p)>2: k[p[2]]+=1
            out.append((CONS[p[0]] if p[0]!='.' else '')+VOW[p[1]]+(CONS[p[2]] if len(p)>2 else ''))
        print(name+':',' '.join(out))
    print('signs',n)
    for lab,cn,tab in (('onset',c,CONS),('vowel',v,VOW),('coda',k,CONS)):
        print(lab,', '.join(f'{x}={tab[x]} x{m}' for x,m in cn.most_common()))
