import json,collections,re
R=json.load(open('fours.json'))
C=json.load(open('corpus.json',encoding='utf-8'))
LET={7330,7334,7338,7339,7341,7347}
def half(r):
    return r['half'][-2:] if r['half'] else None
def digits(r):
    return ''.join(C[str(r['id'])]['groups'])
