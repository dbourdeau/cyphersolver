"""DVP VI count model and Russian adapter adapted from ANCHAR (Craig Vander Galien, PR 2438)."""
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent

sys.path.insert(0, str(ROOT.parents[1] / "docs"))
import _validate as v
from lang import lm

ALPH = "абвгдежзиклмнопрстуфхцчшщыьэюя."
BASE = len(ALPH)
COUNTS = ROOT / "vi.u32.gz"


def build(path):
    """Hash of the input text extraction, not of the PDF. Store counts only."""
    b = path.read_bytes().replace(b"\r", b"")
    assert hashlib.sha256(b).hexdigest() == "51fcdd6471bc465b2349240881814dc255f74ad8f780cead972f998fc9c3f5fc"
    s = b.decode("utf-8").lower().replace("-\n", "").replace("\u00ad", "")
    s = s.replace("ё", "е").replace("й", "и").replace("ъ", "ь").replace("№", "нр")
    for i, word in enumerate("нуль один два три четыре пять шесть семь восемь девять".split()):
        s = s.replace(str(i), word)
    s = re.sub("[^а-я.]", "", re.sub("[.!?]+", ".", s))
    assert len(s) == 1407167
    x = np.fromiter(map(ALPH.index, s), dtype=np.int32)
    ix = ((x[:-3]*BASE + x[1:-2])*BASE + x[2:-1])*BASE + x[3:]
    b = np.bincount(ix, minlength=BASE**4).astype("<u4").tobytes()
    COUNTS.write_bytes(gzip.compress(b, mtime=0))


def model():
    freq = np.frombuffer(gzip.decompress(COUNTS.read_bytes()), dtype="<u4").reshape(-1, BASE)
    assert freq.sum() == 1407164
    logp = np.log((freq + .05)/(freq.sum(axis=1, keepdims=True) + .05*BASE))
    return lm.DenseLM(logp.ravel().astype(np.float32), 4, ALPH)


class Russian(v.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == "ru-dvp-vi"
        self.model_id = model_id
        self.m = model()

    def enc(self, value):
        return self.m.encode(value)


if __name__ == "__main__":
    if "--build" in sys.argv:
        build(Path(sys.argv[sys.argv.index("--build")+1]))
    else:
        v.Scorer = Russian
        control = "--control" in sys.argv
        result = v.validate("sirius1921", seed=1, control=control)
        print(json.dumps(result, indent=2))
        if "error" in result or (result.get("verdict") == "pass") == control:
            sys.exit(1)
