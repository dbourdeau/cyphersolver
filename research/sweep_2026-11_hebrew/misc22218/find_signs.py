"""Rank possible TRHWNTR runs for visual review. Pass the directory of Cambridge JPEGs."""

from pathlib import Path
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw


HERE = Path(__file__).parent
SCALE = 0.6
SEQUENCE = (0, 1, 2, 3, 4, 0, 1)  # tav resh he vav nun tav resh


def templates():
    sheet = Image.open(HERE / "five-signs.png").convert("L")
    pairs = []
    for row in range(5):
        y = 100 + row * 115
        pair = []
        for x in (355, 575):
            pixels = np.array(sheet.crop((x, y, x + 110, y + 68)))
            width = np.where(pixels[35] < 235)[0][-1] + 1
            pair.append(pixels[:, :width])
        pairs.append(pair)
    return pairs


def responses(gray, exemplars, height):
    maps = []
    for pair in exemplars:
        best = np.full(gray.shape, -1, np.float32)
        for sample in pair:
            width = max(4, round(sample.shape[1] * height / sample.shape[0]))
            tpl = cv2.resize(sample, (width, height), interpolation=cv2.INTER_AREA)
            scores = cv2.matchTemplate(gray, tpl, cv2.TM_CCOEFF_NORMED)
            y, x = height // 2, width // 2
            view = best[y:y + scores.shape[0], x:x + scores.shape[1]]
            np.maximum(view, scores, out=view)
        maps.append(best)
    return maps


def rank_runs(gray, maps, height):
    # Trial equally spaced right-to-left centres. Handwriting may deviate locally.
    slack = max(1, height // 6)
    local = [cv2.dilate(m, np.ones((2 * slack + 1, 2 * slack + 1), np.uint8))
             for m in maps]
    best = None
    for factor in (.52, .68, .85, 1.05, 1.25):
        step = max(2, round(height * factor))
        span = 6 * step
        cols = gray.shape[1] - span
        score = sum(local[sign][:, (6-i)*step:(6-i)*step+cols]
                    for i, sign in enumerate(SEQUENCE)) / len(SEQUENCE)
        # Ignore margins where a whole sequence window cannot be inspected.
        score[:height] = -1
        score[-height:] = -1
        score[:, :height] = -1
        score[:, -height:] = -1
        _, value, _, (x,y) = cv2.minMaxLoc(score)
        if best is None or value > best[0]:
            best = (value,x,y,step,height)
    return best


def main(source_dir):
    examples = templates()
    panel = Image.new("RGB", (780, 8*110), "white")
    draw = ImageDraw.Draw(panel)
    for side in (1, 2):
        original = Image.open(source_dir / f"ts22218-side{side}.jpg")
        for rotation in range(4):
            oriented = original.rotate(90 * rotation, expand=True)
            gray = cv2.resize(np.asarray(oriented.convert("L")), None, fx=SCALE, fy=SCALE)
            best = max(rank_runs(gray, responses(gray, examples, h), h)
                       for h in (13, 19, 26, 34, 43))
            value,x,y,step,h = best
            box = tuple(round(t / SCALE) for t in (x-h,y-h,x+6*step+h,y+h))
            crop = oriented.crop(box)
            crop.thumbnail((495,104))
            top = ((side-1)*4+rotation)*110
            panel.paste(crop,(275,top))
            draw.text((8,top+15),f"Image {side}, {90*rotation} deg CCW",fill="black")
            draw.text((8,top+36),f"Rank score {value:.3f}  ROI {box}",fill="black")
            print(side,90*rotation,round(value,3),box)
    panel.save(HERE / "screening.png")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
