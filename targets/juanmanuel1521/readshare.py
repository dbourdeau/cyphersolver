"""Deterministic fixed-span audit. Requires an external published-key file; never fits a value.
Usage: python -I readshare.py KEY_JSON OUTPUT_DIRECTORY
"""
from pathlib import Path
import sys,json,csv,re,unicodedata,itertools,collections,hashlib
BASE=Path(__file__).resolve().parent
keypath=Path(sys.argv[1]);OUT=Path(sys.argv[2]);OUT.mkdir(parents=True,exist_ok=True)
expected=(BASE/'external_key.sha256').read_text().split()[0]
if hashlib.sha256(keypath.read_bytes()).hexdigest()!=expected:raise SystemExit('external key hash mismatch')
key=json.loads(keypath.read_text());mp=key['alphabet'];codes=collections.defaultdict(set)
for e in key['codes']:
 if e['status']=='sure':
  for c in e['forms']:codes[c].add(e['word'])
codes={c:next(iter(v)) for c,v in codes.items() if len(v)==1}
ps=json.loads((BASE/'final_positions.json').read_text());pt={p['line']+':'+str(p['idx']):p['new'] for p in ps};gr={a+':'+str(b) for a,b in json.loads((BASE/'inputs/gr_positions.json').read_text())}
lex=set((BASE/'inputs/lexicon.txt').read_text().splitlines());narrow=set((BASE/'inputs/lexicon_narrow.txt').read_text().splitlines())
def fold(s,wide=True):
 s=unicodedata.normalize('NFD',s.lower().replace('ñ','n').replace('ç','z'));s=''.join(c for c in s if unicodedata.category(c)!='Mn');s=s.replace('j','i').replace('y','i').replace('v','u').replace('k','c')
 if wide:s=s.replace('b','u').replace('ss','s').replace('h','');s=re.sub(r'm(?=[up])','n',s)
 return re.sub('c(?=[ei])','z',s)
def known(s):return fold(s) in lex or ('j' in s and fold(s.replace('j','x')) in lex)
def decode(t,ours=False,gval=None):
 if gval is not None:return gval
 if t.startswith('['):return codes.get(t[1:-1])
 if t=='S31' and ours:return 'c'
 v=mp.get(t);return v if v not in [None,'NOVALUE','MARK'] else None
sp=list(csv.DictReader((BASE/'inputs/word_spans.tsv').open(),delimiter='\t'));rows=[];cnt=collections.defaultdict(collections.Counter);ctx=[]
for r in sp:
 positions=r['positions'].split(',');ts=[pt[x] for x in positions];values=[];flags=[]
 codeword=(len(ts)==1 and ts[0].startswith('[')) or (len(ts)==2 and ts[0].startswith('[') and ts[1]=='S06')
 for mode in range(3):
  choices=[['g','r'] if p in gr and mode==2 else [None] for p in positions]
  candidates=[]
  if any(p in gr for p in positions) and mode<2:values.append('');flags.append(False);continue
  for gs in itertools.product(*choices):
   ds=[decode(t,mode>=1,g) for t,g in zip(ts,gs)]
   if any(d is None for d in ds):continue
   s=''.join(ds)
   if codeword or known(s):candidates.append(s)
  candidates=sorted(set(candidates));ok=len(candidates)==1
  flags.append(ok);values.append(candidates[0] if ok else '')
 mech=''.join('{g/r}' if p in gr else (decode(t) or ('‹'+t[1:-1]+'›' if t.startswith('[') else '□')) for p,t in zip(positions,ts))
 extra=flags[0] and not codeword and fold(values[0],False) not in narrow
 row={'word':r['word'],'page':r['page'],'line':r['table_line'],'positions':r['positions'],'transcription':' '.join('{g/r}' if p in gr else t for p,t in zip(positions,ts)),'mechanical':mech,'key_alone':int(flags[0]),'plus_c':int(flags[1]),'plus_gr_dictionary':int(flags[2]),'read_key':values[0],'read_plus_c':values[1],'read_plus_gr':values[2],'wide_merge_needed':int(extra)};rows.append(row)
 for page in [r['page'],'ALL']:
  cnt[page]['words']+=1
  for k,v in zip(['key_alone','plus_c','plus_gr_dictionary'],flags):cnt[page][k]+=v
  cnt[page]['wide_merge_needed']+=extra
for p in ps:
 if p['new'].startswith('['):
  token=p['new'];ctx.append({'line':p['line'],'index':p['idx'],'group':token[1:-1],'value':codes.get(token[1:-1],''),'source':'Kolosova' if token[1:-1] in codes else 'open','context':' '.join(x['new'] for x in ps if x['line']==p['line'] and abs(x['idx']-p['idx'])<=3)})
for filename,rr in [('words.tsv',rows),('code_contexts.tsv',ctx)]:
 with (OUT/filename).open('w') as f:w=csv.DictWriter(f,fieldnames=list(rr[0]),delimiter='\t');w.writeheader();w.writerows(rr)
(OUT/'readshare.json').write_text(json.dumps(cnt,indent=2)+'\n')
for name,col in [('mechanical.txt','mechanical'),('diplomatic.txt','read_key'),('with_c.txt','read_plus_c'),('with_gr_dictionary.txt','read_plus_gr')]:
 lines=collections.defaultdict(list)
 for r in rows:
  val=r[col] if col=='mechanical' else r[col] or '[?'+r['mechanical']+']';lines[r['line']].append(val)
 (OUT/name).write_text('\n'.join(k+': '+' '.join(v) for k,v in lines.items())+'\n')
lines=collections.defaultdict(list)
for p in ps:lines[p['line']].append('{g/r}' if p['line']+':'+str(p['idx']) in gr else p['new'])
(OUT/'transcription.txt').write_text('\n'.join(k+'\t'+' '.join(v) for k,v in lines.items())+'\n')
print(json.dumps(cnt,indent=2))
