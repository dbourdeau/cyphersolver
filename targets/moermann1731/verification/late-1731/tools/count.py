# count.py reading.txt... : deciphered words, by mark, clear text left out
import sys,re
T=[0]*4
for f in sys.argv[1:]:
    for l in open(f,encoding='utf-8'):
        if l[0]=='#': continue
        if l[:2]=='==': h=l[3:].split('|')[0].strip(); continue
        l=re.sub(r'«[^»]*»',' ',l); l=re.sub(r'\[margin[^\]]*\]',' ',l)
        p=sum(len(x.split()) for x in re.findall(r'\{([^}]*)\}',l)); l=re.sub(r'\{[^}]*\}',' ',l)
        s=sum(len(x.split()) for x in re.findall(r'\[([^\]]*)\]',l)); l=re.sub(r'\[[^\]]*\]',' ',l)
        o=len(re.findall(r'<[^>]*>',l)); l=re.sub(r'<[^>]*>',' ',l)
        a=len(re.findall(r"[\w'.]*\w[\w'.]*",l)); r=[a,p,s,o]; T=[x+y for x,y in zip(T,r)]
        print(f'{h}\tsure {a}\tprobable {p}\tsupplied {s}\topen {o}\tsure {100*a/sum(r):.0f}%\tsure+probable {100*(a+p)/sum(r):.0f}%')
    print('TOTAL',T, '%.1f%% %.1f%%'%(100*T[0]/sum(T),100*(T[0]+T[1])/sum(T))); T=[0]*4
