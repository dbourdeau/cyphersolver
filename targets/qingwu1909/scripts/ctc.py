import json
_d=json.load(open('data/ctc_unihan.json',encoding='utf8'))
TW=_d['tw']; ML=_d['ml']
INV={}
for c,chs in sorted(TW.items()):
    for ch in chs: INV.setdefault(ch,c)
for c,chs in sorted(ML.items()):
    for ch in chs: INV.setdefault(ch,c)
VAR={'烟':'煙','國':'国'}
def code(ch):
    return INV.get(ch)
def char(c):
    return (TW.get(c) or ML.get(c) or ['?'])[0]
