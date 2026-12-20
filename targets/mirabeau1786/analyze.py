#!/usr/bin/env python3
import itertools
import re
import unicodedata
from collections import Counter
from pathlib import Path

GROUPS = [
    549, 1450, 623, 506,
    71, 611, 1296, 61, 57,
    1146, 713, 884, 1017,
    878, 556, 655, 846,
    703, 991, 984, 791,
    806, 1023, 511, 723,
    482, 814, 467, 1090,
    1030, 687, 705, 1151,
    426, 934, 1059, 1002,
    99, 1231, 882, 738,
    1199, 1071,
]
TEXT_1789 = """Le Roi paroît beaucoup mieux ; l’évacuation que fournit l’ouverture des jambes a procuré diminution d’enflure & soulagement, mais affoiblissement & appétit excessif, très-dangereux. Encore une fois, cela ne sauroit être long ; préparez-vous à une grande dépêche à mon retour de Rheinsberg."""
TEXT_1900 = """Le Roi est beaucoup mieux ; l’évacuation que fournit l’ouverture des jambes a procuré diminution d’enflure et soulagement, mais affaiblissement et appétit excessif, très dangereux. Encore une fois cela ne saurait être long ; préparez-vous, mon cher maître, à une grande dépêche à mon retour de Rheinsberg."""
TOKEN_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]+(?:[’'-][A-Za-zÀ-ÖØ-öø-ÿ]+)*|&")


def tokens(text):
    return TOKEN_RE.findall(text)


def fold(word):
    decomposed = unicodedata.normalize("NFKD", word.casefold().replace("’", "'"))
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def one_part_alignments(words, codes):
    if len(words) > len(codes):
        return []
    answers = []
    for positions in itertools.combinations(range(len(codes)), len(words)):
        by_word = {}
        by_code = {}
        valid = True
        for word, pos in zip(words, positions):
            value = fold(word)
            code = codes[pos]
            if (value in by_word and by_word[value] != code) or (code in by_code and by_code[code] != value):
                valid = False
                break
            by_word[value] = code
            by_code[code] = value
        if valid:
            answers.append((positions, by_word))
    return answers


def synthetic_control(words, codes):
    distinct = list(dict.fromkeys(fold(w) for w in words))
    values = [57, 61, 71, 99] + [n for n in codes if n not in {57, 61, 71, 99}]
    table = {word: values[i] for i, word in enumerate(distinct)}
    encoded = [table[fold(w)] for w in words]
    encoded.insert(7, 1234)
    encoded.insert(19, 432)
    assert len(encoded) == len(codes)
    solutions = one_part_alignments(words, encoded)
    assert solutions, "matched control was not recovered"
    assert any(table == solution[1] for solution in solutions), "control key was not recovered"
    return len(solutions)


def report_candidate(label, text):
    words = tokens(text)
    counts = Counter(fold(w) for w in words)
    repeated = {w: n for w, n in counts.items() if n > 1}
    solutions = one_part_alignments(words, GROUPS)
    print(f"{label}: {len(words)} whitespace/lexical tokens including ampersands")
    print(f"  repeated normalized tokens: {repeated}")
    print(f"  extra cipher groups if every token is encoded: {len(GROUPS) - len(words)}")
    print(f"  strict one-part alignments with any null positions: {len(solutions)}")
    return words


def main():
    assert len(GROUPS) == len(set(GROUPS)) == 43
    print(f"cipher: {len(GROUPS)} groups, {len(set(GROUPS))} distinct, range {min(GROUPS)}-{max(GROUPS)}")
    print(f"  two-digit groups: {[(i + 1, n) for i, n in enumerate(GROUPS) if n < 100]}")
    print(f"  groups >= 100: {sum(n >= 100 for n in GROUPS)}; no values from 100 through 425")
    a = report_candidate("1789 candidate", TEXT_1789)
    report_candidate("1900 candidate", TEXT_1900)
    without_ampersands = [w for w in a if w != "&"]
    print(f"1789 candidate without ampersands: {len(without_ampersands)} tokens")
    high_groups = [n for n in GROUPS if n >= 100]
    print(f"  ciphertext groups >= 100: {len(high_groups)}")
    rows = ["cipher_position\tcode\thypothetical_value\tevidence"]
    word_iter = iter(without_ampersands)
    for pos, code in enumerate(GROUPS, 1):
        if code < 100:
            rows.append(f"{pos}\t{code}\tNULL\tunverified: two-digit-group hypothesis")
        else:
            rows.append(f"{pos}\t{code}\t{next(word_iter)}\tunverified: sequential external-plaintext alignment")
    output = Path(__file__).with_name("alignment_1789_h2.tsv")
    output.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"  wrote unverified null/alignment hypothesis: {output.name}")
    control_solutions = synthetic_control(a, GROUPS)
    print(f"matched synthetic one-part control: recovered key; {control_solutions} null placements consistent")
    print("two-part/homophonic word-code hypothesis: not falsified, but every assignment is underdetermined because no cipher group repeats")
    print("analysis complete")


if __name__ == "__main__":
    main()
