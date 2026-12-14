"""Scores test/PREDICT_tall_signs.md against the blind shape classes transcription/tall_signs_B.tsv (T1=b, T2=r, T3=ł predicted).
The mapping of each predicted item to the helper's (line, word, position) was made by hand from transcription_B.txt
word numbering; it is listed here so it can be checked."""
import csv, json, os
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = {(r[0].replace(' ', ''), int(r[1]), int(r[2])): r[4] for r in csv.reader(open(os.path.join(B, 'transcription', 'tall_signs_B.tsv')), delimiter='\t') if r and not r[0].startswith(('#', 'line'))}
# (helper line, helper word, helper position) -> letter required by the reading (from PREDICT_tall_signs.md)
ITEMS = [(('P1L01',1,2),'r'),(('P1L01',1,10),'ł'),(('P1L01',3,1),'r'),(('P1L01',5,1),'l'),(('P1L01',7,4),'ł'),
 (('P1L02',1,6),'ł'),(('P1L02',2,3),'ł'),(('P1L02',3,2),'l'),(('P1L02',7,4),'r'),(('P1L02',8,2),'ł'),
 (('P1L03',2,3),'b'),(('P1L03',7,3),'b'),(('P1L04',3,4),'b'),(('P1L04',5,5),'ł'),(('P1L04',5,7),'b'),(('P1L04',8,3),'b'),
 (('P1L05',1,2),'l'),(('P1L05',2,4),'r'),(('P1L05',3,1),'b'),(('P1L05',7,3),'l'),(('P1L06',4,5),'r'),(('P1L06',5,2),'r'),
 (('P1L06',11,2),'ł'),(('P1L07',4,2),'l'),(('P1L07',8,3),'l'),(('P1L07',10,3),'b'),(('P1L08',4,1),'r'),(('P1L08',4,3),'b'),
 (('P1L08',7,3),'r'),(('P1L08',10,2),'r'),(('P1L09',1,5),'ł'),(('P1L09',5,4),'b'),(('P1L09',6,1),'r'),(('P1L09',6,9),'l'),
 (('P1L09',7,8),'b'),(('P1L10',2,1),'l'),(('P1L10',5,4),'r'),(('P1L10',6,2),'b'),(('P1L11',4,4),'r'),(('P1L11',6,4),'r'),
 (('P1L11',7,2),'r'),(('P1L12',2,2),'r'),(('P3LLa',2,2),'ł'),(('P3LLa',4,1),'b'),(('P3LLa',4,3),'ł'),(('P3LLb',5,4),'ł'),
 (('P3LLb',5,6),'ł'),(('P3LLc',3,1),'l'),(('P3LLc',4,4),'r'),(('P3LLc',6,3),'k'),(('P3LLd',3,1),'b'),(('P3LLd',3,2),'r'),
 (('P3LLd',3,5),'ł'),(('P3LLe',2,4),'r'),(('P3LLe',3,6),'l'),(('P3LLe',4,2),'b')]
PRED = {'b': 'T1', 'r': 'T2', 'ł': 'T3'}
hit = miss = skip = 0; misses = []; lclass = {}
for k, letter in ITEMS:
    c = rows[k]
    if letter == 'l' or letter == 'k':
        lclass.setdefault(letter, []).append(c); continue
    if c == 'T?': skip += 1; continue
    if PRED[letter] == c: hit += 1
    else: miss += 1; misses.append((k, letter, c))
res = {'predicted_items_classed': hit + miss, 'match': hit, 'share': hit / (hit + miss), 'unclassable_T?': skip,
       'misses': misses, 'pass_mark': 0.8, 'pass': hit / (hit + miss) >= 0.8, 'classes_of_l_and_k': lclass}
json.dump(res, open(os.path.join(B, 'test', 'results', 'RESULT_tall_prediction.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res, ensure_ascii=False))
