"""decode.py: decode the telegrams with key.tsv. Run in the target folder: python scripts/decode.py. Writes texts/decryption_*.txt.
Capitals = value from a clear copy, by count along a list or by the shift (grades A, A2, B); [?X] = value found by place and sense (C, C+, C2);
[!X] = a figure of the telegram changed (D), or a word that only the clerk of the time gives; <n> = no value; lower case = clear words."""
import re
rows=[l.rstrip("\n").split("\t") for l in open("key.tsv",encoding="utf8") if not l.startswith("#")]
col={c:i for i,c in enumerate(rows[0])}
DOCS={"11826-107":"TL","11826-108":"TL","9920-36":"M","12075-9":"TL","9920-19":"TL","12075-4":"TL","11837-14":"M","11838-42":"M","11686-53":"F"}
FIX={("11826-107",2123):"DICTAR",("12075-9",961):"GOBERNADOR",("12075-9",3919):"FUERZA",("12075-4",193):"OR",("11686-53",4603):"PIQUETE"}
# 2484: place 2409 (este) with the constant of Mier y Teran; the key lists 2485. 4787: one after the 4786 of the first sending. 729: the shift gives "bajo", which makes no sense there: left open.
ALSO={("11837-14",2484):"ESTE",("12075-9",4787):"[?MANDAR]",("11837-14",6505):"[?UN]",("11838-42",729):"‹729›",("9920-19",21):"‹21›"}
def table(c):
    t={}
    for r in rows[1:]:
        r=r+[""]*(len(rows[0])-len(r))
        for v in r[col[c]].replace("*","").split("/"):
            if not v.strip().isdigit(): continue
            n=int(v); g=r[col["grade"]]
            if n in t and t[n][1][0] in "AB" and r[col["word"]]!="decir": continue
            t[n]=(re.sub(r" \(.*","",r[col["word"]]),g)
    return t
def run(f,c):
    t=table(c); out=[]
    for l in open(f"transcription_{f}.txt",encoding="utf8"):
        if l.startswith("#"): continue
        o=[]
        for x in l.split():
            if x.startswith("<"): o.append(x[1:-1].lower())
            elif x=="=": o.append("=")
            elif x=="qq": o.append("(pl.)")
            elif x.endswith("cs"): o.append("("+x+")")
            else:
                n=int(x.replace("+",""))
                if (f,n) in FIX: o.append("[!%s]"%FIX[f,n]); continue
                if (f,n) in ALSO: o.append(ALSO[f,n]); continue
                v=t.get(n)
                o.append("‹%s›"%n if not v else v[0].upper() if v[1][0] in "AB" else "[?%s]"%v[0].upper())
        out.append(" ".join(o))
    return "\n".join(out)+"\n"
if __name__=="__main__":
    H="# output of scripts/decode.py: capitals = value; [?X] = value by place and sense; [!X] = figure changed or given by the clerk; ‹n› = no value; lower case = clear words\n"
    for f,c in DOCS.items():
        open(f"texts/decryption_{f}.txt","w",encoding="utf8",newline="\n").write(H+run(f,c))
