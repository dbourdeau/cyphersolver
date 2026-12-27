"""Fetch the OCR search text (one small gz per book) from archive.org, 2.5 s apart; stop at 403/429.
usage: get.py id ..."""
import subprocess,sys,os,time
def one(i):
    f=f'txt/{i}.gz'
    if os.path.exists(f): return 'have'
    for t in range(3):
        c=subprocess.run(['curl','-sSL','-m','90','-o',f+'.p','-w','%{http_code}',f'https://archive.org/download/{i}/{i}_hocr_searchtext.txt.gz'],capture_output=True,text=True).stdout
        time.sleep(2.5)
        if c in('403','429'): sys.exit(f'STOP {c} {i}')
        if c=='200': os.rename(f+'.p',f);return 'ok'
        if c=='404': return '404'
        time.sleep(15)
    return c
if __name__=='__main__':
    for i in (sys.argv[1:] or [l.strip() for l in open('ids.txt')]):
        r=one(i)
        if r!='have': print(i,r,flush=True)
