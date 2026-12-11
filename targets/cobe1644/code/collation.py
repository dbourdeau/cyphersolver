"""Check the edition against the two archival witnesses. Python standard library."""
import collections
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def table(path):
    with (ROOT / path).open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def witness_lines():
    lines = {(r["image"], r["line"]): r["text"]
             for file in ("fair", "draft") for r in table(f"witnesses/{file}.tsv")}
    for r in table("witnesses/corrections.tsv"):
        ref = (r["image"], r["line"])
        if lines[ref].count(r["frozen"]) != 1:
            raise ValueError(f"Ambiguous witness correction at {ref}")
        lines[ref] = lines[ref].replace(r["frozen"], r["revised"])
    return lines


def fair_tokens():
    """One-based tokens, joining words divided at physical line endings."""
    tokens = [None]
    for (page, line), text in witness_lines().items():
        if page not in {"003", "004", "009"}:
            continue
        text = re.sub(r"\{del:[^}]*\}", "", text)
        for word in text.split():
            word = word.strip(".,;:()/")
            if not word:
                continue
            if tokens[-1] and tokens[-1][0].endswith("-"):
                stem, ref = tokens.pop()
                tokens.append((stem[:-1] + word, f"{ref}–{line}"))
            else:
                tokens.append((word, f"{page}.{line}"))
    return tokens


def require(condition, message):
    if not condition:
        raise ValueError(message)


