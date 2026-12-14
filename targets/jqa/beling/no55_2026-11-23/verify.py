"""Repeat both original checks without editing the archived results."""
import csv
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE.parents[2] / "morris1813/beling/key/codebook_M97_13_transcription.csv"

def main():
    for line in (HERE / "SHA256_before_run.txt").read_text().splitlines():
        if len(line.split()) == 2:
            digest, name = line.split()
            assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp) / "no55"
        shutil.copytree(HERE, work)
        result = subprocess.check_output([sys.executable, "-I", work / "scripts" / "run_test.py", KEY])
        assert result == (HERE / "TEST_RESULT.txt").read_bytes()
        for path in sorted(HERE.glob("TEST_DETAIL_*.tsv")):
            assert (work / path.name).read_bytes() == path.read_bytes(), path.name
        out = subprocess.check_output([sys.executable, "-I", work / "decode_gap.py", KEY])
        assert out == (HERE / "GAP_DECODE.txt").read_bytes()
    with KEY.open(encoding="utf-8") as source:
        words = {row["code_number"]: row["reading"] for row in csv.DictReader(source)}
    for code, value in {"229":"pu","520":"ed","792":"by","198":"hos","1148":"po",
                        "854":"do","1497":"rs","1229":"govern","637":"ment",
                        "945":"rule"}.items():
        assert words[code] == value, (code, value, words[code])
    print(result.decode(), end="")
    print("Seven original input hashes, four detailed alignments, all readers' alternatives and ten key entries checked.")

if __name__ == "__main__":
    main()
