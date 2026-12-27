
import random
T="vasharaeionomtrpervyixdvasemqaprbliadvoetochiesoobszrniiieitschezeitungxdenejmykhvoprosakhnbmedlennodaitevgazeturesкoekategoricheskoeoproverjeneestopvpredqxjodobnykhsluchaiakhdeistvuitexbezvsiakogozamedleniia".replace("к","k")[:178]
J=open("j5","w")
for W in (12,15,19,22,25,28,30):
    for lv,ne in ((0,0),(4,7),(7,12)):
        for r in range(4):
            R=random.Random(W*1000+lv*10+r); t=list(T)
            for k in R.sample(range(178),ne): t[k]=R.choice("abdeghiklmnoprstuvz")
            p="".join(t); o=list(range(W)); R.shuffle(o); n=f"s{W}_{lv}_{r}"
            open(n+".txt","w").write("".join(p[c::W] for c in o)); open(n+".pt","w").write(p); J.write(f"{n} {W}\n")

