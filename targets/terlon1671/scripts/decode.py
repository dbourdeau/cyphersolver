# Mechanical decode of a Terlon transcription with key/key.json (unedited output of the key).
# usage (from targets/terlon1671): python3 -I scripts/decode.py key/key.json transcription_B.txt > decryption_B.txt
# Two-digit groups -> codes; groups of 3+ digits -> nomenclator on the first three digits (the rest is a null).
# [..] clear text is copied as is; {..} doubtful digits are decoded and kept in braces; ? -> <..> unread.
import json, re, sys
K = json.load(open(sys.argv[1])); C = K['codes']; N = K['nomenclator']
for line in open(sys.argv[2], encoding='utf-8'):
    if line.startswith('#'): print(line.rstrip('\n')); continue
    pre, _, txt = line.rstrip('\n').partition('\t'); out = []
    for tok in re.findall(r'\[[^\]]*\]|~~[^~]*~~|\S+', txt):
        if tok.startswith('['): out.append(tok); continue
        if tok.startswith('~~'): continue
        br = tok.startswith('{'); t = tok.strip('{}_^+')
        if '?' in t: v = '<' + t + '>'
        elif len(t) == 2: v = C.get(t, '<' + t + '>')
        elif len(t) >= 3: v = '#' + N.get(t[:3], '<' + t[:3] + '>').split(' ')[0] + '#'
        else: v = '<' + t + '>'
        out.append('{' + v + '}' if br else v)
    print(pre + '\t' + ' '.join(out))
