"""briefs.py: the judge texts of the sign recheck (frozen with PREREG_SIGNCHECK v1.0). Shapes are drawn from Kohn's key of 1889
(MS.309 pp.260-261) as tabulated in key_v3.tsv (shape column), reworded without page references or reader notes."""
FORMS = {
 "d": ["a vertical stem with a small triangle or loop on its left side", "a small o with a tail rising steeply to the upper right"],
 "e": ["a figure 7", "an 'st'-like joined sign"],
 "f": ["a rounded cursive m (arches like a written m, nothing standing above it)", "a tall flag or hook", "an F-like sign with two bars"],
 "g": ["a small o joined by a level bar to a 7-like hook with a flat top", "a '2e'-like sign"],
 "k": ["a small o with a stroke ending in a pointed peak or arrowhead (no flat top)", "a heart"],
 "l": ["an open figure 4: two separate strokes, the top not closed", "a small o with a cross-arm to the right", "a figure 4 with a curled foot"],
 "m": ["a hash sign #", "an asterisk"],
 "n": ["an H: two posts joined by one bar, often slanted", "an x"],
 "p": ["a figure 7 with a crossbar through it", "a crossed double l"],
 "q": ["a reversed 3, or an E, with a middle bar", "a down-pointing triangle on a long stem"],
 "r": ["a closed figure 4 with the stem through the middle, its bottom ending in a point (like a kite, or a triangle on a cross)", "a euro-like sign (a c with two bars)"],
 "s": ["an angular pi- or m-like sign with a vertical stroke rising through its flat top, often crossed", "a pi", "an h with a bar", "an 'rt'-like joined sign"],
 "u": ["a closed figure 4 of printed form: a small closed triangle at the upper left, a bar running right, a straight stem with a flat foot, no point", "a circle with a long vertical stroke"],
 "w": ["a rhombus or slanted square", "a figure 3"],
 "x": ["a figure 4 with a loop at the top, or a 2-like curve crossed by a stem", "a script capital L"],
 "y": ["a Roman II: two level bars with two short posts between them (a pi without overhang)", "an upward arrow"],
 "z": ["a stem with a crossbar, its foot hooked like a reversed J", "an epsilon", "a cross with a bar on top"],
}
# set folder names: set<n>, n = random.Random(20261205 + 11).sample(range(1, 9), 8) assigned in the call order z y q k x u p s
SETS = {  # call -> (set folder, candidate letters in alphabetical order)
 "z": ("set2", "dqrz"), "y": ("set4", "mnsy"), "q": ("set8", "epqw"), "k": ("set5", "dgkl"),
 "x": ("set7", "lmrx"), "u": ("set6", "lrux"), "p": ("set1", "efpq"), "s": ("set3", "fnsy"),
}

def candidates_md(letters):
    L = ["# Candidate letters", "", "Each letter below is one of the letters the sign may be. A letter may be written in more than one form;",
         "every form listed is a form of that letter in the key of this cipher.", ""]
    for c in letters:
        L.append(f"- **{c}**: " + "; or ".join(FORMS[c]) + ".")
    return "\n".join(L) + "\n"

PROMPT = ("You are judging handwritten signs from an old manuscript, one sign per image. Work only with the files in FOLDER; "
 "do not open any other file or path, do not search the web, and do not run any code that reads anything outside FOLDER. "
 "FOLDER/CANDIDATES.md lists N_LET candidate letters (LETTERS) and, for each, the shape or shapes of its sign in the key of this cipher. "
 "FOLDER/crops/ holds N_IMG images, each showing one sign at its centre (neighbouring ink at the edges is not part of it). "
 "Take the crops in the order listed in FOLDER/ORDER.txt. For each, compare the centre sign with the shapes in CANDIDATES.md and "
 "say which of the candidate letters it is. You must choose one of LETTERS for every image. Write FOLDER/ANSWERS.tsv with a header "
 "line and one row per crop: id, letter, confidence (1 = guess, 2 = probable, 3 = sure), note (up to ten words on the shape you "
 "relied on). Judge each image on its own shape; do not try to make the letters spell anything.")

def prompt(folder, letters, n_img):
    return (PROMPT.replace("FOLDER", folder).replace("N_LET", str(len(letters))).replace("LETTERS", ", ".join(letters))
            .replace("N_IMG", str(n_img)))
