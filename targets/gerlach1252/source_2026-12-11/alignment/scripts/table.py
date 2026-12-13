import json,re,sys,collections
R=json.load(open(sys.argv[1]))
def pn(p): return int(re.sub(r"\D","",p.split('.')[1].split()[0]))
def sec(p):
    n=pn(p)
    return ('A pp.20-29 mercurius solis process' if n<=29 else 'B pp.30-38 (dosage, other recipes)' if n<=38 else 'C pp.40-68 Practica, first part' if n<=68
            else 'D pp.69-98 Practica, second part' if n<=98 else 'D2 pp.99-106 multiplicatio' if n<=106 else 'E pp.107-178 (later cipher pages, internal control)')
rows=[];S=collections.OrderedDict()
ctl=[k for k in ["xamolxis","alberto","part1","lullextract","hortulus"] if any(k in d for d in R.values())]
for p,d in R.items():
    best=max((d[k] for k in ("lull","arcanum")),key=lambda x:(x["chain_common"],x["score"])); which="lull" if best is d["lull"] else "arcanum"
    sc=max(d["lull"]["score"],d["arcanum"]["score"]); share=best["chain_common"]/best["words"]
    cls="matched" if share>=0.40 else "partial" if sc>=14 else "none"
    cmax=max((d[k]["score"] for k in ctl),default=0)
    rows.append((p,best["words"],sc,best["segments"],best["chain_common"],share,best["longest_run"],which if sc>=14 else "-",best["leaf"] if sc>=14 else "-",cmax,cls))
    s=S.setdefault(sec(p),collections.Counter()); s[cls]+=1; s["pages"]+=1; s["words"]+=best["words"]; s["common"]+=best["chain_common"]; s["segs"]+=best["segments"]; s["ctlmax"]=max(s["ctlmax"],cmax)
print("| Section | Pages | matched | partial | none | aligned passages | words in common / words | max control score |\n|---|---|---|---|---|---|---|---|")
T=collections.Counter()
for k,s in S.items():
    print(f"| {k} | {s['pages']} | {s['matched']} | {s['partial']} | {s['none']} | {s['segs']} | {s['common']} / {s['words']} = {100*s['common']/s['words']:.1f}% | {s['ctlmax']} |")
print()
print("| Page | words | best score | passages | words in common | share | longest run | where | leaf(s) | max control score | class |\n|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows: print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {100*r[5]:.0f}% | {r[6]} | {r[7]} | {r[8]} | {r[9]} | {r[10]} |")
