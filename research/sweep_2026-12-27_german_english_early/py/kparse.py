import re,glob,html
R={}
for f in sorted(glob.glob('dl/k_rec_*.xml')):
    for r in re.findall(r'<record>(.*?)</record>',open(f,encoding='utf8').read(),re.S):
        i=re.search(r'koeln\.de:(\d+)<',r)[1]; t=html.unescape(' | '.join(re.findall(r'<dc:title>(.*?)</dc:title>',r,re.S)))
        d=re.findall(r'<dc:date>(.*?)</dc:date>',r); s=re.findall(r'signature:([^<]*)',r); st=re.findall(r'<setSpec>(.*?)<',r)
        desc=html.unescape(' '.join(re.findall(r'<dc:(?:description|subject|coverage|format)>(.*?)</dc',r,re.S)))
        R[i]=(s[0] if s else '',t,d,st,desc)
