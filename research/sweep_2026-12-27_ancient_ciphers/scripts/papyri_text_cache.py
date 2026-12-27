# papyri.info: one text per document, words kept, lines joined with '/', gaps as '---'
import sys,os,re,html
out,*roots=sys.argv[1:]
with open(out,'w',encoding='utf8') as fo:
    for r in roots:
        for d,_,fs in os.walk(r):
            for f in fs:
                if not f.endswith('.xml'): continue
                b=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
                m=re.search(r'<div[^>]*type="edition"[^>]*>(.*?)</body>',b,re.S)
                if not m: continue
                e=re.split(r'<div[^>]*type="(?:commentary|translation|apparatus|bibliography)"',m.group(1))[0]
                e=re.sub(r'<(reg|corr|rdg|note|ex)\b.*?</\1>|<!--.*?-->','',e,flags=re.S)
                e=re.sub(r'<gap[^>]*>',' --- ',e); e=re.sub(r'<lb[^>]*break="no"[^>]*>','',e); e=re.sub(r'<lb[^>]*>',' / ',e)
                e=re.sub(r'<supplied[^>]*>','[',e).replace('</supplied>',']')
                t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',e))).strip()
                if re.search('[\u0370-\u03ff\u1f00-\u1fff\u2c80-\u2cff]{2}',t): fo.write(f'{os.path.basename(r)}/{f}\t{t}\n')
