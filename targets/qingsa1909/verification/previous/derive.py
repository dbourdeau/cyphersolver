"""Build the Sa-only key, group projections and counting evidence from frozen inputs."""

import argparse
import csv
import importlib.util
import io
import json
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
HISTORY = HERE / "verification" / "history"
UNKNOWN = "□"
MARKER = "3163"


def prior_module(name):
    spec = importlib.util.spec_from_file_location(f"frozen_{name}", HISTORY / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tsv(header, rows):
    with io.StringIO(newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
        return output.getvalue()


def companion(baseline):
    old_rows = (HISTORY / "inputs" / "sa_2199_rows.txt").read_text().splitlines()
    rows = [line.split() for line in old_rows]
    if rows[1][3] != "74485":
        raise ValueError("The original row 2 group 4 was changed")
    rows[1][3] = "54485"
    stream = "".join(group for row in rows for group in row)
    preferred = [stream[i:i + 4] for i in range(0, len(stream), 4)]
    old = baseline.groups("2199")
    ledger = (HISTORY / "inputs" / "sa_2199_clear.txt").read_text().strip()
    if (len(old), len(preferred), len(ledger), old[0], ledger[0]) != (23, 23, 23, MARKER, "洪"):
        raise ValueError("Unexpected companion lengths or designator")
    if [i for i, pair in enumerate(zip(old, preferred), 1) if pair[0] != pair[1]] != [9]:
        raise ValueError("The only numeral variant must be at companion position 9")
    if (old[8], preferred[8], ledger[8], ledger[11], old[11]) != ("4277", "4275", "章", "楊", "1046"):
        raise ValueError("The original and preferred evidence disagree with the variation record")
    corrected = ledger[:11] + "彬" + ledger[12:]
    return old, preferred, ledger, corrected


def paris_values(prior, known):
    files = prior.files()
    quote, = prior.additions(files["paris_quotation.txt"])
    positions = {}
    for line in prior.additions(files["7157/decryption.tsv"]):
        first, *rest = line.split("\t")
        if first.isdecimal():
            positions[int(first)] = rest[0]
    if len(quote) != 67 or sorted(positions) != list(range(1, 72)):
        raise ValueError("Unexpected extent in the saved Paris alignment")
    blocked = {positions[18], positions[49]}
    if blocked != {"1695", "2731"}:
        raise ValueError("The two excluded Paris disagreements have changed")
    evidence = defaultdict(dict)
    for index, char in enumerate(quote, 1):
        code = positions[index]
        if code not in blocked:
            evidence[code].setdefault(char, []).append(index)
    accepted = {}
    conflicts = {}
    for code, options in evidence.items():
        if len(options) == 1:
            (char, locations), = options.items()
            if code in known and known[code][0] != char:
                conflicts[code] = (char, known[code][0])
            else:
                accepted[code] = (char, "Paris 7157 quotation position " + ", ".join(map(str, locations)))
    if conflicts != {"1684": ("巴", "已")}:
        raise ValueError(f"Unexpected cross-source Paris conflicts {conflicts}")
    return accepted


def build_files():
    baseline, paris = prior_module("replay"), prior_module("paris")
    codes = baseline.groups("2049")
    if len(codes) != 56 or codes[0] != MARKER or codes[34] != "4275":
        raise ValueError("Unexpected target length, designator or figure at position 35")
    old, preferred, prior_clear, clear = companion(baseline)
    sa = {
        code: (char, f"2199 clear and cipher position {pos}")
        for pos, (code, char) in enumerate(zip(preferred, clear), 1)
        if pos not in {1, 9}
    }
    if len(sa) != 21:
        raise ValueError("Unexpected duplicate in the 2199 body")
    hong = {code: (char, "Hong " + ", ".join(sorted(sources)))
            for code, (char, sources) in baseline.fixed_map()[0].items()}
    combined = {**hong, **sa}
    independent = paris_values(paris, combined)
    strict = {**independent, **combined}
    if "4275" in strict or MARKER in strict:
        raise ValueError("The debated 章 value or public marker entered the strict key")
    favored = {**strict, "4275": ("章", "2199 position 9 with faint digit read as 5")}

    body = codes[1:]
    strict_chars = [strict.get(code, (UNKNOWN, ""))[0] for code in body]
    favored_chars = [favored.get(code, (UNKNOWN, ""))[0] for code in body]
    strict_count = sum(char != UNKNOWN for char in strict_chars)
    favored_count = sum(char != UNKNOWN for char in favored_chars)
    new_paris = [pos for pos, code in enumerate(codes, 1) if code in independent and code not in combined]
    if (strict_count, favored_count, new_paris) != (31, 32, [9, 12, 18, 24, 48, 51, 52]):
        raise ValueError("Reading extent differs from the reconciled position record")

    report = {
        "telegram": 2049,
        "catalogue": 7155,
        "repacked_groups": len(codes),
        "body_groups": len(body),
        "marker": {"position": 1, "code": MARKER, "reading": "洪"},
        "strict_body": {"supported": strict_count, "open": len(body) - strict_count},
        "preferred_digit_body": {"supported": favored_count, "open": len(body) - favored_count},
        "with_marker": {"strict": 1 + strict_count, "preferred_digit": 1 + favored_count},
        "additional_2049_positions_from_7157": new_paris,
        "outside_strict": {"35": "章 if 2199 r2c4 starts with 5", "40": "通", "41": "譯",
                           "10": "工", "49": "工", "25": "廿 or 念", "27": "日 if 2049 r6c2 starts with 3"},
    }
    used = {code: strict[code] for code in body if code in strict}
    target_table = [(1, MARKER, "洪", "洪", "public designator; excluded from body counts")]
    for pos, code, certain, candidate in zip(range(2, 57), body, strict_chars, favored_chars):
        reason = favored.get(code, (UNKNOWN, "open"))[1]
        target_table.append((pos, code, certain, candidate, reason))
    companion_table = []
    for pos, a, b, x, y in zip(range(1, 24), old, preferred, prior_clear, clear):
        status = {1: "public designator", 9: "ambiguous digit; 5 preferred", 12: "corrected manuscript reading"}
        companion_table.append((pos, a, b, x, y, status.get(pos, "period clear and cipher")))
    return {
        "transcription_2049_body.txt": "# Control 2049 repacked from the original wire; excludes first group 3163.\n"
            + "\n".join(" ".join(body[i:i + 11]) for i in range(0, len(body), 11)) + "\n",
        "decryption_2049.txt": "洪" + "".join(strict_chars) + "\n",
        "reading_2049.txt": " ".join("[...]" if char == UNKNOWN else char for char in strict_chars) + "\n",
        "decryption_2049_preferred_digit.txt": "洪" + "".join(favored_chars) + "\n",
        "key.tsv": tsv(("code", "char", "source"), ((code, *used[code]) for code in sorted(used))),
        "positions_2049.tsv": tsv(("position", "code", "strict", "preferred_digit", "source"), target_table),
        "2199_alignment.tsv": tsv(("position", "older_code", "preferred_code", "older_clear", "reread_clear", "status"),
                                 companion_table),
        "2199_clear.txt": clear + "\n",
        "counts.json": json.dumps(report, ensure_ascii=False, indent=2) + "\n",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the local expected files")
    args = parser.parse_args()
    for name, content in build_files().items():
        path = HERE / name
        payload = content.encode("utf-8")
        if args.write:
            path.write_bytes(payload)
        elif path.read_bytes() != payload:
            raise ValueError(f"Reproduced {name} differs from the deposited file")
    print("31/55 strict body groups; 32/55 with the preferred digit; 33/56 with the designator.")


if __name__ == "__main__":
    main()
