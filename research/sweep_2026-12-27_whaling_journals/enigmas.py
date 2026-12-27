"""Checks the number-enigma answers named in README.md: each clue's numbers are letter positions in the hidden answer."""
E = {
 "The alphabet (Yeoman, image 35)": ("ABCDEFGHIJKLMNOPQRSTUVWXYZ",
  {"7 15 12 4": "GOLD", "8 21 14 20 5 18 19": "HUNTERS", "15 6": "OF", "3 1 12 9 6 15 18 14 9 1": "CALIFORNIA"}),
 "Yeoman, image 52": ("WINSLOWBRADFORDBARNESPLYMOUTH",
  {"25 26 27 28 29": "MOUTH", "15 10 11": "DAD", "21 13 28": "SOT", "1 2 3 11 1 17 9 15": "WINDWARD", "1 17 18": "WAR",
   "20 25 2 23 24 22 4 7 20 20 28 21 20 14": "EMILYPSWEETSER", "18 6 21 20": "ROSE", "8 9 10 21 21": "BRASS",
   "19 6 4 20": "NOSE", "16 17 23 23": "BALL"}),
 "Minerva, image 226, third row": ("PENINSULAOFTRASMONTES",
  {"8 4 16 9": "LIMA", "15 1 9 4 5": "SPAIN", "11 2 9 13": "FEAR"}),
}
for name, (whole, clues) in E.items():
    for k, v in clues.items():
        assert "".join(whole[int(n) - 1] for n in k.split()) == v, (name, k)
    print(name, len(whole), "letters,", len(clues), "clues fit")
m = "THOMASBABINGTONMACAULAY"
assert len(m) == 23 and m[0] == "T" and m[9:] == "INGTONMACAULAY"
print("Minerva, image 226, second row", len(m), "letters, letters written under 1 and 10-23 fit")
