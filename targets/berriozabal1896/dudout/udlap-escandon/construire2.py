"""Table C: every pair of 3729 and 2284, whole sheets. Same rules as construire.py, without the reserve.
usage: construire2.py 3729.txt gloses3729.tsv notice3729.txt 2284.txt notice2284.txt out.tsv"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
s=open(D+'/construire.py',encoding='utf8').read()
a='H=(len(gb)+1)//2'; assert s.count(a)==1
exec(compile(s.replace(a,'H=len(gb)'),'construire','exec'))
