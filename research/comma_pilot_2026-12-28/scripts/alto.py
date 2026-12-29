import tarfile,re,html,sys
def pages(path):
    """yield (page file name, [(line text, [string confidences])])"""
    with tarfile.open(path) as t:
        for m in t:
            if not m.name.endswith('.xml'): continue
            x=t.extractfile(m).read().decode('utf8','replace'); L=[]
            for b in re.findall(r'<TextLine\b.*?</TextLine>',x,re.S):
                st=re.findall(r'<String\b[^>]*>',b)
                L.append((html.unescape(' '.join(re.search(r'CONTENT="([^"]*)"',s).group(1) for s in st)),[float(c) for s in st for c in re.findall(r'\bWC="([\d.]+)"',s)]))
            yield m.name.split('/')[-1],L
if __name__=='__main__':
    want=set(sys.argv[2].split(','))
    for n,L in pages(sys.argv[1]):
        if n.split('-')[0] in want:
            print('##',n,len(L))
            for l,c in L: print('  ',l,'|',round(sum(c)/len(c),2) if c else '')
