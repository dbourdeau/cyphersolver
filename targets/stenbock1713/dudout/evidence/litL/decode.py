# usage: python3 -I decode.py key_litF.json transcr.txt   — applique la clé, aligne sur le texte d'Erlund, mesure l'accord
import json, sys, unicodedata
key = json.load(open(sys.argv[1]))
EXTRA = {'Z': 'c', 'H': 'h', '6c': 'sc'}   # hypothèses de forme déclarées dans la transcription (Z~2=c, H~9h=h)
def val(tok):
    t = tok.rstrip('?')
    v = key.get(t) or EXTRA.get(t)
    return v if t in EXTRA else (v or '#')[0]
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if c.isalpha()).lower()
tot = ok = tot_sure = ok_sure = 0; neg_tot = neg_ok = 0
for line in open(sys.argv[2]):
    if line.startswith('#') or '||' not in line: continue
    left, plain = line.split('||'); parts = left.split('|'); lab = parts[0].strip()
    cw = [p.split() for p in parts[1:]]; pw = plain.split()
    print(f'{lab}:')
    for toks, w in zip(cw, pw):
        dec = ''.join(val(t) for t in toks); w = norm(w)
        mark = ''.join('.' if i < len(w) and dec[i] == w[i] else 'x' for i in range(len(dec)))
        print(f'  {" ".join(toks):45s} -> {dec:15s} | {w:15s} {mark}')
        pos = 0
        for t in toks:
            v = val(t)
            for c in v:
                if pos < len(w):
                    tot += 1; ok += c == w[pos]
                    if not t.endswith('?'): tot_sure += 1; ok_sure += c == w[pos]
                pos += 1
    # témoin négatif : décalage d'un mot
    for toks, w in zip(cw[1:], pw[:-1]):
        dec = ''.join(val(t) for t in toks); w = norm(w)
        for i in range(min(len(dec), len(w))): neg_tot += 1; neg_ok += dec[i] == w[i]
print(f'accord tous signes : {ok}/{tot} = {ok/tot:.3f} ; signes sûrs : {ok_sure}/{tot_sure} = {ok_sure/tot_sure:.3f}')
print(f'témoin négatif (décalage d\'un mot) : {neg_ok}/{neg_tot} = {neg_ok/neg_tot:.3f}')
