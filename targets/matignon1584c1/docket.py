"""Compare f.152r with the docket side of Gallica view 161. See NOTES for crops."""
from pathlib import Path
import sys

from PIL import Image, ImageChops, ImageFilter, ImageStat


def main(folder):
    recto = Image.open(folder / "h152.jpg").convert("L")
    back = Image.open(folder / "ver.jpg").convert("L")
    if recto.size != (2400, 1500) or back.size != (1185, 2080):
        raise ValueError("Use the two specified half-size IIIF details")
    # Put the foliation upright, then reflect the verso to face the recto.
    back = back.transpose(Image.Transpose.ROTATE_270).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    # The corresponding strokes are lighter than the surrounding paper here.
    contrast = ImageChops.subtract(back.filter(ImageFilter.GaussianBlur(2)),
                                  back.filter(ImageFilter.GaussianBlur(15)), offset=128)
    # Single approximate map from recto to reflected verso, fitted by inspection
    # and comparing offsets in several windows of this same sheet.
    mapped = contrast.transform((1700, 1250), Image.Transform.AFFINE,
                                (1, .05, 102, -.055, 1, -354), Image.Resampling.BILINEAR)
    offsets = (-90, -60, -30, 0, 30, 60, 90)
    print("top / dx", *offsets, sep="\t")
    wins = 0
    for y in range(670, 1174, 72):
        ink = recto.crop((275, y, 1480, y+72)).point(lambda v: 255 if v < 125 else 0)
        scores = []
        for dx in offsets:
            sample = mapped.crop((275+dx, y, 1480+dx, y+72))
            scores.append(ImageStat.Stat(sample, ink).mean[0]-128)
        print(y, *(f"{s:.2f}" for s in scores), sep="\t")
        wins += scores[3] > max(scores[:3] + scores[4:])
    print(f"Central offset highest in {wins}/7 bands")
    out = Image.new("L", (1400, 1150), 255)
    for j, im in enumerate((recto, mapped.point(lambda x: 128-10*(x-128)))):
        out.paste(im.crop((170, 622, 1570, 1192)), (0, j*580))
    out.save(folder / "docket.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
