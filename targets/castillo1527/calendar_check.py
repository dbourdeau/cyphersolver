"""Test the proposed landing date with sign values from outside the date clause."""
from calendar import monthrange

from capacity_check import distance, normalize, outside_reading, pattern_at, sign_evidence
from replay import rows


# Each tuple represents one day or month. Extra spellings and joined forms
# check whether common orthographic choices change the closest calendar value.
DAYS = (
    ("uno", "un", "primero", "primer"), ("dos",), ("tres",), ("cuatro", "quatro"),
    ("cinco", "çinco", "cynco", "çinquo"), ("seis", "seys"), ("siete",),
    ("ocho",), ("nueve",), ("diez",), ("once", "onze"), ("doce", "doze"),
    ("trece", "treze"), ("catorce", "catorze", "quatorze"), ("quince", "quinze", "quienze"),
    ("dieciséis", "diez e seis"), ("diecisiete", "diez e siete"),
    ("dieciocho", "diez e ocho"), ("diecinueve", "diez e nueve"), ("veinte", "veynte"),
    ("veintiuno", "veinte e uno"), ("veintidós", "veinte e dos"),
    ("veintitrés", "veinte e tres"), ("veinticuatro", "veinte e quatro"),
    ("veinticinco", "veinte e cinco"), ("veintiséis", "veinte e seis"),
    ("veintisiete", "veinte e siete"), ("veintiocho", "veinte e ocho"),
    ("veintinueve", "veinte e nueve"), ("treinta",), ("treinta e uno", "treinta y uno"),
)
MONTHS = (
    ("enero", "henero"), ("febrero", "hebrero"), ("marzo", "março"),
    ("abril",), ("mayo", "maio"), ("junio",), ("julio", "jullio"), ("agosto",),
    ("septiembre", "setiembre"), ("octubre", "otubre"), ("noviembre", "nobiembre"),
    ("diciembre", "diziembre", "deziembre"),
)


def rank(pattern, calendar):
    scores = []
    for forms in calendar:
        edits = min(distance(pattern, normalize(form.replace(" ", ""))) for form in forms)
        scores.append((edits, forms[0]))
    return sorted(scores)


def check_whole_clause(signs, training):
    evidence = sign_evidence(signs, training)
    stream, _ = pattern_at(signs, evidence, 1, len(signs))
    clause = stream[59:73]
    print("Unspaced clause with the date and second causa withheld:", clause)
    # Keep the word order, but do not align day and month to separate spans.
    nearby = {0: [], 1: [], 2: []}
    exact_locations = set()
    for month, month_forms in enumerate(MONTHS, 1):
        for day, day_forms in enumerate(DAYS[:monthrange(1527, month)[1]], 1):
            phrases = {normalize(f"en{d}de{m}".replace(" ", ""))
                       for d in day_forms for m in month_forms}
            cost = min(distance(clause, phrase) for phrase in phrases)
            if cost in nearby:
                nearby[cost].append((day, month))
            for phrase in phrases:
                for start in range(len(stream) - len(phrase) + 1):
                    span = stream[start:start + len(phrase)]
                    if all(c == "?" or c == letter for c, letter in zip(span, phrase)):
                        exact_locations.add((start + 1, day, month))
    print("Numbered dates by edit distance (day, month):", nearby)
    print("Exact matches across the folio (start, day, month):", sorted(exact_locations))
    for d in ("fin", "fines", "principio", "mediados", "primero", "postrero"):
        best = min(distance(clause, normalize(f"en{d}de{m}")) for forms in MONTHS for m in forms)
        print(f"en {d} de [month]:", best)


def check_date_from_verso(signs, words):
    verso = [word for word in words if word["from"].startswith("179v") and word["status"] == "read"]
    word_types = sorted({normalize(word["reading"]) for word in verso})
    full_key = sign_evidence(signs, verso)
    reduced_keys = {
        form: sign_evidence(signs, [word for word in verso if normalize(word["reading"]) != form])
        for form in word_types
    }
    for label, start, end, forms in (("Day", 62, 66, DAYS), ("Month", 69, 73, MONTHS)):
        pattern, counts = pattern_at(signs, full_key, start, end)
        scores = rank(pattern, forms)
        best = [word for cost, word in scores if cost == scores[0][0]]
        print(f"{label} from verso: {pattern}", counts, "closest:", best)
        stable = 0
        for omitted, evidence in reduced_keys.items():
            masked, _ = pattern_at(signs, evidence, start, end)
            ranked = rank(masked, forms)
            closest = [word for cost, word in ranked if cost == ranked[0][0]]
            stable += closest == best
            if masked != pattern or closest != best:
                print("Without", omitted, masked, "closest:", closest)
        print(f"{label} closest set preserved in {stable}/{len(word_types)} omissions")


def main():
    signs = [s for line in rows("decipherment.tsv") for s in line["reviewed_groups"].split()]
    words = rows("word_alignment.tsv")
    outside = [w for w in words if int(w["last"]) < 60 or int(w["first"]) > 73]
    day = outside_reading(signs, outside, 62, 66)
    month = outside_reading(signs, outside, 69, 73)
    for name, pattern, calendar in (("days", day, DAYS), ("months", month, MONTHS)):
        scores = rank(pattern, calendar)
        print(f"{name} with at most two edits:", [(word, cost) for cost, word in scores if cost <= 2])
        print(f"other {name}:", sum(cost > 2 for cost, _ in scores))
    for word in ("primero", "quince", "fin", "fines"):
        print(word, distance(day, word))
    print("With the second causa (575–579) also excluded:")
    without_causa = [w for w in outside if int(w["first"]) != 575]
    double_holdout = outside_reading(signs, without_causa, 62, 66)
    print("Exact numbered days:", [word for cost, word in rank(double_holdout, DAYS) if cost == 0])

    check_whole_clause(signs, without_causa)
    check_date_from_verso(signs, words)

    print("Recto alone, withholding both the landing date and elapsed time:")
    recto = [w for w in outside if w["to"].startswith("179r") and
             (int(w["last"]) < 343 or int(w["first"]) > 350) and w["status"] == "read"]
    evidence = sign_evidence(signs, recto)
    print("Training words:", len(recto))
    for start, end in ((62, 66), (69, 73), (343, 350), (386, 402)):
        print(f"{start}-{end}:", *pattern_at(signs, evidence, start, end))


if __name__ == "__main__":
    main()
