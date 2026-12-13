"""Check the September fragments and every hag in the five primary transcripts."""
from pathlib import Path
import sys

from cremona import BASE, HERE, LOT3, letters
from savoy import matches, rows

# Fragment number, visible groups, court line and phrase (can extend past fragment).
ANCHORS = [
    (10, "ho gta sa Lo vog hag xof", "08 fuessen restituydas sus tierras"),
    (16, "hag xof+s rug+s voc", "13 hasta que fuessen restituydas las dichas"),
    (21, "ho vog hag vog", "18 cada año que en restituyendo las"),
    (24, "geg nuf gad gta hag vog", "20 jamas los pagaran sino se les restituyen"),
]
SPANS = """
257v.17 1 g a l e r a s / di z i en do / que / en / la s / t i e r a s / de
257v.18 1 vuestra / magestad
257v.18 22 y / no
257v.19 1 de t e n i do s / que / no / s a b i a n / por que / en / Inglaterra / se / a z i a
257v.28 1 su s / g a l e r a s / se r i a n / restituy da s / di x e r o n / que
257v.29 1 toda v - i a / ahun / se / l es / restituy e s en / luego / t e r n i a n / de
257v.30 1 da n y o / mas / de / c i n q u e n t a / mi l / ducato s / di x e / y
258r.01 1 que / si / a z i a n / lo / que / de v i a n / yo / c r e y a / que / el / Rey_de_Inglaterra
258r.02 1 la s / restituy r i a / con / lo s / da n y o s
"""


def audit():
    raw = (BASE/"edition/r9635_f20r.md").read_text().replace(chr(96), "").splitlines()
    court = (BASE/"R9635_decifrado_f22r.txt").read_text()
    for line, groups, phrase in ANCHORS:
        assert any(s.startswith(f"**l. {line}**") and groups in s for s in raw), line
        assert phrase in court, phrase
    key = {}
    for name in ("key_codes.tsv", "r9610/court.tsv", "r9610/titles.tsv"):
        for s in (BASE/name).read_text().splitlines():
            if "\t" in s:
                code, value = s.split("\t")[:2]
                key[code] = value.split(" [")[0].replace(" ", "_")
    output = ["row\tstart\tend\tsigns\ttrial\tjoined\toutside_tables"]
    seen = []
    transcript = rows(9647)
    for span in SPANS.strip().splitlines():
        ref, start, trial = span.split(" ", 2)
        i = int(start)-1
        values = [v for v in trial.split() if v != "/"]
        signs = transcript[ref][i:i+len(values)]
        assert len(signs) == len(values), ref
        extra = []
        for pos, (sign, value) in enumerate(zip(signs, values), i+1):
            if sign == "hag":
                assert value == "restituy"
                seen.append((9647, ref, pos))
            options = letters(LOT3, sign) if sign in LOT3 else [key.get(sign)]
            if value not in options:
                extra.append(f"{pos}:{sign}={value}")
        joined = trial.replace(" ", "").replace("/", " ").replace("-", "")
        print(ref, joined, *extra)
        output.append("\t".join([ref, start, str(i+len(signs)), " ".join(signs),
                                 trial, joined, " ".join(extra) or "."]))
    assert seen == list(matches(["hag"])) and len(seen) == 3
    return "\n".join(output)+"\n"


if __name__ == "__main__":
    result = audit()
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(result)
    else:
        assert result == (HERE/"restitution.tsv").read_text()
