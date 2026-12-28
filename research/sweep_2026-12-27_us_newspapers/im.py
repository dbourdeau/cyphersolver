import sys,time,urllib.request as U
last=[0]
def img(i,region,size,out,page=0,k='jp2'):
    time.sleep(max(0,2.5-(time.time()-last[0])))
    u=f'https://iiif.archive.org/image/iiif/3/{i}%2F{i}_{k}.zip%2F{i}_{k}%2F{i}_{page:04d}.{k}/{region}/{size}/0/default.jpg'
    try:
        with U.urlopen(U.Request(u,headers={'User-Agent':'newspaper-research/1.0'}),timeout=90) as r: b=r.read(); s=r.status
    except U.HTTPError as e: s=e.code; b=b''
    last[0]=time.time(); open('requests.log','a').write(f'{time.strftime("%FT%TZ",time.gmtime())}\t{s}\t{len(b)}\t{u}\n')
    if s in(403,429,503): print('STOP',s,u); sys.exit(9)
    if s==404 and k=='jp2': return img(i,region,size,out,page,'tif')
    if b: open(out,'wb').write(b)
    return s,len(b)
if __name__=='__main__': 
    t=time.time(); print(img(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],int(sys.argv[5]) if len(sys.argv)>5 else 0),round(time.time()-t,1))
