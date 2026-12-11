"""Replay the marked reading and check the literal files and validation pairs.

    python targets/<folder>/replay.py --check
    python docs/_replay.py <folder> --check
"""

import argparse
import json
from collections import defaultdict
from itertools import groupby
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "replay_config.json").read_text(encoding="utf-8"))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "keys/README.md", "transcription": "transcription_<id>.txt",
           "reading": "reading_<id>.md"}
MARTE_RESETS = {38: {3: 0, 9: 3, 10: 1}, 39: {0: 1, 3: 3}}


def symbol_rows(ident, key_name, continuous=False):
    """Yield the source line and lists of (replay token, key value) per printed group."""
    key = json.loads((HERE / "keys" / f"{key_name}.json").read_text(encoding="utf-8"))
    rows = (HERE / f"transcription_{ident}.txt").read_text(encoding="utf-8").splitlines()
    page = row = phase = 0
    for line in rows:
        if line.startswith("# PDF p. "):
            page, row = int(line.split()[-1]), 0
        groups = []
        for group in line.split() if not line.startswith("#") else ():
            if key_name == "marte":
                if ident == "5661" and not continuous and not groups:
                    phase = MARTE_RESETS.get(page, {}).get(row, phase)
                sign = group.replace("-", "")
                offsets, alphabet = key["offsets"], key["alphabet"]
                value = (alphabet[(int(sign) - key["base"] - offsets[phase]) % len(alphabet)]
                         if sign.isdecimal() else None)
                groups.append([(f"marte/{phase + 1}/{sign}", value)])
                phase = (phase + 1) % len(offsets)
            elif ident in CONFIG["numeric"]:
                groups.append([(f"{key_name}/{group}", key.get(group))])
            else:
                groups.append([(f"{key_name}/{letter}", key.get(letter)) for letter in group])
        yield line, groups
        if groups:
            row += 1
        elif not line and ident == "5761":
            phase = 0


def sign_runs():
    for ident, key_name in CONFIG["keys"].items():
        runs = defaultdict(list)
        page = None
        for line, groups in symbol_rows(ident, key_name):
            if line.startswith("# PDF p. "):
                page = line.split()[-1]
            label = f"{ident}.{page}" if ident == "5782" else ident
            for group in groups:
                runs[label].extend(group)
        for label, pairs in runs.items():
            yield label, pairs


def segments():
    """For 5782, keep the literal extent of each separate excerpt and gap."""
    spans = {}
    for ident in CONFIG["keys"]:
        text = (HERE / f"reading_{ident}.md").read_text(encoding="utf-8")
        if ident == "5782":
            for page, paragraph in re.findall(r"^F\. (\d+)\. (.+)$", text, re.MULTILINE):
                spans[f"{ident}.{page}"] = " ".join(re.findall(r"⟦([^⟦⟧]*)⟧", paragraph))
        else:
            spans[ident] = " ".join(re.findall(r"⟦([^⟦⟧]*)⟧", text))
    for label, pairs in sign_runs():
        widths = CONFIG.get("excerpt_widths", {}).get(label)
        if widths is None:
            yield label, pairs, spans[label]
            continue
        parts = [p.strip() for p in re.split(r"(\[\.\.\.\])", spans[label]) if p.strip()]
        if len(parts) != len(widths) or sum(widths) != len(pairs):
            raise ValueError(f"{label}: excerpt widths differ from reading or transcription")
        start = 0
        for i, (part, width) in enumerate(zip(parts, widths), 1):
            end = start + width
            if width and part == "[...]":
                # The checker uses a separate hole for each uninterrupted run
                # of mapped or unmapped signs. These are alignment marks only.
                for j, (_, run) in enumerate(groupby(pairs[start:end], lambda p: p[1] is None), 1):
                    yield f"{label}.{i}.{j}", list(run), part
            elif width:
                yield f"{label}.{i}", pairs[start:end], part
            elif part != "[...]":
                raise ValueError(f"{label}: excerpt has no corresponding cipher signs: {part}")
            start = end


def mechanical():
    for label, pairs, _ in segments():
        yield label, [pairs]


def reading():
    return {label: text for label, _, text in segments()}


def replay(ident, key_name, continuous=False):
    rows = [" ".join("".join(value or "?" for _, value in group) for group in groups)
            if groups else line for line, groups in symbol_rows(ident, key_name, continuous)]
    return "\n".join(rows) + "\n"


def validation():
    header = ("# model: es-modern\n"
              "# source: transcription_<id>.txt and keys/README.md\n"
              "# note: one token and literal key value per sign. Marte tokens include phase.\n")
    rows = [f"{token}\t{value or '?'}\n" for _, run in sign_runs() for token, value in run]
    return header + "".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the recorded files")
    args = parser.parse_args()
    outputs = {f"decryption_{i}.txt": replay(i, k) for i, k in CONFIG["keys"].items()}
    for suffix, ident, key, continuous in CONFIG.get("additional_replays", []):
        outputs[f"decryption_{ident}_{suffix}.txt"] = replay(ident, key, continuous)
    outputs["validation.tsv"] = validation()
    if {label for label, _ in mechanical()} != reading().keys():
        raise SystemExit("Cipher and reading labels differ")
    for name, result in outputs.items():
        path = HERE / name
        if args.check:
            if path.read_text(encoding="utf-8") != result:
                raise SystemExit(f"Replay differs from {name}")
        else:
            path.write_text(result, encoding="utf-8", newline="\n")
    print(f"{len(outputs) - 1} literal replays and validation.tsv "
          f"{'match' if args.check else 'written'}.")


if __name__ == "__main__":
    main()
