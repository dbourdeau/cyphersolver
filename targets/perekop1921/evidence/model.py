"""Frozen Russian model for these historical telegrams only. Last fifth reserved for plants."""
from pathlib import Path
import gzip, hashlib, re, subprocess
import numpy as np
W = Path(__file__).resolve().parent
AL='абвгдежзийклмнопрстуфхцчшщъыьэюя'
def norm(t):return re.sub('[^а-я]','',t.lower().replace('ё','е'))
def encode(t):return bytes(AL.index(c) if c in AL else 32 for c in t)
def scan(s):return ''.join(''.join(x.split()) for x in s.splitlines() if not x.startswith('#'))
def source():
    blob = (W.parents[1] / 'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes()
    assert hashlib.sha256(blob).hexdigest()=='d802f23025722da0c8df22fa9bc5e07f4e9704cd49e9753226da9bd49dd02207'
    t=norm(gzip.decompress(blob).decode())
    cut=4*len(t)//5
    return t[:cut],t[cut:],hashlib.sha256(blob).hexdigest()
def lm(t,n=4):
    a=np.frombuffer(encode(t),dtype='u1').astype('int64')
    p=1/32
    for size in range(1,n+1):
        x=np.zeros(len(a)-size+1,dtype='int64')
        for j in range(size):x=x*32+a[j:j+len(x)]
        cnt=np.bincount(x,minlength=32**size).reshape(-1,32)
        w=[0,16,12,9,6][size]
        p=(cnt+w*np.tile(p,(len(cnt)//len(p) if size>1 else 1,1)))/(cnt.sum(axis=1,keepdims=True)+w)
        if size==1:uni=p.copy()
        yield p,uni
def prepare(folder):
    train,plant,h=source()
    for n,(p,uni) in enumerate(lm(train),1):
        # Evidence over chance for each next letter, with a small error channel.
        np.log(.09+.91*p/uni).astype('<f4').tofile(folder/f'q{n}.bin')
        if n==4:np.log(p).astype('<f4').tofile(folder/'lp.bin')
    return plant,h
