"""Bank of held single-columnar orders from targets/ (orders as 'plain column filled by the k-th sent block').
Each key is also tried inverted, so the reading direction of each file's field does not matter."""
import json,glob,os,re,csv
T='C:/Users/dbour/cypher-hunt500b/targets'
def inv(o): r=[0]*len(o); [r.__setitem__(v,i) for i,v in enumerate(o)]; return r
def bank():
    out={}
    def add(name,o):
        if sorted(o)!=list(range(len(o))) or len(o)<6: return
        out[name]=list(o)
    for f in glob.glob(T+'/*/key.json')+glob.glob(T+'/*/keys.json')+glob.glob(T+'/*/frozen/key.json')+glob.glob(T+'/*/*key*.json'):
        try: d=json.load(open(f,encoding='utf8'))
        except Exception: continue
        tgt=f.replace('\\','/').split('/targets/')[1].split('/')[0]
        def walk(d,pfx):
            if isinstance(d,list) and d and all(isinstance(x,int) for x in d): add(pfx,d); return
            if isinstance(d,dict):
                for k,v in d.items():
                    if k in ('readout_order_zero_based','column_readout_order_zero_based','send_to_plain','order','columns','wire_block_for_each_plain_column_zero_based','initial_order_zero_based'):
                        if isinstance(v,list) and v and all(isinstance(x,int) for x in v):
                            o=v if min(v)==0 else [x-1 for x in v]
                            add(f'{pfx}/{k}',o)
                    elif isinstance(v,(dict,list)): walk(v,f'{pfx}/{k}')
            if isinstance(d,list):
                for i,v in enumerate(d): walk(v,f'{pfx}[{i}]')
        walk(d,tgt)
    for f in glob.glob(T+'/*/key.tsv')+glob.glob(T+'/*/orders.json'):
        tgt=f.replace('\\','/').split('/targets/')[1].split('/')[0]
        if f.endswith('orders.json'):
            d=json.load(open(f))
            if isinstance(d,dict):
                for k,v in d.items():
                    if isinstance(v,dict) and 'columns' in v: add(f'{tgt}/{k}',v['columns'])
            continue
        rows=[l.split('\t') for l in open(f,encoding='utf8') if not l.startswith('#')]
        if rows and rows[0][:2]==['position','plaintext_column\n'.strip()] or (rows and rows[0][0]=='position'):
            o=[int(r[1])-1 for r in rows[1:] if len(r)>1 and r[1].strip().isdigit()]
            add(f'{tgt}/key.tsv',o)
    # every order also inverted; dedupe
    full={}; seen=set()
    for k,o in out.items():
        for nm,oo in ((k,o),(k+'~inv',inv(o))):
            t=tuple(oo)
            if t in seen: continue
            seen.add(t); full[nm]=oo
    return full
if __name__=='__main__':
    b=bank(); from collections import Counter
    print(len(b),'orders'); print(sorted(Counter(len(o) for o in b.values()).items()))
    tg=Counter(k.split('/')[0] for k in b); print(len(tg),'targets:',' '.join(sorted(tg)))
