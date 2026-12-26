"""ctx.py N [N...]: every occurrence of groups N in all settled transcriptions of flemming1716, decoded with key v2, in context. Run from targets/flemming1716/."""
import sys,csv,glob
sys.path.insert(0,'scripts'); import decode as D
key=D.load_key(); want={int(x) for x in sys.argv[1:]}
for f in sorted(glob.glob('**/*_settled.tsv',recursive=True)):
    if 'verification' in f: continue
    for r in csv.DictReader(open(f,encoding='utf-8'),delimiter='\t'):
        toks=list(D.tokens(r['numbers']))
        for i,(k,v) in enumerate(toks):
            if k=='N' and v in want:
                ctx=''
                for j,(kk,vv) in enumerate(toks[max(0,i-9):i+10]):
                    if kk=='N' and vv in key:
                        kind,val=key[vv]; s=('<%s>'%val if kind=='code' else val)
                    else: s='[%s]'%vv
                    ctx+=('*'+s+'*' if j==min(i,9) else s)
                print(v, f.split('/')[-1][:7], r['run_no'], ctx)
