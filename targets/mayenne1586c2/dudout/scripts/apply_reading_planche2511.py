"""Apply the plate-2511 answers to the annotated reading (letters) and to the plain reading (markdown).
   python apply_reading_planche2511.py annotated_in annotated_out md_in md_out"""
import sys
A=[("qu'il n'y en doit [?qu'une] [?n de ment] pour","qu'il n'y en doit qu'un {comme}ndement pour"),("quelque [comme]ndement","quelque {comme}ndement"),("entre {les} mains","entre les mains"),("qui nous [?le fort] particulierement","qui nous [?le] fort particulierement"),("des [f]inances","des finances"),("com{p}rendre l[e] tort","com{p}rendre le tort")]
P=[("qu'il n'y en doit [?qu'une] [?n de ment] pour","qu'il n'y en doit qu'un commendement pour"),("quelque [comme]ndement","quelque commendement"),("qui nous [?le fort] particulierement","qui nous [?le] fort particulierement"),("des [f]inances","des finances"),("comprendre l[e] tort","comprendre le tort"),("after the sign-by-sign image round of 12 Nov 2026 (Brice Dudout)","after the image round of 12 Nov 2026 and the blind sign plate of 26 Nov 2026 (Brice Dudout)")]
for src,dst,R in ((sys.argv[1],sys.argv[2],A),(sys.argv[3],sys.argv[4],P)):
    t=open(src,encoding="utf-8").read()
    for a,b in R:
        assert t.count(a)==1,a; t=t.replace(a,b)
    open(dst,"w",encoding="utf-8").write(t)
