"""Build the round-2 settled transcription from reader A's round-2 transcription and the settlements in SETTLEMENT.md
(reader A sign names -> key token names: small r-like x -> r, chi -> x).
usage: python3 -I make_settled.py letter_R1369_A2.txt out.txt"""
import sys, re
fix = {('A1', 15): 'h', ('A1', 38): 'b', ('A3', 1): 'g', ('A6', 23): 'ꓘ', ('A6', 24): 'b', ('A7', 1): 'Ꝁ', ('A7', 12): '2', ('A8', 21): 'ϕ',
       ('A9', 11): 'x', ('A9', 12): 'v', ('A9', 36): '1¨', ('B1', 1): 'c', ('B1', 34): 'b', ('B6', 1): 'g', ('B7', 29): 'Ꝛ', ('B8', 1): 'h',
       ('B11', 13): 'g', ('B12', 8): 'Ꝛ'}
NAME = {'x': 'r', 'χ': 'x'}
out = ['# R1369 settled transcription, round 2 (reader A round 2 + reader B, every difference settled by shape: readerA2/SETTLEMENT.md). Key token names (r = key V sign, x = key Q sign, ꓘ = key O sign, Ꝁ = key A sign).\n']
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    lab, _, t = l.rstrip('\n').partition('\t'); n = 0; res = []
    for tok in re.findall(r'\[[^\]]*\]|\{[^}]*\}|\S+', t):
        if tok.startswith('[') or tok == '.': res.append(tok); continue
        n += 1; tok = fix.get((lab, n), tok).replace('?', '')
        base = re.sub(r'[¨°~˙´]', '', tok)
        if base in NAME: tok = NAME[base] + tok[len(base):]
        res.append(tok)
    out.append(lab + '\t' + ' '.join(res) + '\n')
open(sys.argv[2], 'w', encoding='utf-8').writelines(out)
