"""Frozen keys, round 1. MEN SEA ESP DUH DU2 are published on origin/main 88df5c025b6."""
import string
AB='abcdefghijklmnopqrstuvwxyz'
def pairs(s): 
    k={c:c for c in AB}; k['ñ']='ñ'
    for p in s.split(): k[p[0]]=p[1]; k[p[1]]=p[0]
    return k
K={}
# LD27: read off DCXXI.15.1466.1 (period glosses). a-l backwards, m-u = 9..0, v-z backwards. b->k by rule; 7=ñ by rule, unattested.
K['LD27']=dict(zip('abcdefghijkl','lkjihgfedcba'))|dict(zip('9876543210','mnñopqrstu'))|dict(zip('vwxyz','zyxwv'))
# R28: read off lines before "COMO LE DIJE" of DCXXI.17.1718.2 (crib BUSTOS in red)
K['R28']={'8':'a','17':'b','4':'c','9':'d','20':'e','3':'f','2':'g','23':'h','1':'i','11':'j','10':'l','5':'m','18':'n','6':'o','12':'p','15':'q','21':'r','7':'s','13':'t','14':'u','16':'v','19':'w','26':'y','25':'z'}
K['MEN']=pairs('am er il no dk su tx')
K['DUH']=pairs('at be is lo nz ru mx')
K['DU2']=pairs('at be is lo nz ru')
sea='abcdefghijklmnñopqrstuvwxyz'
K['SEA']={f'{i+4:02d}':c for i,c in enumerate(sea)}|{'2':'e','6':'a'}
K['ESP']={'33':'a','34':'b','35':'c','36':'d','37':'e','9':'f','8':'g','7':'h','6':'i','5':'j','4':'k','3':'l','2':'m','1':'n','11':'o','12':'p','13':'q','14':'r','15':'s','16':'t','17':'u','18':'v','19':'w','20':'x','21':'y','22':'z','04':'i','05':'j','06':'k','07':'l','08':'m','09':'n','A':'e','B':'d','C':'c','D':'b','E':'a','V':'s','W':'r','Z':'o'}
