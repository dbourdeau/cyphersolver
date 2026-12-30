"""Draw the four lines from cipher.txt and key.tsv: writes draw.html next to this file. Not traced from a photograph.
docs/bookoffermoy1457_drawing.jpg is a browser screenshot of it (1120 px wide, scale 2, JPEG 85; font FreeSerif)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import decode as d
INS={'r':'ꞃ','s':'ꞅ','f':'ꝼ','g':'ᵹ','d':'ꝺ'}
rows=''
for lab,ws in d.lines():
    row=''
    for w in ws:
        cells=''; i=0
        while i<len(w):
            s=w[i]
            if s=='[..]': i+=1; continue
            if s[0]=='(': # raised sign with nothing beneath handled with previous
                i+=1; continue
            up=w[i+1] if i+1<len(w) and w[i+1][0]=='(' else None
            v=s in d.KEY; g=''.join(INS.get(c,c) for c in s)
            top=''
            if up:
                u=up.strip('()'); top=f'<i class="{"v" if u in d.KEY else ""}">{INS.get(u,u)}</i>'
            val=d.KEY[s] if v else ''
            if up: val=(d.value(up) if up=='(2)' else {'(d)':'‑ed','(i)':'‑ri'}[up])
            cells+=f'<span class="c{" v" if v else ""}"><b>{top}{g}</b><em class="{"a" if up and up!="(2)" else ""}">{val or "&nbsp;"}</em></span>'
            i+=1
        rd=d.word(w).replace('[..]','')
        row+=f'<span class="w"><span class="s">{cells}</span><span class="r">{rd if lab!="L1" or rd!="mabi" else "Mabi"}{"…" if "[..]" in w else ""}</span></span>'
    rows+=f'<div class="l">{row}<span class="st">lost under<br>the stain</span></div>'
rows=rows.replace('>colum<','>Colum<').replace('>cille<','>Cille<')
open(os.path.join(D, 'draw.html'), 'w', encoding='utf-8').write('''<!doctype html><meta charset=utf-8><style>
body{margin:0;width:1120px;background:#f3ead6;color:#2b2118;font-family:FreeSerif}
.l{display:flex;align-items:stretch;padding:26px 0 10px 34px;border-bottom:1px solid #d9caa8;gap:30px}
.w{display:flex;flex-direction:column;align-items:center}.s{display:flex}
.c{display:flex;flex-direction:column;align-items:center;margin:0 2px}
.c b{font-weight:400;font-size:50px;line-height:58px;position:relative}.c.v b{color:#a3341f}
.c b i{position:absolute;top:-25px;right:-6px;font-size:28px;line-height:30px;font-style:normal;color:#2b2118}.c b i.v{color:#a3341f}
.c em{font-style:normal;font-size:22px;line-height:26px;color:#a3341f;font-weight:700}.c em.a{color:#6d5b43}
.r{font-size:23px;line-height:34px;font-style:italic;color:#4b3d2b;border-top:1px solid #b9a57c;width:100%;text-align:center;white-space:nowrap}
.st{margin-left:auto;width:170px;margin-top:-26px;margin-bottom:-10px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:19px;color:#f3ead6;background:linear-gradient(90deg,#f3ead600,#5a4632 45%,#3a2c1f)}
.k{padding:14px 34px 16px;font-size:20px;color:#4b3d2b}.k u{text-decoration:none;color:#a3341f;font-weight:700}
</style>'''+rows+'<div class="k">A drawing, not a photograph. <u>Red</u>: signs that stand for vowels, with the vowel beneath. Small raised d and i are ordinary abbreviations.</div>')
