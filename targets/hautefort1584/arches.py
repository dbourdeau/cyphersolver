"""Check short diamond, tall diamond and arch forms on BnF views 215–217."""
from pathlib import Path
import subprocess
import sys

from code_context import KEYS, streams

# Half-scale views. Centres are quarter-scale offsets from the listed origins.
PAGES = {
    "f207r": (215, 2900, 1050, 14, [
        (438,27),(108,67),(389,62),(691,55),(339,100),(607,90),(346,130),
        (217,174),(381,167),(536,162),(80,211),(158,208),(234,208),
        (684,228),(295,279),(400,314),(604,340),(357,429),(268,469),
        (601,458),(38,507),(205,505),(645,484)]),
    "f207v": (216, 500, 1080, 10, [
        (565,-4),(686,1),(98,20),(309,67),(642,78),(373,105),(108,137),
        (458,187),(373,266),(486,349),(727,347)]),
    "f208v": (217, 450, 900, 10, [
        (669,119),(259,175),(410,177),(601,254),(700,334),(670,375)]),
}


def sheet(folder, sites, filename="arches.png"):
    from PIL import Image, ImageDraw
    folder.mkdir(parents=True, exist_ok=True)
    out = Image.new("L", (900, 144*((len(sites)+5)//6)), 255)
    draw = ImageDraw.Draw(out)
    crops = {}
    for view in (215,216,217):
        path = folder / f"{view}.jpg"
        if not path.exists():
            url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f{view}/full/pct:50/0/default.jpg"
            subprocess.run(["curl","-fsSL","--retry","2",url,"-o",str(path)], check=True)
        with Image.open(path) as im:
            for i,(p,n,k,s,x,y) in enumerate(sites):
                v,a,b,_,_ = PAGES[p]
                if v != view:
                    continue
                u,w = 150*(i%6),144*(i//6)
                x,y = a+2*x,b+2*y
                crops[i] = im.crop((x-25,y-25,x+25,y+25)).convert("L")
                out.paste(crops[i].resize((120,120)),(u,w))
                draw.text((u+2,w+122), f"{p} {n}.{k} {s}", fill=0)
    out.save(folder/filename)
    return [crops[i] for i in range(len(sites))]


def bitmap(im, radius, threshold):
    # Pad rows to 64 bits for translations of up to ten pixels.
    return sum(1 << ((30+j)*64+30+i)
               for i in range(-radius,radius+1) for j in range(-radius,radius+1)
               if im.getpixel((25+i,25+j)) < threshold)


def compare(crops, sites, before_u):
    for radius in (13,15,17):
        for threshold in (100,140,180):
            masks = [bitmap(im,radius,threshold) for im in crops]
            print("width", 2*radius+1, "threshold", threshold)
            for i, (p,n,k,*_) in enumerate(sites):
                if (p,n,k) not in before_u:
                    continue
                m = masks[i]
                shifts = [(m << 650) >> (650-64*j-d)
                          for j in range(-10,11) for d in range(-10,11)]
                scores = [(2*max((t & z).bit_count() for z in shifts) /
                           (m.bit_count()+t.bit_count()), sites[q][:3])
                          for q,t in enumerate(masks) if q != i]
                score, best = max(scores)
                print(p,n,k,"->",*best,round(score,3))


def main():
    sites = []
    for page, (_,_,_,limit,coords) in PAGES.items():
        labels = [(p,n,k,s) for _,(p,n,k),s in streams()
                  if p==page and int(n)<=limit and s in ("^","^!","arch")]
        sites.extend((*a,*b) for a,b in zip(labels,coords,strict=True))
    sites.append(("f207v","20",7,"^",246,762))
    seq = [(loc,s) for hand,loc,s in streams() if hand]
    before_u = {loc for (loc,s), (other,t) in zip(seq,seq[1:])
                if loc[0] == other[0] and s in ("^","arch") and KEYS[1].get(t) == "u"}
    # Preserve the original comparison before adding the a-shaped signs.
    extra = ("f207r", "14", 1)
    assert extra in before_u
    before_u.remove(extra)
    sites = [s for s in sites if s[:3] != extra]
    assert len(sites) == 40
    assert before_u == {("f207r","05",10), ("f207r","08",12), ("f207v","08",12),
                        ("f207v","20",7), ("f208v","06",22)}
    assert {loc for loc,s in seq if s == "arch" and loc != extra} == before_u - {
        ("f207r","05",10), ("f207v","20",7)}
    labels = dict(seq)
    assert all(labels[p,n,k] == s for p,n,k,s,_,_ in sites)
    for i,(loc,s) in enumerate(seq):
        if loc in before_u:
            print(loc,s,[t for _,t in seq[i:i+5]])
    if len(sys.argv)==2:
        folder = Path(sys.argv[1])
        compare(sheet(folder,sites), sites, before_u)
        # All 23 signs originally labelled a on 207r, in reading order.
        coords = [(449,25),(442,61),(533,92),(307,171),(468,273),(617,307),
                  (158,360),(414,390),(605,415),(487,462),(38,507),(124,542),
                  (260,541),(508,532),(62,580),(175,623),(309,620),(301,658),
                  (483,733),(551,816),(362,862),(84,945),(365,977)]
        forms = [loc for loc,s in seq if loc[0] == "f207r" and (s == "a" or loc == extra)]
        extended = sites + [(*loc, labels[loc], *xy) for loc,xy in zip(forms,coords,strict=True)]
        print("Including signs formerly read as a on 207r")
        compare(sheet(folder,extended,"arches-a.png"), extended, set(forms))


if __name__ == "__main__":
    main()
