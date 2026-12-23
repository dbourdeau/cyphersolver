"""Descriptive figures only, NOT a test: every letter here was used to build key v4.
A file in v4/transcriptions/ takes the place of the one in transcriptions/. Run from the target folder: python3 v4/describe.py"""
import subprocess,os,shutil,tempfile
L=('N16','N17','N8','N9','N6','N19','N20','N4','N7','N23')
src=lambda n,k:next(p for p in(f'v4/transcriptions/{n}_{k}.txt',f'transcriptions/{n}_{k}.txt') if os.path.exists(p))
d=tempfile.mkdtemp(); os.mkdir(d+'/transcriptions')
shutil.copy('score.py',d); shutil.copy('v4/key_v4.tsv',d+'/key.tsv')
for n in L:
    for k in ('cipher','clear'): shutil.copy(src(n,k),d+'/transcriptions/')
for n in L:
    print(subprocess.run(['python3','score.py',n],cwd=d,capture_output=True,text=True).stdout.split('\n')[0].replace('PASS','').replace('FAIL',''))
