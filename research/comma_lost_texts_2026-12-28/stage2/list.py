from un import *
a,b=int(sys.argv[1]),int(sys.argv[2]);v=sorted([x for x in E if x['st']=='none'],key=lambda x:-x['style'])
for k,x in list(enumerate(v))[a:b]:
    q,o=raw(x['i'],int((x['start']+x['len']/2)*4000),int((x['start']+x['len']/2)*4000)+330)
    print(f"#{k} {x['ms'].split(',')[0][:14]} {x['ms'][-14:]} {x['nb']} len{x['len']}@{x['start']}/{x['of']} kn{x['known']:.2f} h{max(x['hits'])} g{x['gen']:.2f}: {' '.join(o)[:400]}")
