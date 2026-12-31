# 集密 : regle vue sur la moitie 1 (pages 1-2) seule. n = numero public.
def code(n):
    m=n-1;p,t,u=m//100,m//10%10,m%10
    a=9-p//10; b=(p+1)%10 if p<10 else p%10
    return '%d%d%s%s'%(a,b,'1435870692'[t],'2365870914'[u])
