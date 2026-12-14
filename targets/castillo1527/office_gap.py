"""Width of the possible missing e before 15 in Castillo's second title."""
from itertools import product
from sys import argv

from PIL import Image

from replay import decode, rows
from verso_collation.eight_forms import components, SIDES, CORNERS


# Position of 15: left, top, split, right, bottom in upright printed sheets.
# Half-open boxes for the two written groups, including any intervening space.
PAIRS = {
    21: (408, 575, 452, 473, 615),
    83: (493, 688, 524, 541, 715),
    104: (572, 722, 590, 613, 751),
    138: (652, 796, 696, 718, 826),
    141: (755, 796, 800, 824, 830),
    239: (749, 1022, 785, 810, 1054),
    272: (838, 1097, 871, 898, 1130),
    360: (658, 1316, 709, 734, 1349),
    372: (460, 291, 484, 504, 323),
    407: (440, 362, 485, 508, 390),
    513: (531, 575, 575, 598, 604),
    553: (753, 626, 790, 814, 660),
    567: (609, 667, 653, 675, 700),
    595: (355, 757, 396, 421, 784),
}


def span(image, box, minimum):
    l, t, r, b = box
    ink = {xy for xy in product(range(l, r), range(t, b)) if image.getpixel(xy) == 0}
    xs = [x for group in components(ink, SIDES+CORNERS) if len(group) >= minimum
          for x, _ in group]
    return min(xs), max(xs)


def main(front, back, publisher):
    sheets = [Image.open(path).convert('L').transpose(Image.Transpose.ROTATE_90)
              for path in (front, back)]
    other = Image.open(publisher).convert('L')
    if any(im.size != (1100, 1700) for im in sheets) or other.size != (530, 735):
        raise ValueError("Expected Mena García pp. 33 and 34, then the OpenEdition verso")
    data = decode()
    labels = [s for row in data for s in row[3].split()]
    faces = [row[0].startswith('179v') for row in data for _ in row[3].split()]
    if [n for n, s in enumerate(labels, 1) if s == '15'] != list(PAIRS):
        raise ValueError("Check 15 coordinates against the reviewed copy")
    other_b = {85: (580, 688, 614, 713), 448: (802, 433, 836, 457)}
    if [n for n, s in enumerate(labels, 1) if s == 'bar4low'] != [*other_b, 552]:
        raise ValueError("Check b coordinates against the reviewed copy")
    accepted = {n for w in rows('word_alignment.tsv') if w['status'] == 'read'
                for n in range(int(w['first']), int(w['last'])+1)}
    letters = ''.join(row[4] for row in data)
    for minimum in (1, 5, 10, 15, 20):
        print("Minimum component area", minimum)
        for n, box in other_b.items():
            start, end = span(sheets[faces[n-1]], box, minimum)
            print(n, 'bar4low width', end-start+1)
        for n, (l, t, split, r, b) in PAIRS.items():
            page = sheets[faces[n-1]]
            a, x = span(page, (l, t, split, b), minimum)
            y, z = span(page, (split, t, r, b), minimum)
            print(n, letters[n-2:n], "read" if {n-1, n} <= accepted else "tentative",
                  "widths and gap", x-a+1, y-x-1, z-y+1, "total", z-a+1)
            if n == 553:
                print("Edges", x, y)
    print("Publisher column minima x=346..353, y=251..269",
          [min(other.getpixel((x, y)) for y in range(251, 270)) for x in range(346, 354)])


if __name__ == '__main__':
    main(*argv[1:])
