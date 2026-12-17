"""CypherSolver adapter for Item 1040. Run directly for the full sign audit."""
import json
from pathlib import Path
from string import ascii_uppercase

from analysis.pistes import replay

DIVIDED = False  # The spaces are editorial.
POLYPHONY = {}
SOURCES = {
    "key": "analysis/pistes/key.csv",
    "transcription": "analysis/pistes/ciphertext.txt",
    "reading": "analysis/pistes/reading.txt",
}


def mechanical():
    """Decode only from the key and ciphertext. Check labels outside the word count."""
    cipher, key = replay.load_cipher(), replay.load_key()
    result = []
    for i, margin in enumerate(replay.MARGINS, 1):
        label = str(i)
        signs = [s for s in cipher[label] if key[s] != "·"]
        index = [s for s in cipher[margin] if key[s] != "·"]
        replay.check(index == signs[:1] and len(index) == 1, ("Margin", margin))
        replay.check(key[index[0]] == ascii_uppercase[i-1], ("Line", label))
        # One undivided stream per line. A fitted null contributes no plaintext unit.
        result.append((label, [[(s, key[s]) for s in signs[1:]]]))
    return result


def reading():
    return replay.bodies(replay.load_reading())


if __name__ == "__main__":
    words = replay.run()
    # Also guard the two machine-readable summaries against drift.
    here = Path(__file__).resolve().parent
    outcome = json.loads((here / "profile.json").read_text(encoding="utf-8"))["outcome"]
    text, = outcome["texts"]
    replay.check(outcome["fraction_read_unit"] == "words", "Profile unit")
    replay.check(outcome["fraction_read"] == words["read_share"], "Profile share")
    for field in ("cipher_words", "holes", "read_share"):
        replay.check(text[field] == words[field], ("Profile", field))
    audit = json.loads((replay.HERE / "coverage.json").read_text(encoding="utf-8"))
    replay.check(audit["words"] == words, "Coverage ledger")
