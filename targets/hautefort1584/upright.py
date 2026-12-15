"""Measure the ink path from a diamond to the region above it."""
from pathlib import Path
import sys

from PIL import Image
from rising import sites
from code_context import streams


def path(tile, rise, diagonal=True):
    # Grow ink from dark to pale. At what level does the central box
    # first connect to the row above? Stay inside the 49-pixel tile.
    low, high = tile.getextrema()
    pixels = tile.load()
    def reaches(level):
        stack = [(x,y) for x in range(14,35) for y in range(54,75)
                 if pixels[x,y] <= level]
        seen = set(stack)
        while stack:
            x,y = stack.pop()
            if y <= 64-rise:
                return True
            for i in range(max(0,x-1),min(49,x+2)):
                for j in range(y-1,min(88,y+2)):
                    if not diagonal and i != x and j != y:
                        continue
                    if (i,j) not in seen and pixels[i,j] <= level:
                        seen.add((i,j))
                        stack.append((i,j))
        return False
    a,b = low-1,high
    while b-a>1:
        m = (a+b)//2
        if reaches(m):
            b=m
        else:
            a=m
    return round((high-b)/(high-low),3)


def main(folder):
    signs = {loc:s for _,loc,s in streams()}
    pages = {v:Image.open(folder/f"{v}.jpg").convert("L") for v in (165,166,167,215,216,217)}
    controls = list(sites(signs))
    assert len(controls) == 62
    controls.append((("f207r","24",8),215,3317,2859))
    for loc,v,x,y in controls:
        tile = pages[v].crop((x-24,y-64,x+25,y+24))
        print('.'.join(map(str,loc)), signs[loc], *(path(tile,r) for r in (30,36,42)))
        if loc == ('f161r-end','24',21):
            assert signs[loc] == '^'
            for diagonal in (True,False):
                scores = [path(pages[v].crop((x-24+dx,y-64+dy,x+25+dx,y+24+dy)),
                               36, diagonal)
                          for dx in (-3,0,3) for dy in (-3,0,3)]
                print('shift', 8 if diagonal else 4, min(scores), max(scores))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
