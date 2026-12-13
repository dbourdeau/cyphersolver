"""Show the heading beside comparisons from the complete canvas 319 image."""
import sys
from PIL import Image, ImageDraw

# Native pixel coordinates, origin at top left.
SAMPLES = [
    ("Heading", (390, 87, 737, 130)),
    ("1 credit", (490, 128, 566, 157)),
    ("2 felix", (650, 159, 713, 186)),
    ("3 formidine", (516, 177, 621, 206)),
    ("6 confert", (583, 249, 651, 280)),
    ("8 Et postquam", (349, 296, 473, 334)),
    ("12 Et postquam", (359, 409, 476, 445)),
    ("13 ad prelia", (622, 435, 697, 470)),
]


def main():
    with Image.open(sys.argv[1]) as image:
        if image.size != (1513, 2000):
            raise ValueError("Use the full 1513 x 2000 canvas")
        sheet = Image.new("RGB", (1200, 145 * len(SAMPLES)), "white")
        draw = ImageDraw.Draw(sheet)
        for i, (label, box) in enumerate(SAMPLES):
            crop = image.crop(box)
            draw.text((5, i * 145 + 40), label, fill="black")
            sheet.paste(crop.resize((3 * crop.width, 3 * crop.height)), (132, i * 145))
        sheet.save(sys.argv[2])


if __name__ == "__main__":
    main()
