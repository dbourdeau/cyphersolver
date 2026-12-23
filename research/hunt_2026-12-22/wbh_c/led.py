"""python led.py <part> <pages> <json ledger list>: add one part to page_ledger.json"""
import json,sys
d=json.load(open('page_ledger.json',encoding='utf8'))
d[sys.argv[1]]={"pages":int(sys.argv[2]),"viewed":"all pages, contact sheets at 384 px per page; candidates opened singly","ledger":json.loads(sys.argv[3])}
json.dump(d,open('page_ledger.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
