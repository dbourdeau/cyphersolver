"""Rebuild the working folder from this repository and run power.py, measure.py and values.py again. usage: python3 -I -B replay.py"""
import os,shutil,subprocess,sys,tempfile
H=os.path.dirname(os.path.abspath(__file__)); T=os.path.abspath(H+'/../../../..')
N='ahumada aznar bravo castello dehesa delvalle gomez hernandez luque martinez mier pimentel ruiz trevino zuniga'.split()
with tempfile.TemporaryDirectory() as d:
    for x in('gel','clair'): shutil.copytree(f'{H}/{x}',f'{d}/{x}')
    shutil.copytree(f'{H}/pr_values',f'{d}/cles')
    for x in('lib.py','decisions.tsv'): shutil.copy(f'{H}/{x}',d)
    for t in ['berriozabal1896']+[n+'1910' for n in N]: shutil.copy(f'{T}/{t}/key.tsv',f'{d}/cles/{t}.tsv')
    k=f'{d}/cles/berriozabal1896.tsv'; L=open(k,encoding='utf-8').readlines()   # the key as it was at the test: without the rows added later from the 1910 telegrams
    open(k,'w',encoding='utf-8',newline='').writelines(x for x in L if not x.split('\t')[-1].startswith('1910:'))
    ok=True
    for s,o in(('power.py','POWER.txt'),('measure.py','RESULT.txt'),('values.py','values.tsv')):
        r=subprocess.run([sys.executable,'-I','-B',f'{H}/{s}',d],cwd=d,capture_output=True,text=True)
        same=r.stdout==open(f'{H}/{o}',encoding='utf-8').read(); ok&=same; print(o,'reproduces' if same else 'DIFFERS '+r.stderr)
sys.exit(not ok)
