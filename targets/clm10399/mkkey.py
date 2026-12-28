import sys,collections
W=sys.argv[1]; c=collections.defaultdict(list)
for l in open(W+"/transcription-clm10399-v23.tsv"):
    if l[0]=="#":continue
    r,p,g,gl,al=l.rstrip("\n").split("\t")
    for x,a in zip(g.split(),al): c[x].append((a,r))
print("# Key of BSB Clm 10399 no. 3 (scan 23), rebuilt from the period glosses; one reading; nothing taken from DECODE R4126\n# number\tletter\tcount\tstatus\truns")
inf={"24":"c","21":"h","27":"w/u"}
for k in sorted(c,key=lambda s:(s[0]=="?",s)):
    ls={a for a,_ in c[k]}; doubt="?" in k; good=ls-{"."}
    st="doubt (digit)" if doubt else "glossed" if len(good)==1 and "." not in ls else "glossed; also in an open position" if len(good)==1 else "CONTRADICTION" if len(good)>1 else "open (gloss does not align)"
    v="/".join(sorted(good)) or "?"
    print(k,v,len(c[k]),st,",".join(r for _,r in c[k]),sep="\t")
