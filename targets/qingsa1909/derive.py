"""Build the Sa-only key, group projections and counting evidence from frozen inputs."""

import argparse
import csv
import importlib.util
import io
import json
import re
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
HISTORY = HERE / "verification" / "history-frozen"
CORRECTION = HERE / "verification" / "correction"
EXTENSION = HERE / "verification" / "extension"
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


def corrected_groups(wire):
    stream = "".join((CORRECTION / f"sa_{wire}_rows.txt").read_text(encoding="utf-8").split())
    if len(stream) % 4 or not re.fullmatch(r"[0-9]+", stream):
        raise ValueError(f"Invalid corrected digit stream for {wire}")
    return [stream[i:i + 4] for i in range(0, len(stream), 4)]


def group_changes(older, corrected):
    if len(older) != len(corrected):
        raise ValueError("The revision changed the number of groups")
    return {pos: (a, b) for pos, (a, b) in enumerate(zip(older, corrected), 1) if a != b}


def companion(baseline):
    preferred = corrected_groups("2199")
    old = baseline.groups("2199")
    ledger = (HISTORY / "inputs" / "sa_2199_clear.txt").read_text().strip()
    if (len(old), len(preferred), len(ledger), old[0], ledger[0]) != (23, 23, 23, MARKER, "洪"):
        raise ValueError("Unexpected companion lengths or designator")
    if group_changes(old, preferred) != {7: ("1684", "1682"), 9: ("4277", "4275")}:
        raise ValueError("Unexpected changes to the repacked 2199 groups")
    if (ledger[6], ledger[8], preferred[10], ledger[10], ledger[11], old[11]) != (
        "已", "章", "4403", "申", "楊", "1046"
    ):
        raise ValueError("The original and preferred evidence disagree with the variation record")
    corrected = ledger[:11] + "彬" + ledger[12:]
    return old, preferred, ledger, corrected


def paris_values(prior, known):
    excerpt = json.loads((CORRECTION / "pr1873_paris_extract.json").read_text(encoding="utf-8"))
    files = {item["filename"].removeprefix("targets/qing1909wires/"): item for item in excerpt}
    if set(files) != {"paris_quotation.txt", "7157/decryption.tsv"}:
        raise ValueError("The Paris source excerpt must contain only the two used witnesses")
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
    if conflicts:
        raise ValueError(f"Unexpected cross-source Paris conflicts {conflicts}")
    return accepted


