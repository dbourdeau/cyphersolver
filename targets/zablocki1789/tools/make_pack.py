"""make_pack.py KEY OUTDIR SEED DECOY_NO LABEL:NO ... : neutral reading packs from decryptions/, one decoy (DECOY_NO decoded
with values shuffled inside each status class, lines re-cut to 12 groups). Writes MAP.tsv one level above OUTDIR, not in the pack."""
import sys,re,os,random,subprocess,tempfile
keyf,out,seed,dec=sys.argv[1:5]; lab=dict(x.split(':') for x in sys.argv[5:]); os.makedirs(out,exist_ok=True); here=os.path.dirname(os.path.abspath(__file__))
K=[l.rstrip('\n').split('\t') for l in open(keyf,encoding='utf-8') if l.strip() and l[0]!='#' and not l.startswith('code\t')]
codes={t[0] for t in K}
open(out+'/key_v8.tsv','w',encoding='utf-8').write('code\tvalue\tstatus\n'+''.join('\t'.join(t[:3])+'\n' for t in K))
def dec_file(kf,cipher,no,od):
    open(od+'/L.tsv','w').write(f'{no}\t{cipher}\n'); subprocess.run([sys.executable,'-I','-B',here+'/decode.py',kf,od+'/L.tsv',od],check=True); return open(f'{od}/DECODE_No{no}.txt',encoding='utf-8').read().split('\n')
N3=[];M=[]
for L,no in lab.items():
    src=f'transcription/record/CIPHER_No{no if no!="decoy" else dec}.txt'
    with tempfile.TemporaryDirectory(dir=os.environ['TMPDIR2']) as td:
        kf=keyf
        if no=='decoy':
            r=random.Random(int(seed)); by={}
            for t in K: by.setdefault(t[2],[]).append(t[1])
            for v in by.values(): r.shuffle(v)
            it={s:iter(v) for s,v in by.items()}; kf=td+'/k.tsv'
            open(kf,'w',encoding='utf-8').write('code\tvalue\tstatus\n'+''.join(f'{t[0]}\t{next(it[t[2]])}\t{t[2]}\n' for t in K))
            g=[x for l in open(src,encoding='utf-8') if l[0]=='s' and 'CW ' not in l for x in l.split()[1:]]
            src=td+'/c.txt'; open(src,'w').write(''.join(f'x01R{i//12+1:02d} '+' '.join(g[i:i+12])+'\n' for i in range(0,len(g),12)))
        txt=dec_file(kf,src,dec if no=='decoy' else no,td)
        groups=[x for l in open(src,encoding='utf-8') if l.strip() and l[0]!='#' and 'CW ' not in l for x in re.sub(r'\{[^}]*\}','',l).split()[1:]]
    pages=[];o=[f'# {L}. Plain = S/P value; (x) = T tentative; [code] = no value; [?code] = doubtful group; {{clear}} = clear text in the original.']
    for l in txt:
        if not l.strip() or l[0]=='#': continue
        a,b=(l.split(None,1)+[''])[:2]; p=a[:5]
        if p not in pages: pages.append(p)
        n=f'p{pages.index(p)+1}.{a[5:]}'; o.append(f'{n}  {b}'); M.append(f'{L}\t{no}\t{n}\t{a}')
    open(f'{out}/{L}_DECODE.txt','w',encoding='utf-8').write('\n'.join(o)+'\n')
    for g in sorted({re.sub(r'[~^?]','',x).replace('_','') for x in groups if '_' in x}):
        if g not in codes: N3.append(f'{L}\t{g}')
open(out+'/N3_FALLBACK.tsv','w').write('label\tgroup\n'+'\n'.join(N3)+'\n')
open(os.path.dirname(os.path.abspath(out))+'/MAP_'+os.path.basename(out)+'.tsv','w').write('label\tdespatch\tpack_line\tline\n'+'\n'.join(M)+'\n')
