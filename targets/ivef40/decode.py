"""Turn the backward words of transcription.txt round (sign by sign; two words that form one phrase also change places) and count them.
Usage: python decode.py   writes decryption.txt"""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
GLOSS = {'ምስለ': 'with', 'ፀልቦ': 'the Cross (or: the crucifixion)', 'ሳደር': 'nail 1, Sader (Sador)', 'አራደር': 'nail 2, Arader (Alador)', 'ደናስ': 'nail 3, Danas (Danat)', 'አዴራ': 'nail 4 (Adera)', 'ሮዳስ': 'nail 5 (Rodas)',
 'አብ': 'the Father', 'ይሰመይ': 'is named', 'ይስመይ': 'is named', 'ታኦስ': 'Theos', 'ወልድ': 'the Son', 'ቅዱስ': 'Holy', 'መንፈስ': 'Spirit', 'ስሙ': 'his name', 'ስመ': 'the name of',
 'ለአብ': 'of the Father', 'ሙራኤል': 'Murael', 'ለወልደ': 'of the Son', 'ምናቴር': 'Menater', 'ለመንፈስ': 'of the Spirit', 'አብያቴር': 'Abyater', 'ማኅየዊ': 'the Life-giver',
 'ጢኖጢቃኖስ': 'Tinotiqanos (in clear in Vat. et. 13)', 'ቡሩክ': 'blessed', 'ፌሌልምዩስ': 'Felelmeyus (in clear in Vat. et. 13)'}
out, words, signs = [], [], 0
for l in open(os.path.join(H, 'transcription.txt'), encoding='utf8'):
    if l[0] == '#' or not l.strip(): continue
    k, t = l[0], l[2:].split()
    if k == 'P': out.append(' '.join(t)); continue
    r = []
    for w in t:
        if w == '/': r.append(w); continue
        signs += len(w); d = w[::-1]; words.append(d); r.append(d)
    s = ' '.join(r).replace('ቅዱስ መንፈስ', 'መንፈስ ቅዱስ').replace('ቅዱስ ለመንፈስ', 'ለመንፈስ ቅዱስ').replace('ፀልቦ ምስለ', 'ምስለ ፀልቦ')
    out.append(s)
open(os.path.join(H, 'decryption.txt'), 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
plain = [w for w in words if w in GLOSS]
print('backward words', len(words), 'signs', signs, '| words or names known from other texts', len(plain), '| open', [w for w in words if w not in GLOSS])
print('distinct signs', len({c for w in words for c in w}))
