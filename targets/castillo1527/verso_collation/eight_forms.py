"""Measure enclosed areas in the native pixels of all twenty 8-shaped signs."""
import argparse
import csv
from itertools import product
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
LEVELS = range(25, 76, 5)
SIDES = ((0, 1), (0, -1), (1, 0), (-1, 0))
CORNERS = tuple(product((-1, 1), repeat=2))


def components(pixels, steps):
    remaining = set(pixels)
    while remaining:
        first = remaining.pop()
        group = {first}
        stack = [first]
        while stack:
            x, y = stack.pop()
            for dx, dy in steps:
                point = x + dx, y + dy
                if point in remaining:
                    group.add(point)
                    remaining.remove(point)
                    stack.append(point)
        yield group


def enclosed_areas(gray, width, height, threshold, radius):
    center_x, center_y = width // 2, height // 2
    ink = {pos for pos, value in gray.items() if value <= threshold}
    candidates = [group for group in components(ink, SIDES + CORNERS)
                  if any((x-center_x)**2 + (y-center_y)**2 <= radius**2 for x, y in group)]
    if not candidates:
        return []
    sign = max(candidates, key=len)
    pockets = [len(region) for region in components(gray.keys() - sign, SIDES)
               if all(0 < x < width-1 and 0 < y < height-1 for x, y in region)]
    return sorted(pockets, reverse=True)


def measure(image, center, binary):
    x, y = center
    dx, dy = (19, 19) if binary else (13, 12)
    patch = image.crop((x-dx, y-dy, x+dx+1, y+dy+1))
    width, height = patch.size
    gray = {(i, j): patch.getpixel((i, j)) for i, j in product(range(width), range(height))}
    if binary:
        return enclosed_areas(gray, width, height, 0, 11)
    values = sorted(gray.values())
    dark = values[int(0.02 * len(values))]
    pale = values[int(0.80 * len(values))]
    seconds = []
    for pct in LEVELS:
        threshold = dark + (pct / 100) * (pale - dark)
        areas = enclosed_areas(gray, width, height, threshold, 6)
        seconds.append(areas[1] if len(areas) >= 2 else 0)
    return seconds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('color_recto', 'publisher_recto', 'publisher_verso', 'pdf_verso'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    images = [Image.open(path).convert('L') for path in vars(args).values()]
    # pdfimages page 34 is stored sideways. Rotate by 90 degrees counterclockwise.
    images[3] = images[3].transpose(Image.Transpose.ROTATE_90)
    if [im.size for im in images] != [(566, 796), (537, 729), (530, 735), (1100, 1700)]:
        parser.error('unexpected plate dimensions; use the native images named in eight_forms.md')
    with (HERE / 'eight_forms.tsv').open(encoding='utf-8') as source:
        locations = list(csv.DictReader(source, delimiter='\t'))
    with (HERE.parent / 'decipherment.tsv').open(encoding='utf-8') as source:
        expected = {f"{row['folio_line'][3:].replace('.', '')}.{i}"
                    for row in csv.DictReader(source, delimiter='\t')
                    for i, sign in enumerate(row['reviewed_groups'].split(), 1)
                    if sign in ('8', 'closedEight')}
    if len(locations) != len(expected) or {r['location'] for r in locations} != expected:
        parser.error('the crop table does not match the 8-shaped signs in the reference')
    print('panel\tposition\tplate\tsecond_area_at_25_to_75_or_binary_areas\tlevels_with_two_areas')
    for row in locations:
        recto = row['location'].startswith('r')
        for which, index in (('primary', 0 if recto else 2), ('second', 1 if recto else 3)):
            center = int(row[which+'_x']), int(row[which+'_y'])
            values = measure(images[index], center, binary=index == 3)
            plate = ('color', 'publisher_recto', 'publisher_verso', 'printed_verso')[index]
            tally = sum(n >= 2 for n in values) if index != 3 else '-'
            print(row['panel'], row['location'], plate, ','.join(map(str, values)) or '-',
                  tally, sep='\t')


if __name__ == '__main__':
    main()
