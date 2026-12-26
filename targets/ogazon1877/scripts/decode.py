"""decode.py: decode the three telegrams with key.tsv. Run in the target folder. Prints the decryption files.
Capitals = value from a clear copy, by count along a list or by the shift (grades A, A2, B); [?X] = value found by place and sense (C);
[!X] = the draft's figure changed (D); <n> = no value; lower case = clear words."""
import re,sys
rows=[l.rstrip("\n").split("\t") for l in open("key.tsv",encoding="utf8") if not l.startswith("#")]
col={c:i for i,c in enumerate(rows[0])}
def table(c):
    t={}
    for r in rows[1:]:
        v=r[col[c]].rstrip("*")
        if not v: continue
        n=int(v); syl=r[0]=="syllable"; g=r[col["grade"]]
        if n in t and t[n][1][0] in "AB" and g[0] not in "AB": continue
        t[n]=(re.sub(r" \(.*","",r[1]),g,syl)
    return t
def run(f,c):
    t=table(c); out=[]
    for l in open(f,encoding="utf8"):
        if l.startswith("#"): continue
        o=[]
        for x in l.split():
            if x.startswith("<"): o.append(x[1:-1].lower())
            elif x=="=": o.append("=")
            elif x=="qq": o.append("(pl.)")
            elif x.endswith("cs"): o.append("("+x+")")
            else:
                v=t.get(int(x))
                if int(x)==2123 and c=="TL_Tolentino": o.append("[!DICTAR]"); continue
                o.append("‹%s›"%x if not v else v[0].upper() if v[1][0] in "AB" else "[?%s]"%v[0].upper())
        out.append(" ".join(o))
    return "\n".join(out)+"\n"
if __name__=="__main__":
    H="# output of scripts/decode.py: capitals = value; [?X] = value by place and sense; [!X] = figure changed; lower case = clear words\n"
    for f,c in (("11826-107","TL_Tolentino"),("11826-108","TL_Tolentino"),("9920-36","M_MierTeran")):
        open(f"texts/decryption_{f}.txt","w",encoding="utf8",newline="\n").write(H+run(f"transcription_{f}.txt",c))
