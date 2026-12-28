#!/usr/bin/env python3
"""Whole-text statistical validation for rak1921no98 via docs/_validate.py using the
Stomoniakov Russian Wikipedia 4-gram model (ru-caw). Copied from fatma1921/ru_validate.py.

Run from the Cyphersolver repository root:
    python3 targets/rak1921no98/ru_validate.py [--write] [--control] [--corpus PATH]
"""
import gzip
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "docs"), str(ROOT)]
import _validate as v  # noqa: E402
from lang import lm  # noqa: E402

ABC = "абвгдежзиклмнопрстуфхцчшщьыюяэ"


def normalize(s: str) -> str:
    return re.sub(
        "[^" + ABC + "]",
        "",
        s.lower().replace("ё", "е").replace("й", "и").replace("ъ", "ь"),
    )


def load_corpus_bytes(argv: list[str]) -> bytes:
    if "--corpus" in argv:
        return Path(argv[argv.index("--corpus") + 1]).read_bytes()
    rel = "targets/stomoniakov1921/ru_wiki_corpus.txt.gz"
    local = ROOT / rel
    if local.exists():
        return local.read_bytes()
    return subprocess.check_output(["git", "show", "HEAD:" + rel], cwd=str(ROOT))


def main(argv: list[str]) -> int:
    data = load_corpus_bytes(argv)
    model = lm.DenseLM.build(normalize(gzip.decompress(data).decode("utf-8")), 4, ABC)

    class Russian(v.Scorer):
        def __init__(self, model_id, norm=None):
            assert model_id == "ru-caw"
            self.model_id = model_id
            self.m = model

        def enc(self, value):
            return self.m.encode(normalize(value))

    v.Scorer = Russian
    control = "--control" in argv
    res = v.validate("rak1921no98", seed=1, control=control)
    if control and "error" not in res:
        res["file"] += " (negative control: fake reading fitted to shuffled ciphertext)"
    v.show("rak1921no98", res)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if "error" in res:
        return 2
    if "--write" in argv and not control:
        v.record("rak1921no98", res)
        print("  recorded in targets/rak1921no98/profile.json")
    if control:
        return 0 if res.get("verdict") != "pass" else 1
    return 0 if res.get("verdict") == "pass" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
