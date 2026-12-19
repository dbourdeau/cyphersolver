"""Descriptive grayscale check, requires Pillow and the original frame 0056."""
from hashlib import sha256
from pathlib import Path
from statistics import median
import sys

from PIL import Image

path = Path(sys.argv[1])
if sha256(path.read_bytes()).hexdigest() != 'b0e66c83d35474766226bc2bd2b3715b7a73b29eb20acb6b9a8a2aaa9d72d550':
    raise ValueError('Expected NARA vol. 196 frame 0056')
im = Image.open(path).convert('L')
for label, x in [('last R', 4841), ('faint sign', 5045), ('Z', 5160)]:
    box = (x, 1195, x + 100, 1260)
    values = im.crop(box).tobytes()
    bg = median(values)
    print(label, box, bg, [sum(v < bg - step for v in values) for step in [40, 60, 80]])
