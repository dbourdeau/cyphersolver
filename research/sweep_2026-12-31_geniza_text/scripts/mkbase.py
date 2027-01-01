"""mkbase.py PGPTEXTDIR > base.txt : clean Hebrew-letter lines of the human transcriptions, for the letter model"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hebcipher import load
s=set()
for f,n,l in load(sys.argv[1]):
    if l not in s: s.add(l); print(l)
