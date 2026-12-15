"""Compare the 1679 office clear to the pre-existing 1673 line transcription."""
from verify_f2r import extend, rows

key = {int(r["group"]): r["value"] for r in rows("expanded_1678_key.tsv")}
extend(key, rows("f2r_1678_alignments.tsv"))
assert len(key) == 69 and 31 not in key and 36 not in key
april_groups = [14, 31, 41, 36, 11]
office_clear = ["o", "be", "de", "ce", "r"]
for group, unit in zip(april_groups, office_clear):
    assert key.get(group, unit) == unit
    key[group] = unit

def decode(groups):
    return "".join(key[n] for n in groups)

assert decode([80, 41, 36, 11]) == "padecer"
line = next(r["units"].split() for r in rows("f2r_transcription.tsv") if r["line"] == "21")
assert line[2:6] == ["14", "31", "41", "36"]
assert decode([int(n) for n in line[2:6]]) == "obedece"
assert decode([int(n) for n in line[6:8]]) == "con"
assert line[8] == "<repugnancia>"
assert decode([int(n) for n in line[9:]]) == "todo"
print("1679: obedecer, padecer. 1673: obedece con <repugnancia> todo.")
