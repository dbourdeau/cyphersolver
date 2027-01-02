"""Decode transcription.txt with key.tsv (printed table, frozen) and key_added.tsv (two values).

  python decode.py           writes decryption.txt, words.tsv, validation.tsv
  python decode.py --check   compares them with the files on disk
words.txt gives the word limits by hand: the decoded letters, and "=reading" where letters are supplied or a
word is not sure. The script refuses a words.txt whose letters are not the decoded letters.
"""
import re,sys,pathlib
HERE=pathlib.Path(__file__).resolve().parent
VOW="+.cpt"
def load(files=("key.tsv","key_added.tsv")):
    K=dict(base={},after={},above={},word={})
    for p in files:
        for l in (HERE/p).read_text(encoding="utf-8").splitlines()[1:]:
            s,v,k,_=l.split("\t"); K["word" if k=="inferred" else k][s]=v
    return K
ALIAS={"{rom}":"{zom}","{rum}":"{zum}"}   # the cursive z is written like a capital R; see NOTES.md
BASE=re.compile(r"^(\.7|\d+|[a-zLDV]|\{\w+\})([+.cpt]?)(_?)(?:\^(.+))?$")
def final(w,v):
    return (w[:-1] if w[-1] in "aeo" else w)+v
def one(tok,K):
    """value of one sign, or None"""
    t=tok.replace("?","").replace("+_","_+")
    t=re.sub(r"^(\.?\d+)_([+.cpt])",r"\1\2_",t)
    m=BASE.match(t)
    if not m: return None
    b,v,u,ab=m.groups(); ab=ab or ""
    if re.search(r"\d",ab): return ""            # a small number above: null by the rule of the key
    if b.startswith("{"):
        b=b.lower(); b=ALIAS.get(b,b); r=K["word"].get(b)
    elif "x" in ab: r=K["word"].get(b+"^x"); ab=ab.replace("x","")
    elif b.isdigit() and int(b)>37: r=K["word"].get(b)
    else:
        r=K["base"].get(b+u)
        if r is None: return None
        if ":" in ab: r=r+r; ab=ab.replace(":","")
        if r=="nn": r="ñ"
        if v: r+= ("u" if r=="q" and v in ".c" else "")+K["after"][v]
        return r+"".join(K["above"].get(c,"?") for c in ab)
    if r is None: return None
    if v: r=final(r,K["after"][v])
    for c in ab:
        x=K["above"].get(c,"?"); r+=("es" if x=="s" and r[-1] not in "aeiou" else x)
    return "<"+r+">"
def lines(p):
    for l in (HERE/p).read_text(encoding="utf-8").splitlines():
        if l and l[0]!="#":
            a,b=l.split(" ",1); yield a,b
def toks(b):
    return re.findall(r"\[\[.*?\]\]|\S+",b)
CUT="\u2026"
def stream(K,p="transcription.txt"):
    """list of (line, sign, value); a clear passage has sign None, a gutter loss sign ''."""
    for a,b in lines(p):
        for t in toks(b):
            if t.startswith("[["): yield a,None,t[2:-2]; continue
            if t=="/": yield a,None,"/"; continue
            cut="[" in t; t=re.sub(r"\[cut\]|\[","",t)
            if t in("{qu}","{q}"): yield a,t,"?"; continue
            if cut and t=="2": t=""          # one digit left of a number 2, 20-29: no value
            if t: yield a,t,one(t,K)
            if cut: yield a,"",CUT
def main():
    K=load(); S=list(stream(K)); out={}
    txt=[];cur=None
    for a,t,v in S:
        if a!=cur: txt.append([a,""]); cur=a
        if t is None: txt[-1][1]+=" [[%s]] "%v
        else: txt[-1][1]+= "("+t+")" if v in(None,"?") else v
    signs=[(t,v) for a,t,v in S if t]
    ok=sum(v not in(None,"?") for t,v in signs)
    out["decryption.txt"]="# decode.py: transcription.txt with key.tsv and key_added.tsv. <..> code word, "+CUT+" gutter.\n"+"".join(a+" "+re.sub(" +"," ",b.replace("><","> <")).strip()+"\n" for a,b in txt)+"# signs %d, with a value %d\n"%(len(signs),ok)
    # words
    W=[w for l in (HERE/"words.txt").read_text(encoding="utf-8").splitlines() if l and l[0]!="#" for w in l.split()]
    seq=[(t,(v or "?").strip("<>") if v!="" else "") for a,t,v in S if t is not None]
    i=0;rows=[];sure=0
    for w in W:
        d,_,r=w.partition("="); got="";sg=[]
        while len(got)<len(d) or (i<len(seq) and seq[i][1]=="" ):
            got+=seq[i][1]; sg.append(seq[i][0] or "[cut]"); i+=1
        assert got==d,(w,got,rows[-3:])
        st="not sure" if r else "sure"; sure+=not r
        rows.append("%d\t%s\t%s\t%s\t%s"%(len(rows)+1,d,r or d.replace("_"," ")," ".join(sg),st))
    assert i==len(seq),seq[i:]
    out["words.tsv"]="n\tdecoded\treading\tsigns\tstate\n"+"\n".join(rows)+"\n# sure %d of %d\n"%(sure,len(W))
    out["validation.tsv"]="# model: es-golden-age-nospace\n# source: transcription.txt with key.tsv and key_added.tsv\n"+"".join("%s\t%s\n"%(t,"-" if v=="" else "?" if v in(None,"?") else v.strip("<>").replace("_","").lower()) for t,v in signs)
    bad=0
    for n,x in out.items():
        p=HERE/n
        if "--check" in sys.argv:
            same=p.exists() and p.read_bytes()==x.encode(); bad+=not same; print(n,"same" if same else "DIFFERENT")
        else: p.write_bytes(x.encode())
    print("signs %d, with a value %d; words %d, sure %d"%(len(signs),ok,len(W),sure)); sys.exit(bad>0)
if __name__=="__main__": main()
