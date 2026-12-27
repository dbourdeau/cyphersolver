import os,glob,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from im import img
from colcut import cut
def work(d):
    try:
        cut(d); os.replace(f'img/{d}_c1.png',f'c1/{d}.png'); subprocess.run(['timeout','90','tesseract',f'c1/{d}.png',f'c1/{d}','--psm','6','-l','eng'],env={**os.environ,'OMP_THREAD_LIMIT':'1'},stderr=subprocess.DEVNULL)
        os.remove(f'img/new-york-herald-{d}.jpg')
    except Exception as e: open('batch.err','a').write(f'{d} {e!r}\n')
ex=ThreadPoolExecutor(3)
for i in sorted(os.path.basename(f)[:-4] for f in glob.glob('txt/*.txt')):
    d=i[-10:]
    if os.path.exists(f'c1/{d}.txt'): continue
    f=f'img/{i}.jpg'
    if not os.path.exists(f):
        try: r=img(i,'pct:0,3,34,97','max',f)
        except SystemExit: raise
        except Exception as e: open('batch.err','a').write(f'{d} {e!r}\n'); continue
        if r[0]!=200: open('batch.err','a').write(f'{d} {r}\n'); continue
    ex.submit(work,d)
ex.shutdown(); print('done',len(glob.glob('c1/*.txt')))
