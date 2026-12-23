"""Descriptive figures only, NOT a test: every letter here was used to build key v4.
Run from the target folder: python3 v4/describe.py"""
import subprocess,os,shutil,tempfile
L=[('transcriptions/',n) for n in ('N16','N17','N8','N9','N6','N19','N20')]+[('v4/transcriptions/',n) for n in ('N4','N7','N23')]
d=tempfile.mkdtemp(); os.mkdir(d+'/transcriptions')
shutil.copy('score.py',d); shutil.copy('v4/key_v4.tsv',d+'/key.tsv')
for p,n in L:
    for k in ('cipher','clear'): shutil.copy(f'{p}{n}_{k}.txt',d+'/transcriptions/')
for p,n in L:
    print(subprocess.run(['python3','score.py',n],cwd=d,capture_output=True,text=True).stdout.split('\n')[0].replace('PASS','').replace('FAIL',''))
