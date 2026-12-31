"""Whole-text Russian character 4-gram validation via docs/_validate.py.
Run from the Cyphersolver repository root:
  python3 targets/sobol1921/ru_validate.py
  python3 targets/sobol1921/ru_validate.py --control
"""

import gzip
import json
import os
import re
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("GIT_NO_LAZY_FETCH", "1")

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path[:0] = [str(REPO / "docs"), str(REPO)]

import _validate as v  # noqa: E402
from lang import lm  # noqa: E402

ABC = "абвгдежзиклмнопрстуфхцчшщьыюяэ"


def normalize(s):
    return re.sub(
        "[^" + ABC + "]",
        "",
        s.lower().replace("ё", "е").replace("і", "и").replace("й", "и").replace("ъ", "ь"),
    )


corpus_rel = "targets/" + "stomoniakov1921/ru_wiki_corpus.txt.gz"
corpus_path = REPO / corpus_rel
raw = (
    corpus_path.read_bytes()
    if corpus_path.exists()
    else subprocess.check_output(["git", "-C", str(REPO), "show", "HEAD:" + corpus_rel])
)
MODEL = lm.DenseLM.build(normalize(gzip.decompress(raw).decode("utf-8")), 4, ABC)


class Russian(v.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == "ru-caw"
        self.model_id = model_id
        self.m = MODEL

    def enc(self, value):
        return self.m.encode(normalize(value))


v.Scorer = Russian
v.MAX_TOKENS = len(v.read_pairs(HERE / "validation.tsv")[1])
is_ctrl = "--control" in sys.argv
result = v.validate(HERE.name, pairs=HERE / "validation.tsv", seed=1, control=is_ctrl)
print(json.dumps(result, ensure_ascii=False, indent=2))
if not is_ctrl and result.get("verdict") != "pass":
    sys.exit(1)
if is_ctrl and result.get("verdict") == "pass":
    sys.exit(1)
