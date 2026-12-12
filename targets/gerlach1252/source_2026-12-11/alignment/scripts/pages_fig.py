# per-leaf text of the archive.org djvu.xml (data only; parsed with regex, nothing executed)
import re,sys,json,html
x=open(sys.argv[1],encoding="utf-8").read()
objs=re.split(r"<OBJECT ",x)[1:]
out=[]
for i,o in enumerate(objs):
    lines=[]
    for ln in re.findall(r"<LINE>(.*?)</LINE>",o,flags=re.S):
        ws=[html.unescape(w) for w in re.findall(r"<WORD[^>]*>(.*?)</WORD>",ln,flags=re.S)]
        lines.append(" ".join(ws))
    out.append({"leaf":i,"lines":lines})
json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False)
print(len(out),"leaves")
