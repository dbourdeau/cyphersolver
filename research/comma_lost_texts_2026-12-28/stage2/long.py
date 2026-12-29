from un import *
v=sorted([x for x in E if x['st']=='none'],key=lambda x:-x['style'])
for k in map(int,sys.argv[2].split(',')):
    x=v[k];a=x['start']*4000+1500;q,o=raw(x['i'],a,a+int(sys.argv[1]));print(f"\n#{k} {x['ms']} {x['nb']} blocks {x['start']}+{x['len']}/{x['of']}\n{' / '.join(o)}")
