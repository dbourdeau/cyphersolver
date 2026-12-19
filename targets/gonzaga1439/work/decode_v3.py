# Apply the final key (KEY.tsv, 18 Dec 2026, fourth pass) mechanically to transcription_v2.txt, sign by sign, with no
# correction: single-valued signs give their letter, multi-valued signs give {a/b}, signs with no value stay [sign].
# Writes decryption_key.txt. Run from the target folder: python work/decode_v3.py
import re, io
K = {'H':'o','D':'n','P':'n','u':'a',':':'t','+':'e','E':'c','l':'i','W':'m','o':'{u/v/b}','Y':'r','Y0':'et','th':'t','^':'d',
     '#':'{i/non}','f':'s','L':'l','T':'e','g':'{t/con/r}','%':'f','X':'que','w':'de','~':'o','B':'che',
     'C':'{r/da/de}','I':'a','8':'tt','q':'{a/v}','|':'{h/p}','OFF':'p','X2':'che','O':'ll','X1':'a'}
out = io.open('decryption_key.txt','w',encoding='utf-8')
out.write('# MAP XI c. 215: the final key (KEY.tsv) applied mechanically to transcription_v2.txt by work/decode_v3.py.\n'
          '# Clear text in {..} kept in lower case; deciphered letters in CAPITALS; {a/b} = a sign with more than one value;\n'
          '# [x] = a sign with no value; numbers = codes. Not corrected: the reading (decryption.txt) chooses among the\n'
          '# values and corrects transcription slips re-read on the image (NOTES.md, Transcription doubts).\n')
tot = known = 0
for l in io.open('transcription_v2.txt',encoding='utf-8'):
    if l.startswith('# uncertain'): break
    m = re.match(r'(215\.\d+) (?!changes:)(.*)', l)
    if not m: continue
    toks = re.findall(r'\{[^}]*\}|\S+', m.group(2)); res = []; i = 0
    while i < len(toks):
        t = toks[i]
        if t.startswith('{'): res.append(' '+t[1:-1]+' '); i += 1; continue
        if t in ('/', ',', '.', '-', ')'): res.append(' ' if t == '/' else ''); i += 1; continue
        if t == 'o' and i+1 < len(toks) and toks[i+1] == 'X2': t = 'OFF'; i += 1
        if t.startswith('n:'): res.append(' '+t[2:]+' '); i += 1; continue
        if re.fullmatch(r'\d+[a-z]?', t): res.append(' '+t+' '); i += 1; continue
        tot += 1
        v = K.get(t)
        if v: known += 1; res.append(v.upper() if not v.startswith('{') else v)
        else: res.append('['+t+']')
        i += 1
    out.write(m.group(1)+' '+re.sub(' +',' ',''.join(res)).strip()+'\n')
out.write(f'# cipher signs {tot}, with a value {known}\n')
