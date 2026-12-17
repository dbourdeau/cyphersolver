"""Replay Maury's telegrams to Taylor of 19 and 22 November 1864 with COMPLETEVICTORY.

Run: python3 check.py   (from any directory; files are found next to this script)

Rule: Vigenere, A=0, plain = cipher - key; the key runs on continuously over the cipher letters of a
telegram, starting at C; clear words do not use the key. Places where the key stream and the letters on the
sheet part company are listed in EVENTS and printed; nothing else is adjusted.
"""
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KEY = "COMPLETEVICTORY"
GROUP = re.compile(r"<([A-Z?\n]+)>")

# (group index, letters into the group, event)
#   ("skip", n): n key positions used by letters that are not on the sheet
#   ("extra",): a letter on the sheet that has no place in the key stream
EVENTS = {
    "1119": [(2, 9, ("skip", 1))],          # the D of AND is missing at the end of group 3
    "1122": [(10, 9, ("skip", 2)),          # REINFORCE[ME]NTS: two letters missing
             (17, 4, ("skip", 17)),         # THOUSAND AND EIGHTY: groups not on this copy
             (17, 4, ("extra",)),           # the fifth letter of WMWFW
             (19, 2, ("skip", 1))],         # GE[O]RGIA: one letter missing
}
SUPPLIED = {("1119", 2, 9): "{+D}", ("1122", 10, 9): "{+ME}",
            ("1122", 17, 4): "{+ THOUSAND AND EIGHTY}", ("1122", 19, 2): "{+O}"}


def shift(c, k, sign):
    if c == "?":
        return "?"
    return A[(A.index(c) + sign * A.index(k)) % 26]


def groups(name):
    text = (HERE / f"transcription_{name}.txt").read_text(encoding="utf-8")
    return text, [g.replace("\n", "") for g in GROUP.findall(text)]


def decode(name, events=True):
    text, gs = groups(name)
    ev = EVENTS[name] if events else []
    phase, out = 0, []
    for gi, g in enumerate(gs):
        s = ""
        for li, c in enumerate(g):
            extra = False
            for (eg, el, e) in ev:
                if (eg, el) == (gi, li) and e[0] == "skip":
                    phase += e[1]
                    s += SUPPLIED.get((name, gi, li), "")
                if (eg, el) == (gi, li) and e[0] == "extra":
                    extra = True
            if extra:
                s += f"[x:{c}]"
                continue
            s += shift(c, KEY[phase % 15], -1).lower() if c != "?" else "?"
            phase += 1
        for (eg, el, e) in ev:  # an event at the end of a group
            if (eg, el) == (gi, len(g)) and e[0] == "skip":
                phase += e[1]
                s += SUPPLIED.get((name, gi, el), "")
        out.append(s)
    return text, gs, out


def render(name):
    text, gs, out = decode(name)
    it = iter(out)
    def sub(m):
        # keep the sheet's line break inside a group at the same place
        src = m.group(1)
        d = next(it)
        if "\n" in src:
            cut = src.index("\n")
            letters = re.findall(r"\{[^}]*\}|\[x:.\]|.", d)
            n = 0
            for i, tok in enumerate(letters):
                if not tok.startswith("{"):
                    n += 1
                if n == cut:
                    d = "".join(letters[:i + 1]) + "\n" + "".join(letters[i + 1:])
                    break
        return "<" + d + ">"
    return GROUP.sub(sub, text)


def main():
    for name in ("1119", "1122"):
        rendered = render(name)
        stored = (HERE / f"decryption_{name}.txt").read_text(encoding="utf-8")
        assert rendered == stored, f"decryption_{name}.txt does not match the replay"
        cipher = (HERE / f"ciphertext_{name}.txt").read_text(encoding="utf-8").split()
        assert cipher == groups(name)[1], f"ciphertext_{name}.txt does not match the transcription"

    # 19 November
    _, _, strict = decode("1119", events=False)
    _, _, kept = decode("1119")
    print("19 Nov, strict continuous key:", " / ".join(strict))
    print("19 Nov, with the one missing letter counted:", " / ".join(kept))
    assert [s.upper() for s in strict] == ["FORTY", "FOUR", "HUNDR?DAN", "PPD"]
    assert [s.upper() for s in kept] == ["FORTY", "FOUR", "HUNDR?DAN{+D}", "TWO"]
    rng = random.Random(20261209)
    numbers = set("ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN FOURTEEN "
                  "FIFTEEN SIXTEEN SEVENTEEN EIGHTEEN NINETEEN TWENTY THIRTY FORTY FIFTY SIXTY SEVENTY "
                  "EIGHTY NINETY HUNDRED THOUSAND".split())
    def dec(g, k, p):
        return "".join(shift(c, k[(p + i) % 15], -1) for i, c in enumerate(g))
    both = 0
    for _ in range(100000):
        k = "".join(rng.sample(KEY, 15))
        both += dec("HCDIJ", k, 0) in numbers and dec("JHYM", k, 5) in numbers
    print(f"19 Nov, 100,000 shuffled keys giving number words for both first groups: {both}")
    assert both == 0

    # 22 November: compare the Brent copy and the Rosenbach exhibit text with the key replay of the
    # period decoded copy (Rosenbach AMs 434/16), word by word.
    clear = ("DESERTERS FROM FARRAGUTS FLEET EIGHT THOUSAND PRUDENCE URGES THAT REINFORCEMENTS SENT "
             "HERE IF POSSIBLE EFFECTIVE TOTAL FOUR THOUSAND AND EIGHTY EIGHT GEORGIA").split()
    exhibit = ("FPETCXXVN NTHA NYTFMVFXL JGMGM PZETH FNZYKEIL RKIVCOQQ TCKXN OPCM FVGPTAGNIIBU LPER "
               "TPDT TJ IPNAKUZV CHTQRE.UOI ONVTZ NMNF FNZYKEIL CGR VGIVFN PMZLO OGHFXGC").split()
    exhibit = [w.replace(".", "") for w in exhibit]
    _, gs, _ = decode("1122")
    brent = [gs[0] + gs[1]] + gs[2:17] + [gs[17][:4], None, None, None, gs[18], gs[19]]
    phase = 0
    tot = {"brent": [0, 0], "exhibit": [0, 0]}
    print("\n22 Nov   key-replayed  Brent copy    exhibit text  differences (sheet>replay)")
    for word, b, x in zip(clear, brent, exhibit):
        exp = "".join(shift(c, KEY[(phase + i) % 15], 1) for i, c in enumerate(word))
        notes = []
        for label, got in (("brent", b), ("exhibit", x)):
            if got is not None and len(got) == len(exp):
                m = sum(p == q for p, q in zip(got, exp))
                tot[label][0] += m
                tot[label][1] += len(exp)
                notes.append(label + ":" + ",".join(f"{p}>{q}" for p, q in zip(got, exp) if p != q))
            else:
                notes.append(label + ": length differs" if got else label + ": absent")
        print(f"{word:15} {exp:14} {b or '-':14} {x:14} {'; '.join(notes)}")
        phase += len(word)
    for label, (m, n) in tot.items():
        print(f"{label}: {m}/{n} letters agree with the replay, over groups of the expected length")
    assert tot["brent"] == [87, 98]


if __name__ == "__main__":
    main()
