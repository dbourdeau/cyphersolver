import re,collections,math,array,sys
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
txt='';words=set()
for i in (1342,1661,2701,345,98):
    s=open(f'corpus/{i}.txt',encoding='utf-8',errors='ignore').read().upper()
    a=s.find('*** START');b=s.find('*** END');s=s[a+80:b]
    w=re.findall('[A-Z]+',s.replace("'",'').replace('’',''))
    words|=set(w); txt+=''.join(w)
txt=txt.replace('J','I')
c=collections.Counter(txt[i:i+4] for i in range(len(txt)-3)); n=sum(c.values())
T=array.array('f',[math.log10(0.1/n)]*26**4)
for g,v in c.items():
    x=0
    for ch in g:x=x*26+A.index(ch)
    T[x]=math.log10(v/n)
open('w/quad.bin','wb').write(T.tobytes())
known='REFUND DOUBTFUL CUMBERLAND SUTHERLAND PERSIANGULF CLONMEL PORTSAID SICAMORE SYCAMORE PASTURE REMOVAL INTERVAL MICHAEL HALCYON'.split()
places='''MALLOW LIMERICK NENAGH WATERFORD MULLINAHONE CLONMEL DUBLIN CORK KERRY TIPPERARY KILKENNY WEXFORD CARLOW KILDARE OFFALY LEIX BIRR ROSCREA THURLES CASHEL CAHIR CARRICK DUNGARVAN LISMORE FERMOY BUTTEVANT KANTURK MILLSTREET CHARLEVILLE TRALEE KILLARNEY LISTOWEL ENNIS GALWAY MAYO SLIGO ROSCOMMON LONGFORD MULLINGAR ATHLONE TULLAMORE BELFAST ULSTER MUNSTER LEINSTER CONNAUGHT CONSTABULARY INSPECTOR DUBLINCASTLE PHOENIXPARK'''.split()
W=set(known+places)|{x for x in words if len(x)>2}
for f in ('words','propernames'):
    W|={re.sub('[^A-Z]','',l.upper()) for l in open('/usr/share/dict/'+f)}
W=[w for w in sorted(W) if 3<=len(w)<=22]
open('w/words.txt','w').write('\n'.join(W)+'\n'); print(len(W))
