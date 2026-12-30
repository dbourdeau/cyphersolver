# fetch the text of listed archive.org volumes from the main host, one lane, 3 s apart
import subprocess,os,sys,time
for i in open(sys.argv[1]).read().split():
    f=f'st/{i}.txt'
    if os.path.exists(f) and os.path.getsize(f)>20000: continue
    r=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code} %{size_download}',f'https://archive.org/stream/{i}/{i}_djvu.txt'],capture_output=True,text=True).stdout
    print(i,r,flush=True)
    if r[:3] in('429','403'): break
    time.sleep(3)
