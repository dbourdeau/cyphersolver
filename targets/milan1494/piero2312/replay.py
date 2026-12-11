"""Apply the previously deposited Milan key. Run python3 replay.py [path/to/key.json]."""
import csv
import json
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent
default_key = folder.parent / "aaymeloglu" / "key.json"  # targets/milan1494/aaymeloglu/key.json
key_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_key
existing_key = json.loads(key_path.read_text())["signs"]

def decode(token):
    uncertain = token.startswith("~")
    token = token.removeprefix("~")
    if token.startswith("?"):
        return "?"
    if token.startswith("null:"):
        text = "·"
    elif token == "T-h":
        text = "h"  # T-shaped homophone in the h column of MAP LXXII 183
    else:
        sign, _, selection = token.partition(":")
        options = existing_key[sign]["values"]
        if selection:
            if selection not in options:
                raise ValueError(f"{selection!r} outside {sign!r} options {options}")
            text = selection
        elif len(options) == 1:
            text = options[0]
        else:
            raise ValueError(f"{sign} needs a choice from {options}")
    return "[" + text + "]" if uncertain else text

with (folder / "transcription.tsv").open() as stream:
    for row in csv.DictReader(stream, delimiter="\t"):
        labels = row["signs"].split()
        print(row["group"], len(labels), "".join(decode(token) for token in labels), sep="\t")
