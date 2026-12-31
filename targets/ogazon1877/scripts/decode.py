"""decode.py: decode the telegrams with key.tsv. Run in the target folder: python scripts/decode.py. Writes texts/decryption_*.txt.
Capitals = value from a clear copy, by count along a list or by the shift (grades A, A2, B); [?X] = value found by place and sense (C, C+, C2);
[!X] = a figure of the telegram changed (D), or a word that only the clerk of the time gives; <n> = no value; lower case = clear words."""
import re
rows=[l.rstrip("\n").split("\t") for l in open("key.tsv",encoding="utf8") if not l.startswith("#")]
col={c:i for i,c in enumerate(rows[0])}
# key_additions.tsv (issues #4348, #4349): new words for M and CH, and words of key.tsv that a clear copy has proved since
more=[l.rstrip("\n").split("\t") for l in open("key_additions.tsv",encoding="utf8") if not l.startswith("#")][1:]
PROVED={r[2] for r in more if r[0]=="proved"}
DOCS={"11826-107":"TL","11826-108":"TL","9920-36":"M","12075-9":"TL","9920-19":"TL","12075-4":"TL","11837-14":"M","11838-42":"M","11686-53":"F","11686-148":"F",
      "11836-242":"M","11836-255":"M","11836-296":"M","11837-34":"M","11837-60":"M","11677-9":"CH","11772-10":"CH","12032-77":"M"}
FIX={("11826-107",2123):"DICTAR",("12075-9",961):"GOBERNADOR",("12075-9",3919):"FUERZA",("12075-4",193):"OR",("11686-53",4603):"PIQUETE",("11686-148",614):"ATACAR"}
# 2096 (11677-9): the table has ejercito; the sense wants eleccion, 2101: a hole. 499 is written 4. 99: 4099. 2442, 2372, 132, 5681: a figure wrong or lost (esa 2446, entera 2352, confianza 1352, tiempo 5881). 2484: place 2409 (este) with the constant of Mier y Teran; the key lists 2485. 4787: one after the 4786 of the first sending.
ALSO={("11837-14",2484):"ESTE",("12075-9",4787):"[?MANDAR]",("11837-14",6505):"[?UN]",("11677-9",2096):"[?ELECCION]",("11677-9",499):"[?OBLIGACION]",("11836-255",2442):"[?ESA]",("11836-296",2372):"[?ENTERA]",("11836-296",132):"[?CONFIANZA]",("11677-9",5681):"[?TIEMPO]",("9920-19",21):"‹21›"}
# 11772-10 (issue #4954): 6083 = tropa 6158 with the constant of CH for t (-75, seen in temor 5888 = 5813). The others by place and sense: 222 stands before ri 223, 5410 is salida, 4483 is one before poblado 4484.
ALSO.update({("11772-10",6083):"TROPA",("11772-10",222):"[?RI]",("11772-10",5410):"[?SALIR]",("11772-10",4483):"[?POBLACION]"})
def table(c):
    t={}
    for r in rows[1:]:
        r=r+[""]*(len(rows[0])-len(r))
        for v in r[col[c]].replace("*","").split("/"):
            if not v.strip().isdigit(): continue
            n=int(v); g="A2" if r[col["word"]] in PROVED else r[col["grade"]]
            if n in t and t[n][1][0] in "AB" and r[col["word"]]!="decir": continue
            t[n]=(re.sub(r" \(.*","",r[col["word"]]),g)
    if c in("M","CH"):
        for r in more:
            v=r[4 if c=="M" else 5] if r[0]!="proved" else ""
            n=int(v.strip("*")) if v.strip("*").isdigit() else None
            if n is None or (n in t and t[n][1][0] in "AB" and r[2]!="bandido"): continue
            t[n]=(r[2],r[3])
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
                if "?" in x: o.append("[?CASO]" if (f,x)==("11836-296","1?6") else "‹%s›"%x); continue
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
