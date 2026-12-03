import json,sys
import scan3
from scan3 import *
def run4(i):
    r=run3(i);return r
if __name__=='__main__':
    done={eval(l)[1] for l in open('scan4.out')} if os.path.exists('scan4.out') else set()
    ids=[i for i in json.load(open('ids3.json')) if i not in done]
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(run4,ids):
            open('scan4.out','a').write(repr(r)+'\n')
