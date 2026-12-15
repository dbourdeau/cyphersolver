"""Decode a Babbi page with the round-2 table, line by line, keys shown. Claude Opus 5.5, 28 Nov 2026."""
import os,sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from b2_lib import *
T=json.load(open(os.path.join(H,'table_round2.json')))['table']
p=os.path.join(ROOT,'transcripts',sys.argv[1]+'.txt')
for i,l in enumerate(B.page_lines(p),1):
    txt,keys=B.decode_items(B.parse_line(l),T); print(f'L{i:02d} {txt}'); print('     '+' '.join(f'{k}={T.get(k,"?")}' for k in keys))