def slots(words):
    """Walk the edition's word plan without counting its clear-text islands."""
    index = code = 0
    for line in (ROOT / "word_plan.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        loc, text = line.split(" ", 1)
        for item in re.findall(r"\{[^}]*\}|\[[^\]]*\]|\S+", text):
            if item.startswith(("{", "=")):
                continue
            if item.startswith("["):
                code += 1
                yield f"C{code}", loc, item[1:-1]
            else:
                word = words[index]
                index += 1
                require(loc == word["line"] and word["word"].startswith(item.rstrip("=")), loc)
                yield f"W{index}", loc, word["word"]
    require(index == len(words), "unmatched blind words")


def diplomatic_text():
    text = ["HStAD E 8 A Nr. 212/2. Reviewed diplomatic transcription.",
            "Each row is one physical line. See WITNESSES.md for editorial signs.", ""]
    lines = witness_lines()
    for title, pages in (("Fair copy", ("003", "004", "009")), ("Draft", ("005", "006", "007", "008"))):
        for p in pages:
            text.append(f"{title}, image {p}")
            text.extend(f"{p}.{n:>2}  {line}" for (page, n), line in lines.items() if page == p)
            text.append("")
    return "\n".join(text).rstrip() + "\n"


def source_quote(ref, tokens):
    if ref.startswith("@"):
        return "∅", tokens[int(ref[1:])][1]
    pieces, lines = [], []
    for part in ref.split("+"):
        span = [int(x) for x in part.split(":")]
        require(0 < span[0] <= span[-1] < len(tokens), f"bad fair-copy span {ref}")
        group = tokens[span[0]:span[-1] + 1]
        pieces.append(" ".join(word for word, _ in group))
        lines.extend(line for _, line in group)
    return " … ".join(pieces), ", ".join(dict.fromkeys(lines))


def credited(row):
    return (row["verdict"] in {"exact", "spelling variant"}
            and row["qualification"] != "uncertain; withheld")


def scores(rows):
    forms = [r for r in rows if credited(r)]
    return {
        "slots": len(rows),
        "literal": sum(r["qualification"] == "literal" for r in forms),
        "spelling_digit_or_division": sum(r["verdict"] == "spelling variant" for r in forms),
        "confirmed_word_form": len(forms),
        "confirmed_without_postcollation_reread": sum(r["reread_needed_for_credit"] == "no" for r in forms),
        "different_grammatical_form": sum(r["qualification"] == "grammatical form" for r in rows),
        "different_word": sum(r["qualification"] == "different word" for r in rows),
        "uncertain_withheld": sum(r["qualification"] == "uncertain; withheld" for r in rows),
        "editorial_completions_confirmed": sum(r["qualification"] == "supplied letters confirmed" for r in rows),
    }


def null_report(words, by_slot, key):
    header = ("sign", "total_occurrences", "inside_occurrences", "between_occurrences",
              "inside_distinct_slots", "literal_slots", "other_confirmed_slots", "remaining_slots")
    lines = ["\t".join(header)]
    for r in key:
        if r["value"] != "(null)":
            continue
        sign = r["sign"]
        containing = [(f"W{w['n']}", w["signs"].split().count(sign)) for w in words
                      if sign in w["signs"].split()]
        inside = sum(count for _, count in containing)
        literal, other, remaining = [], [], []
        for slot, _ in containing:
            row = by_slot[slot]
            if row["qualification"] == "literal":
                literal.append(slot)
            elif credited(row):
                other.append(slot)
            else:
                remaining.append(slot)
        lines.append("\t".join(map(str, (sign, r["count"], inside, int(r["count"]) - inside,
                                         len(containing), " ".join(literal) or "—", " ".join(other) or "—",
                                         " ".join(remaining) or "—"))))
    return "\n".join(lines) + "\n"


def verify(write=False, scans=None):
    for entry in (ROOT / "witnesses/freeze.sha256").read_text().splitlines():
        digest, name = entry.split()
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
    if scans is not None:
        for r in table("witnesses/sources.tsv"):
            require(hashlib.sha256((scans / r["local_path"]).read_bytes()).hexdigest() == r["sha256"],
                    r["local_path"])
    words, key = table("words.tsv"), table("key.tsv")
    codes = {r["code"]: r for r in table("codes.tsv")}
    original = ["code\tslots\tstatus\tmeaning\tbasis"]
    for code, r in codes.items():
        original.append("\t".join((code, r["slots"], r["blind_grade"],
                                   "" if r["blind_proposal"] == "open" else r["blind_proposal"],
                                   r["blind_basis"])))
    digest = hashlib.sha256(("\n".join(original) + "\n").encode()).hexdigest()
    require(digest == "19384741c987bdbbc875aa70a96fb1b8f4de33163977b76fcf8990282ed1b50c",
            "v1.0 code proposals, grades or order changed")
    rows = table("witnesses/collation.tsv")
    require([(r["slot"], r["cipher_line"], r["sign_or_word"]) for r in rows] == list(slots(words)),
            "collation slot identity or order")
    tokens = fair_tokens()
    for r in rows:
        require(source_quote(r["fair_token_ids"], tokens) == (r["clear_copy"], r["fair_lines"]),
                f"fair-copy text or locus: {r['slot']}")
        is_code = r["slot"].startswith("C")
        blind = codes[r["sign_or_word"]]["blind_proposal"] if is_code else r["sign_or_word"]
        require(r["blind_reading"] == blind, f"blind reading: {r['slot']}")
        if r["qualification"] == "literal":
            require(blind.lower() == r["clear_copy"].rstrip("?").lower(), r["slot"])
        if is_code:
            require((blind == "open") == (r["verdict"] == "we left a hole"), r["slot"])
    by_slot = {r["slot"]: r for r in rows}
    score = {"all_letter_slots": scores([by_slot[f"W{w['n']}"] for w in words])}
    for cohort in ("internal_count", "outside_supported_nulls"):
        score[cohort] = scores([by_slot[f"W{w['n']}"] for w in words if w[cohort] == "yes"])
    code_rows = [r for r in rows if r["slot"].startswith("C")]
    score["code_slots_by_pre_collation_proposal"] = dict(collections.Counter(r["qualification"] for r in code_rows))
    alphabet = {r["sign"]: "" if r["value"] == "(null)" else r["value"] for r in key}
    for r in table("witnesses/gloss_033.tsv"):
        got = "".join(alphabet[s] for s in r["visible_signs"].split())
        require(got == r["key_output"] == r["gloss"].lower(), r["location"])
    for name, data in (("transcription.txt", diplomatic_text()),
                       ("accuracy.json", json.dumps(score, indent=2) + "\n"),
                       ("nulls.tsv", null_report(words, by_slot, key))):
        path = ROOT / "witnesses" / name
        if write:
            path.write_text(data, encoding="utf8")
        else:
            require(path.read_text(encoding="utf8") == data, f"stale {name}")
    print("Clear-copy word forms: " + ", ".join(
        f"{score[k]['confirmed_word_form']}/{score[k]['slots']}" for k in ("internal_count", "outside_supported_nulls")
    ) + f"; {len(rows)} collated slots; image 033 gloss samples agree.")
    return score


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scans", type=Path, help="also check local image files under this directory")
    args = parser.parse_args()
    verify(args.write, args.scans)