def build_files():
    baseline, paris = prior_module("replay"), prior_module("paris")
    codes = corrected_groups("2049")
    if len(codes) != 56 or codes[0] != MARKER or codes[34] != "4275":
        raise ValueError("Unexpected target length, designator or figure at position 35")
    if group_changes(baseline.groups("2049"), codes) != {44: ("0205", "0305")}:
        raise ValueError("Only position 44 should change in the corrected 2049 stream")
    old, preferred, prior_clear, clear = companion(baseline)
    sa = {
        code: (char, f"2199 clear and cipher position {pos}")
        for pos, (code, char) in enumerate(zip(preferred, clear), 1)
        if pos not in {1, 9, 11}
    }
    if len(sa) != 20:
        raise ValueError("Unexpected duplicate in the 2199 body")
    hong = {code: (char, "Hong " + ", ".join(sorted(sources)))
            for code, (char, sources) in baseline.fixed_map()[0].items()}
    combined = {**hong, **sa}
    independent = paris_values(paris, combined)
    strict = {**independent, **combined}
    if strict.keys() & {"4275", "4403", MARKER}:
        raise ValueError("A digit-sensitive value or the public marker entered the lower-bound key")
    if strict.get("1682", ("", ""))[0] != "已" or independent.get("1684", ("", ""))[0] != "巴":
        raise ValueError("Unexpected result from resolving the former 1684 collision")
    conditional = {**strict, "4403": ("申", "2199 position 11 if r3c1 reads 44031")}
    zhang = ("章", "2199 position 9 if r2c4 reads 54485")
    conditional_zhang = {**strict, "4275": zhang}
    favored = {**conditional, "4275": zhang}

    with (EXTENSION / "assignments.tsv").open(encoding="utf-8", newline="") as source:
        additions = list(csv.DictReader(source, delimiter="\t"))
    if [(int(row["position"]), row["code"], row["char"], row["scope"]) for row in additions] != [
        (30, "2420", "派", "cross-message"), (46, "7171", "除", "local-docket"),
        (47, "6981", "電", "cross-message")
    ] or any(codes[int(row["position"]) - 1] != row["code"] or row["code"] in strict
             for row in additions):
        raise ValueError("The extension must add exactly the three recorded open groups")
    cross = {**strict, **{row["code"]: (row["char"], row["source"])
                          for row in additions if row["scope"] == "cross-message"}}
    local = {**cross, **{row["code"]: (row["char"], row["source"])
                         for row in additions if row["scope"] == "local-docket"}}

    body = codes[1:]
    strict_chars = [strict.get(code, (UNKNOWN, ""))[0] for code in body]
    conditional_chars = [conditional.get(code, (UNKNOWN, ""))[0] for code in body]
    zhang_chars = [conditional_zhang.get(code, (UNKNOWN, ""))[0] for code in body]
    favored_chars = [favored.get(code, (UNKNOWN, ""))[0] for code in body]
    cross_chars = [cross.get(code, (UNKNOWN, ""))[0] for code in body]
    local_chars = [local.get(code, (UNKNOWN, ""))[0] for code in body]
    strict_count = sum(char != UNKNOWN for char in strict_chars)
    conditional_count = sum(char != UNKNOWN for char in conditional_chars)
    zhang_count = sum(char != UNKNOWN for char in zhang_chars)
    favored_count = sum(char != UNKNOWN for char in favored_chars)
    cross_count = sum(char != UNKNOWN for char in cross_chars)
    local_count = sum(char != UNKNOWN for char in local_chars)
    new_paris = [pos for pos, code in enumerate(codes, 1) if code in independent and code not in combined]
    if (strict_count, conditional_count, zhang_count, favored_count, new_paris) != (
        30, 31, 31, 32, [9, 12, 18, 24, 48, 51, 52]
    ):
        raise ValueError("Reading extent differs from the reconciled position record")
    if (cross_count, local_count) != (32, 33):
        raise ValueError("The new cross-message and local branches differ from the documented extent")

    report = {
        "telegram": 2049,
        "catalogue": 7155,
        "repacked_groups": len(codes),
        "body_groups": len(body),
        "marker": {"position": 1, "code": MARKER, "reading": "洪"},
        "lower_bound_body": {"supported": strict_count, "open": len(body) - strict_count,
                             "distinct_codes": len(set(body)),
                             "distinct_open_codes": len(set(body) - strict.keys())},
        "conditional_shen_body": {"supported": conditional_count, "open": len(body) - conditional_count},
        "conditional_zhang_only_body": {"supported": zhang_count, "open": len(body) - zhang_count},
        "preferred_digits_body": {"supported": favored_count, "open": len(body) - favored_count},
        "cross_message_body": {"supported": cross_count, "open": len(body) - cross_count,
                               "distinct_codes": len(set(body)),
                               "distinct_open_codes": len(set(body) - cross.keys())},
        "cross_message_plus_local_docket_body": {"supported": local_count, "open": len(body) - local_count},
        "with_marker": {"lower_bound": 1 + strict_count, "conditional_shen": 1 + conditional_count,
                        "conditional_zhang_only": 1 + zhang_count, "preferred_digits": 1 + favored_count,
                        "cross_message": 1 + cross_count, "cross_message_plus_local_docket": 1 + local_count},
        "cross_message_positions": [30, 47],
        "local_docket_position": 46,
        "additional_2049_positions_from_7157": new_paris,
        "outside_lower_bound": {"35": "章 if 2199 r2c4 starts with 5", "37": "申 if 2199 r3c1 reads 44031",
                                "40": "通", "41": "譯", "10": "工", "49": "工", "25": "廿 or 念",
                                "27": "日 if 2049 r6c2 starts with 3"},
    }
    used = {code: cross[code] for code in body if code in cross}
    target_table = [(1, MARKER, "洪", "洪", "洪", "洪", "洪", "洪", "public designator, excluded from body counts")]
    for pos, code in enumerate(body, 2):
        i = pos - 2
        reason = local.get(code, favored.get(code, (UNKNOWN, "open")))[1]
        target_table.append((pos, code, strict_chars[i], conditional_chars[i], zhang_chars[i], favored_chars[i],
                             cross_chars[i], local_chars[i], reason))
    companion_table = []
    for pos, a, b, x, y in zip(range(1, 24), old, preferred, prior_clear, clear):
        status = {1: "public designator", 7: "r2c2 68244 preferred, independent 7150 match",
                  9: "r2c4 54485 preferred, 74485 remains possible",
                  11: "r3c1 44031 working reading, 44051 remains possible",
                  12: "corrected manuscript reading"}
        companion_table.append((pos, a, b, x, y, status.get(pos, "period clear and cipher")))
    return {
        "transcription_2049_body.txt": "# Control 2049 repacked from the corrected wire. Excludes first group 3163.\n"
            + "\n".join(" ".join(body[i:i + 11]) for i in range(0, len(body), 11)) + "\n",
        "decryption_2049.txt": "".join(cross_chars) + "\n",
        "reading_2049.txt": " ".join("[...]" if char == UNKNOWN else char for char in cross_chars) + "\n",
        "decryption_2049_baseline.txt": "".join(strict_chars) + "\n",
        "decryption_2049_local_docket.txt": "".join(local_chars) + "\n",
        "decryption_2049_conditional_shen.txt": "".join(conditional_chars) + "\n",
        "decryption_2049_conditional_zhang.txt": "".join(zhang_chars) + "\n",
        "decryption_2049_preferred_digit.txt": "".join(favored_chars) + "\n",
        "key.tsv": tsv(("code", "char", "source"), ((code, *used[code]) for code in sorted(used))),
        "positions_2049.tsv": tsv(("position", "code", "lower_bound", "conditional_shen", "conditional_zhang",
                                   "preferred_digits",
                                   "cross_message", "cross_message_plus_local_docket", "source"),
                                  target_table),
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
    print("30/55 baseline, 32/55 with two cross-message values, 33/55 with the local docket proposal.")
    print("Separate baseline digit branches: 31/55 with either name value, 32/55 with both.")


if __name__ == "__main__":
    main()
