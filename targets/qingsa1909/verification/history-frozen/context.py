"""Reproduce the source-anchored name and ministry checks."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("baseline", HERE / "replay.py")
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)


def main():
    code = baseline.groups("2049")
    donor = baseline.groups("2199")
    period = (baseline.INPUT / "sa_2199_clear.txt").read_text(encoding="utf-8").strip()
    assert period[8] == "章" and period[11] == "楊"
    assert (donor[8], donor[11]) == ("4277", "1046")
    donor[8] = "4275"
    period = period[:11] + "彬" + period[12:]
    strict = {code: char for code, (char, _) in baseline.fixed_map()[0].items()}
    key = {**strict, **dict(zip(donor, period))}
    projected = baseline.render(key, code)
    roster = "二等參贊章祖申三等通譯彬熙"
    matches = []
    for start in range(len(code) - len(roster) + 1):
        excerpt = projected[start:start + len(roster)]
        exact = sum(actual == expected for actual, expected in zip(excerpt, roster))
        contradict = sum(actual not in {"□", expected} for actual, expected in zip(excerpt, roster))
        matches.append((exact, contradict, start + 1, excerpt))
    exact, contradict, pos, excerpt = max(matches, key=lambda x: (x[0], -x[1]))
    ri = sorted(matches, key=lambda x: (x[0], -x[1]), reverse=True)[1]
    assert (exact, contradict, pos) == (11, 0, 31)
    print("Roster check:", f"start={pos}, {exact}/13 exact, 2 open, {contradict} conflicts.")
    print("  model:", excerpt)
    print("  roster-normalized reference:", roster)
    print("  next best window:", ri[2], f"{ri[0]}/13 exact")
    for i, char in enumerate(roster, pos - 1):
        if code[i] not in key:
            print("  inferred from roster:", i + 1, code[i], char)

    training = code[47:51]
    withheld = code[8:12]
    ministry = "農工商部"
    assert baseline.render(key, training) == "□□商□"
    proposed = dict(zip(training, ministry))
    matches = [
        i + 1 for i in range(len(code) - len(training) + 1) if code[i:i + len(training)] == training
    ]
    assert withheld == training
    print("Ministry check (same-wire repeat):", " ".join(training), "at", matches)
    print("  proposed values:", ", ".join(f"{c}={char}" for c, char in proposed.items() if c not in key))
    print("  raw maintained projection:", projected)
    print(f"  projected positions: {sum(c in key for c in code)}/{len(code)}")


if __name__ == "__main__":
    main()
