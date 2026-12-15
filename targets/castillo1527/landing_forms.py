"""Let an article or a shorter cape spelling move the date boundary."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import re
import sys

from calendar_check import MONTHS
from capacity_check import normalize, pattern_at, sign_evidence
from replay import rows


def masks():
    for field in ("cipher_groups", "reviewed_groups"):
        signs = " ".join(w[field] for w in rows("decipherment.tsv")).replace("?", "").split()
        assert signs[54] == signs[71] == "dark4"
        for face in ("179r", "179v"):
            train = [w for w in rows("word_alignment.tsv")
                     if w["from"].startswith(face) and w["to"].startswith(face)
                     and int(w["first"]) > 96
                     and normalize(w["reading"]) not in {"en", "de", "causa", "cabo", "honduras"}]
            mask = pattern_at(signs, sign_evidence(signs, train), 45, 73)[0]
            assert mask[10] == mask[27] == "?"
            print(field, face, mask)
            yield mask


def collect(paths):
    months = {normalize(s) for group in MONTHS for s in group}
    pattern = re.compile(r"(?=\ben\s+((?:[a-z]+\s+){1,3}?)de\s+(" + "|".join(sorted(months)) + r")\b)")
    dates = defaultdict(list)
    for path in paths:
        for page, raw in enumerate(path.read_text(encoding="utf8").split("\f"), 1):
            text = re.sub(r"(?<=\w)-\s*\n\s*(?=\w)", "", normalize(raw))
            for m in pattern.finditer(text):
                phrase = "en" + "".join(m[1].split()) + "de" + m[2]
                dates[phrase].append((path.name, page))
            for m in re.finditer(r"\b(?:a\s+cabo\s+de|(?:al?legamos|llegamos|legamos)\s+(?:a|al)\s+[a-z]+\s+de)\b", text):
                print(path.name, page, " ".join(text[m.start():m.end()+43].split()))
    return dates


def rank(mask, candidates, link):
    by_cost = defaultdict(list)
    for cape, date in candidates:
        text = cape + date
        wrong = [i for i, (letter, guess) in enumerate(zip(mask, text, strict=True), 45)
                 if letter not in ("?", guess)]
        cost = len(wrong) + int(link and text[10] != text[27])
        by_cost[cost].append((cape, date, wrong, text[10]+text[27]))
    print("link", link, [(n, len(by_cost[n])) for n in sorted(by_cost)[:3]])
    print("best", by_cost[min(by_cost)][:6])
    if len(by_cost) > 1:
        print("next", by_cost[sorted(by_cost)[1]][:4])


def missing_letter(mask, forms, dates):
    # One more plaintext letter than signs. Charge one for the omitted letter.
    best = {}
    for prefix, date in product(forms, dates):
        text = prefix + date
        if len(text) != len(mask) + 1:
            continue
        for i in range(len(text)):
            short = text[:i] + text[i+1:]
            cost = 1 + sum(c not in ("?", guess) for c, guess in zip(mask, short, strict=True))
            best[date] = min(best.get(date, (100,)), (cost, prefix, i+1, text[i]))
    print("one omitted letter", sorted((v, date) for date, v in best.items())[:4])


def main(paths):
    dates = collect(paths)
    print("date forms", len(dates), sum(map(len, dates.values())))
    for phrase in ("encincodemarco", "enquincedemarco", "enquinzedemarco", "endieziseisdemarco"):
        print(phrase, dates.get(phrase))
    places = ("honduras", "hondura", "onduras", "lashonduras")
    for mask in masks():
        for prep in ("a", "al"):
            forms = [prep + noun + "de" + place for noun, place in product(("cabo", "cauo"), places)]
            candidates = [(form, date) for form, date in product(forms, dates)
                          if len(form + date) == len(mask)]
            print(prep, len(candidates))
            for link in (False, True):
                rank(mask, candidates, link)
            missing_letter(mask, forms, dates)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Supply Somoza layout files 01.txt through 17.txt")
    main([Path(p) for p in sys.argv[1:]])
