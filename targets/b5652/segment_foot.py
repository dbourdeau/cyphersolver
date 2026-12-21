import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage


def main():
    parser = argparse.ArgumentParser(description="Reproduce the failed B 5652 recto-foot segmentation experiment.")
    parser.add_argument("image", type=Path, help="Native-resolution B 5652-1 recto image")
    parser.add_argument("--output-dir", type=Path, required=True, help="Directory for the overlay and component table")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    origin = (100, 2050)
    bounds = (100, 2050, 4400, 2600)
    image = Image.open(args.image).convert("L")
    crop = image.crop(bounds)
    pixels = np.asarray(crop, dtype=float)
    background = ndimage.gaussian_filter(pixels, 35)
    ink = background - pixels > 24
    labels, _ = ndimage.label(ink)
    objects = []
    for label, slices in enumerate(ndimage.find_objects(labels), 1):
        if slices is None:
            continue
        ys, xs = slices
        area = int((labels[slices] == label).sum())
        x0, x1 = xs.start, xs.stop
        y0, y1 = ys.start, ys.stop
        if area >= 35 and y1 - y0 >= 8 and x1 - x0 >= 2:
            objects.append([x0, y0, x1, y1, area])

    objects.sort(key=lambda box: box[0])
    merged = []
    for box in objects:
        if merged:
            last = merged[-1]
            overlap = min(last[2], box[2]) - max(last[0], box[0])
            gap = box[0] - last[2]
            same_x = overlap >= 0 or gap <= 12
            close_y = max(last[1], box[1]) - min(last[3], box[3]) < 65
            if same_x and close_y:
                last[0] = min(last[0], box[0])
                last[1] = min(last[1], box[1])
                last[2] = max(last[2], box[2])
                last[3] = max(last[3], box[3])
                last[4] += box[4]
                continue
        merged.append(box)

    colour = Image.open(args.image).convert("RGB").crop(bounds)
    draw = ImageDraw.Draw(colour)
    lines = ["id\tx\ty\tw\th\tarea"]
    for index, box in enumerate(merged, 1):
        x0, y0, x1, y1, area = box
        draw.rectangle((x0, y0, x1, y1), outline=(255, 0, 0), width=2)
        draw.text((x0, max(0, y0 - 22)), str(index), fill=(255, 0, 0))
        lines.append(f"{index}\t{origin[0] + x0}\t{origin[1] + y0}\t{x1 - x0}\t{y1 - y0}\t{area}")

    (args.output_dir / "foot-boxes.tsv").write_text("\n".join(lines) + "\n")
    colour.save(args.output_dir / "foot-boxes.png")
    print(f"{len(merged)} components")


if __name__ == "__main__":
    main()
