import sys,difflib,re
a=open(sys.argv[1]).read().split('\n',2)[2]; b=open(sys.argv[2]).read().split('\n',2)[2]
ta=re.split(r'(·|\n)',a); tb=re.split(r'(·|\n)',b)
sm=difflib.SequenceMatcher(None,ta,tb,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        ctx=''.join(ta[max(0,i1-8):i1])[-60:].replace('\n',' / ')
        print(op, repr(''.join(ta[i1:i2])), '->', repr(''.join(tb[j1:j2])), '| ctx:', ctx)
