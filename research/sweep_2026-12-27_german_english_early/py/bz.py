import sys,json,glob,subprocess
sm,n,pct,w,out=sys.argv[1:6]; rot=sys.argv[6] if len(sys.argv)>6 else '0'
f=[x for x in glob.glob('b/*/done') if json.load(open(x,encoding='utf8'))['sm'].replace('_',' ').endswith(sm)][0]
i=f.replace('\\','/').split('/')[1]; u=f'https://api.digitale-sammlungen.de/iiif/image/v2/{i}_{int(n):05d}/pct:{pct}/{w},/{rot}/default.jpg'
print(u,subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0','-o',out,'-w','%{http_code}',u],capture_output=True,text=True).stdout)
