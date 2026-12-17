"""Compare the X signs on 209r and the lines with proposed p in the other leaves."""
from pathlib import Path
import sys
import subprocess
from statistics import median
from code_context import streams
from tall_j import X

# Centres at half scale. The 209r list is relative to (2800,405) in quarter-scale units.
CENTRES = {
    ("f207r",12): (215, [(3218,1913),(3734,1893)]),
    ("f208r",24): (216, [(2338,2964),(3120,2924),(3280,2928)]),
    ("f208v",3): (217, [(994,1174),(1374,1174),(1843,1198)]),
    ("f208v",10): (217, [(1513,1730)]),
    ("f209r",0): (217, [(2800+2*x,405+2*y) for x,y in [
        (140,41),(671,45),(231,117),(521,118),(679,121),(421,155),
        (64,204),(382,244),(652,237),(206,276),(675,276),(176,316),
        (65,355),(449,361),(602,365),(604,398),(201,433),(156,470),
        (360,478),(303,517),(420,595),(482,597),(184,629),(630,638),
        (248,747),(385,751),(362,833),(616,838),(361,910),(585,912),
        (142,951),(264,951),(419,989),(590,991)]]),
}


def inventory():
    sites = []
    for (p,line),(view,centres) in CENTRES.items():
        labels = [(int(n),k,s) for _,(f,n,k),s in streams()
                  if p == f and (not line or int(n) == line) and s.startswith("X")]
        for (n,k,s),(x,y) in zip(labels, centres, strict=True):
            sites.append((p,n,k,s,view,x,y))
    assert {r[:3] for r in sites if r[3] == "X-flat"} == {r[:3] for r in X[4:9]}
    assert sum(r[3] == "X" for r in sites) == 37
    assert len(sites) == 43
    for f,n,k,v,x,y in X[:4] + X[9:]:
        sites.append((f,n,k,"first",v,x,y))
    return sites


def gap(im, threshold, dx, dy):
    # x increases to the right, y down. Find the main stroke in the right half.
    ink = {(x,y) for x in range(3,31) for y in range(-5,28)
           if im.getpixel((x+36+dx, y+36+dy)) < threshold}
    if not ink:
        return None
    left = ink.copy()
    parts = []
    while left:
        seed = left.pop()
        stack = [seed]
        part = {seed}
        while stack:
            x,y = stack.pop()
            for i in (-1,0,1):
                for j in (-1,0,1):
                    point = x+i,y+j
                    if point in left:
                        part.add(point)
                        stack.append(point)
                        left.remove(point)
        parts.append(part)
    main = max(parts, key=len)
    gaps = []
    for y in range(-2,26):
        xs = sorted(x for x,r in ink if r == y)
        gaps.extend(b-a-1 for a,b in zip(xs,xs[1:]) if (a,y) in main and b >= 11)
    return max(gaps, default=0)


def sheet(folder, sites):
    from PIL import Image, ImageDraw
    folder.mkdir(parents=True, exist_ok=True)
    out = Image.new("L",(8*125,7*150),255)
    draw = ImageDraw.Draw(out)
    for view in (164,166,167,215,216,217):
        path = folder / f"{view}.jpg"
        if not path.exists():
            ark = "btv1b9063927n" if view >= 215 else "btv1b90639282"
            url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{view}/full/pct:50/0/default.jpg"
            subprocess.run(["curl","-fsSL","--retry","2",url,"-o",str(path)], check=True)
        with Image.open(path) as page:
            for i,(p,n,k,s,v,x,y) in enumerate(sites):
                if v!=view:
                    continue
                u,w = 125*(i%8),150*(i//8)
                im = page.crop((x-36,y-36,x+36,y+36)).convert("L")
                scores = [gap(im,t,dx,dy) for t in (120,160,200)
                          for dx,dy in ((0,0),(-2,0),(2,0),(0,2),(0,-2))]
                values = [a for a in scores if a is not None]
                print(i,p,n,k,s,len(values),min(values),median(values),max(values))
                im = im.crop((4,4,68,68))
                out.paste(im.resize((120,120)), (u,w))
                draw.text((u+3,w+123),f"{i} {p}.{n}.{k}  {median(values):g}",fill=0)
    out.save(folder/"x_arms.png")


if __name__ == "__main__":
    sites=inventory()
    if len(sys.argv)==2:
        sheet(Path(sys.argv[1]),sites)
