"""Use Cyphersolver's whole-text validation with the Stomoniakov Russian sample.
Run in the Cyphersolver root. Adapted from the Rewolucja / NATISK validation."""

import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path[:0] = ["docs", "."]
import _validate as v

from lang import lm

abc = "абвгдежзиклмнопрстуфхцчшщьыюяэ"


def normalize(s):
    return re.sub(
        "[^" + abc + "]", "", s.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь")
    )


file = "targets/stomoniakov1921/ru_wiki_corpus.txt.gz"
data = (
    Path(file).read_bytes()
    if Path(file).exists()
    else subprocess.check_output(["git", "show", "HEAD:" + file])
)
model = lm.DenseLM.build(normalize(gzip.decompress(data).decode("utf8")), 4, abc)


class Russian(v.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == "ru-caw"
        self.model_id = model_id
        self.m = model

    def enc(self, value):
        return self.m.encode(normalize(value))


v.Scorer = Russian
v.MAX_TOKENS = len(v.read_pairs(Path("targets/swet1921/validation.tsv"))[1])  # keep every dispatch
result = v.validate("swet1921", seed=1, control="--control" in sys.argv)
print(json.dumps(result, ensure_ascii=False, indent=2))
if "--control" not in sys.argv and result.get("verdict") != "pass":
    sys.exit(1)
