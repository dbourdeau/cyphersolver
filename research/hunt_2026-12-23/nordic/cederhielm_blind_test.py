"""Cederhielm, St Petersburg 1726 (Riksarkivet R0003201): are the passages marked B, BB and AA filler?
Digits typed from images 256-259, 268, 269. 'read' = passages with the reading of the time between the lines.
Test: share of neighbouring digits that go up by one (…567…), the habit of made-up digits, against
20,000 random windows of the same length cut from the read passages (control)."""
import random
read=("3132815231920422477287077793 9 295 9593430562 739332896245354184356955177741743177 285347939 "
"4954650632477287 236452618464145926029246047650513497685341 5774670763 565 281 3942023698 4046256523 9640 497 "
"7779390394 15473256201741394696 18 669024377731236509887 53464 1594970698 68845360146 "
"46545420922422181231515344258674632632146 618 672319909252318194 63108 883428 145059462829246554223029 24 "
"3543391561354065523513181184655628639296 868 4094 18649340904 7460 845821218292086961 8 4424869442215360580 8 "
"486777336943 41306567586914531728 14043")
blind={"BB, image 257":"58434756890106858","B, image 268":"58405621025683567789015789 43890",
"AA, image 269":"445278 192443377629531854967 6209552955627444137895954352"}
def runs(parts):
    a=b=0
    for p in parts:
        for x,y in zip(p,p[1:]): b+=1; a+=int(y)==int(x)+1
    return a/b
R="".join(c for c in read if c.isdigit()); random.seed(1)
print("read passages",len(R),"digits, share up-by-one %.3f"%runs([R]))
for k,v in blind.items():
    p=v.split(); n=len("".join(p)); o=runs(["".join(p)] if k!="AA, image 269" else p)
    m=20000; c=sum(runs([R[i:i+n]])>=o for i in (random.randrange(len(R)-n) for _ in range(m)))
    print(k,n,"digits, %.3f"%o,"control windows as high: %.4f"%(c/m))
