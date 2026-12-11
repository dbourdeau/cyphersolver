import re
import os; D=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "transcription") + os.sep
def parse(f):
    L={}
    for l in open(D+f):
        m=re.match(r"(P\dL\d\d) (.*)",l)
        if not m: continue
        n,r=m.groups()
        r=re.sub(r"<clair:.*?>"," ",r); r=re.sub(r"«.*?»"," ",r)
        # keep top-level doubts out
        r=re.sub(r"\{[^{}]*(\{[^{}]*\}[^{}]*)*\}","",r)
        r=r.replace("^","").replace("/"," ").replace("|"," ")
        r=re.sub(r"\(.*?\)","",r)
        toks=[]
        for t in re.findall(r"\[[A-Z0-9]+\]|[a-z0-9]+|[,;]",r):
            toks.append(t)
        L[n]=toks
    return L
A=parse("T_A_18.txt");B=parse("T_B_18.txt")
if __name__=="__main__":
    import difflib
    for n in A:
        if A[n]!=B.get(n):
            sm=difflib.SequenceMatcher(None,A[n],B[n])
            for op,i1,i2,j1,j2 in sm.get_opcodes():
                if op!='equal': print(n,op,A[n][max(0,i1-2):i2+1],B[n][max(0,j1-2):j2+1])
    print(sum(len(v) for v in A.values()))
