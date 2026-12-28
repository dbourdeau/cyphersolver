import json,glob,sys
for f in sorted(glob.glob('man/*.json')):
    try: c=[str(x['label']) for x in json.load(open(f,encoding='utf-8'))['sequences'][0]['canvases']]
    except Exception as e: print(f,e); continue
    print(f[4:-5],len(c),'|',' '.join(c[:9]),'...',' '.join(c[-9:]))
