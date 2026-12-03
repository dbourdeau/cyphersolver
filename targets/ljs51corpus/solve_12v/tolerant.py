"""Tolerant boundary-free isomorph search: count violated constraints (equal signs on different letters, different
signs on equal letters) at every corpus position; report positions with at most K violations.
Control: the 46v.11 + 13r.1 cipher (same compiler, known plaintext 13r l.5-7) is planted in the stream and must come out."""
import re, sys, numpy as np
K = 3
CH = {
 '12v.8':  "S1 S2 S3 S4 S5 S6 | S7 S8 S3 S7 S3 | S5 S4 S9 S6 | S3 S10 S11 S12 S7 | S13 S12 S7 S5 | S10 S3 S6 S12 S7 | S7 S5 | S14 S12 S15 S5 | S15 S1 S2 S16 S17 S7",
 '12v.11': "S1 S2 S3 S4 | S5 S4 | S6 S4 | S7 S8 S9 S3 S10 | S11 S12 S13 S13 | S6 S14 S15 | S6 S16 | S7 | S10 S2 S4 S1 | S5 S4 S13 S17 | S9 S14",
 # control: 46v l.11-13 + 13r rows 1-4 (recheck_unanswered.jsonl / chains_missed.jsonl transcriptions)
 'control_46v13r': "K tri D tri H W2 I T R T H 8 E tri D E tri T J W E2 Lp Pi E tri M E 8 J W2 A tri E2 tri E C1 E 8 E T H E tri R R2 T E T H E tri D K T D K H C3 T Hb K J tri Pi 8 Xb Hx E J W T Lp E tri M E 8",
}
PLANT = 'قلتلنفسيحينمالتاليوزارهالشاموفعلالاثاماينالحجياينالتقيتقنعيبقولهمهذااوزيرالشام'
DIA = re.compile('[ً-ْٰـ]')
TR = str.maketrans('أإآٱىةؤئ', 'ااااي' 'ه' 'وي')
txt = DIA.sub('', open(sys.argv[1], encoding='utf8').read()).translate(TR).replace('ء', '')
letters = re.sub('[^ا-ي]', '', txt)
mid = len(letters) // 2
letters = letters[:mid] + PLANT + letters[mid:]
a = np.frombuffer(letters.encode('utf-32-le'), dtype=np.uint32)
print('letters', len(a), 'control planted at', mid)
for cid, line in CH.items():
    seq = line.replace('|', ' ').split(); n = len(seq); N = len(a) - n
    first = {}
    for i, s in enumerate(seq): first.setdefault(s, i)
    eq = [(first[s], i) for i, s in enumerate(seq) if first[s] != i]
    reps = sorted(set(first.values()))
    bad = np.zeros(N, np.int16)
    for i, j in eq: bad += a[i:i+N] != a[j:j+N]
    # inequality: distinct sign classes (by representative) must take distinct letters
    for x in range(len(reps)):
        for y in range(x+1, len(reps)):
            bad += a[reps[x]:reps[x]+N] == a[reps[y]:reps[y]+N]
    print(f'{cid}: {n} signs, {len(reps)} classes; violations min {bad.min()}, '
          + ', '.join(f'<={k}: {(bad<=k).sum()}' for k in range(K+1)))
    for p in np.argsort(bad)[:8]:
        print('   ', int(bad[p]), p, letters[max(0,p-10):p], '[', letters[p:p+n], ']')
