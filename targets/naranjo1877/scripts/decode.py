"""decode.py: decode both telegrams with key.tsv, and count. Run in the target folder. Capitals = clear words, <n> = no value."""
k=dict(l.split("\t")[:2] for l in open("key.tsv",encoding="utf8") if l[0].isdigit())
for i in ("11685-85","11685-137"):
    out=[];n=0
    for l in open(f"transcription_{i}.txt",encoding="utf8"):
        if l.startswith("#"): continue
        s=""
        for x in l.split():
            if x=="/": s+=" / "
            elif x.startswith("<"): s+=" "+x[1:-1].upper()+" "
            else: n+=1; s+=k.get(x,x if x.isalpha() else "‹"+x+"›")
        out.append(" ".join(s.split()))
    open(f"texts/decryption_{i}.txt","w",encoding="utf8",newline="\n").write("# output of scripts/decode.py; capitals = clear words\n"+"\n".join(out)+"\n")
    print(i,n,"signs")
