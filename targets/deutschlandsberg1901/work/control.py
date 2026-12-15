"""Matched controls. German postcard sentences that are in no corpus file, enciphered with a
random monoalphabetic key and solved blind. Variants: how the umlauts are spelled, and noise
(a share of signs replaced by a wrong sign, as a misread dot would do).
usage: control.py NWORDS VARIANT NOISE"""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import solver

OUTSIDE = [
 "liebe freundin ich sende dir die besten grüße aus dem schönen städtchen und hoffe daß du gesund bist wir haben heute einen ausflug auf den berg gemacht und denken oft an dich schreibe mir bald wieder dein treuer freund",
 "mein lieber ich danke für deine karte sie hat mich sehr gefreut das wetter ist hier herrlich und wir gehen jeden tag spazieren am sonntag fahren wir wieder nach hause auf wiedersehen und viele küsse von deiner",
 "geehrter herr ich erlaube mir ihnen aus der sommerfrische die herzlichsten grüße zu senden und hoffe sie bald in wien zu sehen bitte schreiben sie mir ob sie das bild schon fertig haben mit vielen grüßen ihre",
 "heute war ich mit der mutter im wald es war sehr schön aber ich habe immer an sie gedacht wann kommen sie endlich zu uns ich kann es kaum erwarten bis ich sie wiedersehe tausend grüße und küsse",
]
def encipher(text, seed, noise):
    rng = random.Random(seed)
    letters = sorted(set(text.replace(" ", "")))
    syms = [f"S{i:02d}" for i in range(len(letters))]
    rng.shuffle(syms)
    key = dict(zip(letters, syms))
    words = [[key[c] for c in w] for w in text.split()]
    flips = 0
    for w in words:
        for i in range(len(w)):
            if rng.random() < noise:
                w[i] = rng.choice([s for s in syms if s != w[i]]); flips += 1
    return words, flips

if __name__ == "__main__":
    nwords = int(sys.argv[1]); variant = sys.argv[2]; noise = float(sys.argv[3])
    tot = [0, 0]
    for i, src in enumerate(OUTSIDE):
        plain = solver.spell(" ".join(src.split()[:nwords]), variant)
        words, flips = encipher(plain, 100 + i, noise)
        best = solver.solve(words, variant)[0]
        dec = solver.decode(words, best[1])
        ok = sum(a == b for a, b in zip(dec, plain.split()))
        tot[0] += ok; tot[1] += len(words)
        print(f"control {i} [{variant}, noise {noise}]: {ok}/{len(words)} words exact, {flips} signs corrupted, {len(set(s for w in words for s in w))} symbols")
        print("   ", " ".join(dec))
    print("TOTAL", variant, noise, tot[0], "/", tot[1])
