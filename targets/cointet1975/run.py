"""Run from the target directory."""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path.cwd().parents[1]))
from lang import lm

model = lm.load("en-modern", order=4, spaces=False)
grid = "".join("".join(line.split()[1:]) for line in Path("grid.txt").read_text().splitlines())
assert model.alpha == "abcdefghijklmnopqrstuvwxyz" and len(grid) == 169
print(model.meta, lm.best_language(grid.lower(), candidates=["en-modern"]), flush=True)
with tempfile.TemporaryDirectory() as tmp:
    exe = tmp + "/grille"
    subprocess.run(["g++", "-std=c++17", "-O3", "grille.cpp", "-o", exe], check=True)
    subprocess.run([exe], input=model.lp.astype("float32").tobytes()+grid.encode(), check=True)
