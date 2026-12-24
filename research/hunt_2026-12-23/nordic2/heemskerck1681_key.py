"""Heemskerck (Madrid) to Fagel, June-August 1681: number code of NA 3.01.18 inv. 397, key from the glosses of the time.
Key pages: scans 82 right and 85 left (decipherment between the lines). Test: the letter-spelled words of the letter of
24 July 1681 (scans 87 right, 88 left), whose decipherment stands on a separate sheet (scan 88 right). The letter blocks were fixed
before that letter was transcribed, except f 92-93 and z 6, which come from it and are left out of the test key.
One reader, one pass, who had seen both. Run: python heemskerck1681_key.py"""
import random
BLK = "a18-21 a66-67 b84-85 c38-41 d72-75 e26-29 e63-65 f94-95 g50-53 h96-99 i14-17 y12-13 k8-9 l88-91 m46-49 n80-83 o22-25 o56-59 p34-35 r68-71 s42-45 t76-79 u30-31 w10-11"
K = {n: b[0] for b in BLK.split() for n in range(int(b[1:].split("-")[0]), int(b.split("-")[1]) + 1)}
ADD = {92: "f", 6: "z"}                    # from the test letter
W = dict(zip([100,108,112,115,118,121,122,123,124,125,128,130,132,133,136,140,142,149,151,152,155,161,163,164,170,174,184,187,194,199,203,
              206,207,210,212,215,217,221,222,228],
 "aen als binnen can connen dan daer dat de den dese die doch doen een ende ende haer hebben heeft het hier ick in mede met niet nu op syn selve "
 "te tegens tot van veel voor uyt was werden".split()))
P = {"a219":"conventie","a321":"defensie","a439":"dienen","a509":"(een woord op scan 85, gloss unclear)","a954":"geallieerden","a963":"gedencken","a946":"gaen","a975":"cederen",
     "b36":"begin","b66":"gewelt","b90":"goetgevonden","b126":"groote","b219":"houden","b361":"insonderheyt","b521":"landen","b524":"lant","b535":"laten",
     "b620":"maecken","b894":"nodigh","c9":"onderentussen","c26":"ongelegentheyt","c86":"oorlog","c101":"openbaren","c160":"overig","c266":"plaetsen",
     "c309":"possessie","c386":"pretensie","c865":"rupture","d141":"stellen","d393":"troupes","d405":"twee","d586":"verlies","d684":"vervallen","d746":"violente","f22":"werelt"}
# from the letter of 24 July itself, by its decipherment
P2 = {"d247":"sustineren","c758":"resolutie","a775":"executie","b779":"moeten","c767":"respective","c969":"secours","d853":"gevordert","d591":"verloop","b625":"maenden",
      "a906":"formeele","d986":"te water","b686":"meerder","c355":"preparaten","d129":"staet","c952":"schyn","a139":"coninck","a659":"Engelant","b234":"haer ho: mo:",
      "d367":"treden","d131":"staen","b197":"hof","d122":"spreken","b633":"macht","b54":"gevalle","a392":"deselve","b12":"gemeene","d900":"vyandt","f97":"zee"}
T = [("vyf en twintigsten","30 12 92 26 81 76 10 15 81 79 14 50 42 76 27 82"),("ses en twintigsten","42 27 44 65 83 78 11 16 82 78 17 52 44 78 63 82"),
     ("volgt","31 22 88 50 76"),("acht duysent (agt)","19 51 77 73 31 12 43 29 82 77"),("man","47 67 83"),("drye (drie)","72 68 14 27"),("deser","72 26 42 63 69"),
     ("zyde (zyds)","6 13 75 45"),("so","42 22"),("so","43 24"),("genecessiteert","50 26 80 63 39 28 45 44 15 76 26 65 68 77"),("dit","72 14 76"),("af","18 92"),("te","76 28"),
     ("connen (kunnen)","8 30 80 83 27 81"),("so","42 22"),("lande","88 20 81 72 27")]
G = ["vyfentwintigsten","sesentwintigsten","volgt","agtduysent","man","drie","deser","zyds","so","so","genecessiteert","dit","af","te","kunnen","so","lande"]
norm = lambda s: s.replace("v", "u")
def score(k): return sum(k.get(int(n)) == c for (_, t), g in zip(T, G) for n, c in zip(t.split(), norm(g))), sum(len(t.split()) for _, t in T)
if __name__ == "__main__":
    for (c, t), g in zip(T, G):
        assert len(t.split()) == len(g); print(f"{c:22}", "".join({**K, **ADD}.get(int(n), "?") for n in t.split()))
    print("test key, letters as in the clear:", score(K))
    r = random.Random(1); bl = BLK.split(); best = []
    for _ in range(1000):
        l = [b[0] for b in bl]; r.shuffle(l); best.append(score({n: c for b, c in zip(bl, l) for n in range(int(b[1:].split("-")[0]), int(b.split("-")[1]) + 1)})[0])
    print("same blocks, letters shuffled, 1000 times: mean", sum(best) / 1000, "best", max(best))
