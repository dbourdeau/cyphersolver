"""Replay the Maury telegram against the transcription and an independent prefix."""
import re
from pathlib import Path
from random import Random
from string import ascii_uppercase

folder = Path(__file__).resolve().parent
key = "COMPLETEVICTORY"
pattern = re.compile(r"<([A-Z\n]+)>")

def translate(text, keyword, phase=0, direction=-1):
    result = []
    for letter in text:
        if letter == "\n":
            result.append(letter)
            continue
        value = ascii_uppercase.index(letter)
        shift = ascii_uppercase.index(keyword[phase % len(keyword)])
        result.append(ascii_uppercase[(value + direction * shift) % 26])
        phase += 1
    return "".join(result)

def telegram(text, direction):
    phase = 0
    def group(match):
        nonlocal phase
        source = match.group(1)
        result = translate(source, key, phase, direction)
        phase += len(source.replace("\n", ""))
        return f"<{result}>"
    return pattern.sub(group, text)

def matches(left, right):
    assert len(left) == len(right)
    return sum(a == b for a, b in zip(left, right))

def main():
    source = (folder / "transcription.txt").read_text()
    plain = (folder / "decryption.txt").read_text()
    groups = [s.replace("\n", "") for s in pattern.findall(source)]
    assert groups == (folder / "ciphertext.txt").read_text().split()
    assert telegram(source, -1) == plain and telegram(plain, 1) == source
    plaintext = [s.replace("\n", "") for s in pattern.findall(plain)]
    print("13 November:", " / ".join(plaintext))
    corrected = "".join(groups)
    earlier = "UWSCLPVSMHU VMGFGF WTJAHVY IPN GZEPOAH".replace(" ", "")
    assert len(corrected) == 34 and matches(corrected, earlier) == 31
    print("13 November: corrected signs 34/34 on re-encryption; museum transcription 31/34.")

    # First nine groups of the separate 22 November telegram, before the length discrepancy.
    cipher = "FPETCXXVN NTHA NYTFMVFXL JGMGM PZETH FNZYKEIL RKIVCOQQ TCKXN OPCM".replace(" ", "")
    crib = "DESERTERS FROM FARRAGUTS FLEET EIGHT THOUSAND PRUDENCE URGES THAT".replace(" ", "")
    def score(keyword, phase=0):
        return matches(translate(cipher, keyword, phase), crib)
    comparison = (score(key), score(key, 1), score("MANCHESTERBLUFF"))
    assert len(crib) == 57 and comparison == (47, 1, 6)
    rng = Random(18641122)
    maximum = max(score("".join(rng.sample(key, len(key)))) for _ in range(1000))
    assert maximum == 20
    print(f"22 November, 57 positions: key {comparison[0]}, phase +1 {comparison[1]}, "
          f"MANCHESTERBLUFF {comparison[2]}, 1,000 shuffled keys at most {maximum}.")
    assert translate("REINFORCEMENTS", key, len(crib), 1) == "FVGPTAGNIFIIBU"

if __name__ == "__main__":
    main()
