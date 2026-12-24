"""Moeringh's number cipher with Fagel, 1681-84 (NA 3.01.18 inv. 355, 356, 358).
Letters 9-38 (+39 aen) change value after a switch sign: 20, 21, 25 (and, inferred from one word only, 23).
Alphabets A-C were rebuilt from the readings Fagel's office wrote over the runs of 1681; cells never seen in a glossed
run are filled in from the regular order of each block.
Run: python moeringh_key.py   (glossed runs first, then the unglossed ones as test)"""
import string
az = "abcdefghiklmnopqrstuwxyz"            # 24 letters, i=j, u=v
def table(blocks):                          # blocks: (first number, letters, step)
    return {n0 + i * s: c for n0, letters, s in blocks for i, c in enumerate(letters)}
A = {**table([(9, "abcdefghikl", 1), (26, "mnopqrst", 1)]), 34: "v", 35: "w", 36: "x", 37: "y", 38: "z"}
B = table([(38, "abcdefghiklmn", -1), (19, "opqrstvwxyz", -1)])
C = table([(33, "abcdef", 1), (27, "ghiklm", 1), (15, "nopqr", 1), (26, "s", 1), (9, "tuwxyz", 1)])
D = {31: "e", 9: "n"}                       # inferred from ge-we-t-en alone, not checked elsewhere
E = {37: "r", 34: "o"}                      # from Carelskroon alone
SW = {20: A, 21: B, 25: C, 23: D, 24: E}
W = {39: "aen", 57: "connen", 61: "daer", 62: "dat", 63: "de", 64: "den", 74: "Edt?", 76: "eenige", 80: "ende", 85: "gemelte",
     97: "hoochgem.", 103: "in", 113: "met", 114: "min", 123: "niet", 132: "ontrent", 138: "syn", 142: "selve", 145: "te",
     149: "tot", 151: "van", 152: "vanden", 156: "voor", 157: "voorn.", 165: "wel", 205: "envoye", 207: "furst", 210: "graef",
     215: "heer", 235: "resident", 265: "keyser", 267: "?", 275: "churfurst", 277: "Lunenb.", 295: "Weser", 296: "Elve",
     302: "Hollant", 358: "Sweden", 372: "Denemarcken", 373: "Coninck", 376: "rycxraden", 392: "?",
     82: "[geen]", 91: "[heeft]"}           # last two from sense and from the alphabetical order of the word list
def read(s, start=None):
    t, out = start, []
    for x in map(int, s.split()):
        if x in SW: t = SW[x]; out.append(" ")
        elif x in W: out.append(f" {W[x]} ")
        else: out.append((t or {}).get(x, f"<{x}>"))
    return " ".join("".join(out).split())
if __name__ == "__main__":
    print("GLOSSED")
    for ref, g, s, st in [
        ("355/6 L", "den heer resident Brant", "64 215 235 20 10 31 9 27 33", None),
        ("355/103 R", "heer Graeff van Berca", "215 210 151 20 10 13 31 11 9", None),
        ("355/98 L", "ontrent de tollen van de Weser en Elve", "132 63 20 33 28 19 21 28 34 26 151 295 296", None),
        ("355/33 L", "voegende syn Edt daer by; dat men by separate artikulen voor de rest niet te min wel sorge soude connen draegen",
         "20 34 28 13 15 13 27 12 21 34 138 74 61 37 10 62 27 34 26 37 10 15 34 18 34 18 38 16 38 14 34 25 33 19 9 13 30 37 31 37 15 "
         "156 63 19 37 26 9 123 145 114 165 14 16 19 27 37 14 16 10 36 37 57 36 19 33 27 37 15", None)]:
        print(f"{ref}\n  gloss: {g}\n  key:   {read(s, st)}")
    print("NOT USED FOR THE KEY")
    for ref, note, s in [
        ("355/2 L", "no gloss; 'onvernoecht tegen den ... dewelcke de inruyminge van die stadt'", "215 210 20 9 19 13 14 21 34 28 14"),
        ("355/101 R", "gloss hard to read; 'devoiren wilde employeren ...'", "149 20 35 13 27 21 34 26"),
        ("356/102 L", "gloss: Carelskroon; found after the key was built, alphabet after 24 taken from it", "25 35 33 19 37 31 26 30 24 37 34 25 16 15"),
        ("358/64 L", "no gloss; Sept 1684; 'vandage hebbe ik wat nieuws ervaren ...'", "62 64 373 82 25 27 37 11 20 13 33 23 31 9 91")]:
        print(f"{ref}  ({note})\n  key:   {read(s)}")
