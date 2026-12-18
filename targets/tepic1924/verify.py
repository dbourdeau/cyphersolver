"""Audit the Tepic text without external packages. This script never rewrites a file."""
from collections import Counter
from pathlib import Path
import csv
import io
import json
import re
import unicodedata
import replay

def check(ok, message):
    if not ok:
        raise ValueError(message)

def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD",s.lower()) if c in "abcdefghijklmnopqrstuvwxyz")

def main():
    src = replay.text("transcription.txt")
    lines = src.splitlines()
    check("\n"+src in replay.text("diplomatic.txt"), "The diplomatic record and ciphertext differ")
    check(list(map(len,lines))==[51,56,59,60,59,60,61], "Column count changed")
    check(re.fullmatch(r"[A-Z 13\n-]+",src) and re.findall(r"\d+",src)==["13"] and src.count("-")==1, "Unexpected character")
    k = replay.key()
    alphabet="abcdefghijklmnopqrstuvwxyz"
    enc={v:c for c,v in k.items()}
    check("".join(enc[c] for c in alphabet)=="QWERTYUIOPASDFGHJKLZXCVBNM"[::-1], "Wrong alphabet")
    out=src.translate(str.maketrans(k))
    check(out==replay.text("decryption.txt"),"Mechanical text differs")
    check(out.translate(str.maketrans(enc))==src,"Round trip failed")
    for i,(a,b) in enumerate(zip(lines,out.splitlines()),1):
        print(f"{i}  {a}\n   {b}")
    counts=Counter(x for x in src if x.isalpha())
    n=sum(counts.values())
    print(n,"letters,",len(counts),"distinct. IC",round(sum(i*(i-1) for i in counts.values())/(n*(n-1)),7))
    print(" ".join(f"{k}:{v}" for k,v in counts.most_common()))
    print("Repeated groups:", [(w,c) for w,c in Counter(src.split()).most_common() if c>1])
    for width in [2,3,4]:
        tails=Counter(w[-width:] for w in src.replace("-","").split() if w.isalpha() and len(w)>=width)
        print("Repeated endings:",[(w,c) for w,c in tails.most_common() if c>=3])
    groups=replay.groups()
    raw=replay.reading()[replay.LABEL].split()
    cells=[(i,j) for i,line in enumerate(lines,1) for j,c in enumerate(line,1) if c.isalpha()]
    check(len(src.split())==70 and len(raw)==len(groups)==67,"Tokenization changed")
    check("".join(groups)=="".join(x for x in src if x.isalpha()),"Word joins lost letters")
    marked = doubtful = direct = at = 0
    edits=[]
    supported=set()
    for idx,(cipher,word) in enumerate(zip(groups,raw),1):
        mech=cipher.translate(str.maketrans(k))
        plain=fold(word)
        check(len(mech)==len(plain),f"Length differs at word {idx}")
        check((mech!=plain)==("[" in word and "]" in word),f"Missing or extraneous change mark at {idx}")
        marked+=int(mech!=plain)
        doubtful+=int("?" in word)
        for ch,before,after in zip(cipher,mech,plain):
            if before!=after:
                i,j=cells[at]
                edits.append([str(idx),f"{i}.{j}",ch,before,after,enc[after],plain])
                direct+=int(ch.lower()==after)
            else:
                supported.add(ch)
            at+=1
    rows=list(csv.reader(io.StringIO(replay.text("edits.tsv")),delimiter="\t"))
    check(rows[1:]==edits, "edits.tsv disagrees with the marked reading")
    check((at,n,len(edits),marked,doubtful,direct)==(340,340,27,21,4,8),"Audit totals differ")
    print(f"All {n} printed letters round-trip. {n-len(edits)} match the proposed reading. {len(edits)} edits, including {direct} printed as the proposed clear letter.")
    print(f"{len(groups)-marked}/{len(groups)} unchanged words, {marked-doubtful} bracketed restorations without question marks, {doubtful} flagged conjectures.")
    print("No unchanged example for",sorted(set(k)-supported))
    for level,expected in [("words",(67,46,21)),("units",(340,313,27))]:
        report=json.loads(replay.text("replay.json"))[level]
        check(tuple(report[j] for j in ("counted","exact","marked"))==expected and not report["silent"],"Replay mismatch")
    print("Verified.")

if __name__=="__main__":
    main()
