from pathlib import Path
d=Path('warsaw')
s=(d/'fit.cpp').read_text()
s=s.replace('int edit[20]={};','int edit[20]={}; int offset[21]={};')
s=s.replace('40*x+i','40*x+(i+k.offset[x]+40)%40')
s=s.replace('double sum=0;','double sum=0;for(int i=0;i<21;i++)sum-=3*abs(k.offset[i]);')
s=s.replace('double top=', '''int init[]={19,17,14,16,0,5,20,8,1,12,13,2,15,11,10,9,18,6,7,3,4};int ei[]={0,2,0,3,5};
 copy(init,init+21,best.seq);copy(ei,ei+5,best.edit);
 double top=''')
s=s.replace('if(act<3){','if(act<3){').replace('else if(act<6)','else if(act<5){z.offset[x]=int(randn(7))-3;}else if(act<7)').replace('act==6','act==7').replace('r<5','r<6')
s=s.replace('string out=plain','for(auto i:best.offset)cout<<i<<" ";cout<<endl; string out=plain')
(d/'shift.cpp').write_text(s)
