"""Estimate widths and gaps from the unchanged, local page details. No raster is produced."""
from data import *
from PIL import Image
import hashlib
def measure(im,i,threshold,minpix):
    x=np.array(X[i]);l,h,w=Y[i]
    y=np.interp(x,[x[0],x[-1]],[l,h]).astype(int)
    edges=np.r_[x[0]-27,np.ceil((x[:-1]+x[1:])/2).astype(int),x[-1]+26]
    bounds=[]
    for k,v in enumerate(y):
        window=im[max(0,v-int(.47*w)):v+int(.47*w),edges[k]:edges[k+1]]
        px=np.flatnonzero((window<threshold).sum(0)>=minpix)+edges[k]
        if len(px)<2: raise ValueError((i,k))
        bounds.append([int(px.min()),int(px.max()),int(px.max()-px.min()+1)])
    bands=np.array(bounds)
    return dict(width=bands[:,2].tolist(),blank=(bands[1:,0]-bands[:-1,1]-1).tolist(),pitch=np.diff(x).tolist())
def summarize(rows):
    result={}
    for key in ['width','pitch','blank']:
        a=4 if key=='width' else 3
        nums=np.array([[np.mean(v[key][:a]),np.mean(v[key][a:])]for v in rows])
        result[key]=dict(means=nums.mean(0).tolist(),diff=(nums[:,0]-nums[:,1]).tolist(),
              positive=int((nums[:,0]>nums[:,1]).sum()),relative=float(np.mean(nums[:,0]/nums[:,1]-1)))
    return result
if __name__=='__main__':
    files=[orig/f'tmp/pdfs/view-{n:02}.png'for n in (2,1)]
    ims=[np.asarray(Image.open(f).convert('L')) for f in files]
    output={'sha256':[hashlib.sha256(f.read_bytes()).hexdigest() for f in files],'sensitivity':{}}
    for cutoff,hit in itertools.product((105,115,125),(2,3,4)):
        obs=[measure(ims[int(i>=5)],i,cutoff,hit) for i in range(9)]
        s=summarize(obs)
        output['sensitivity'][str(cutoff)+'-'+str(hit)]=s
        if cutoff==115 and hit==3:output['rows']=obs
        print(cutoff,hit,[(k,np.round(v['means'],2),v['positive']) for k,v in s.items()])
    dump('ink.json',output)
