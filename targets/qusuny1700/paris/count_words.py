"""Count the cipher words and holes of the three readings: words inside the double brackets; every [?...] is a hole."""
import re, os
H = os.path.dirname(os.path.abspath(__file__)); T = [0, 0]
for n in ('2728', '2718', '2702'):
    t = open(os.path.join(H, f'reading_{n}.md'), encoding='utf-8').read().split('\n\n', 3)[-1]
    w = ' '.join(re.findall('⟦(.*?)⟧', t)).split(); h = sum(x.startswith('[?') for x in w)
    T[0] += len(w); T[1] += h
    print(f'{n}: {len(w)} cipher words, {h} holes, {len(w)-h} read ({(len(w)-h)/len(w):.3f})')
print(f'three volumes: {T[0]-T[1]} of {T[0]} ({1-T[1]/T[0]:.3f}); with the Wellcome leaf (20 of 25): {T[0]-T[1]+20} of {T[0]+25} ({(T[0]-T[1]+20)/(T[0]+25):.3f})')
