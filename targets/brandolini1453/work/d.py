# Decrypt a token line with the family C key: python d.py "X q d c 1 6" [key.json]
import json,sys
k=json.load(open(sys.argv[2] if len(sys.argv)>2 else '<repo>/targets/sforza1598/famC/hand/key_h5.json'))
t=sys.argv[1].split()
print(''.join(k.get(x,'?') for x in t))
print(' '.join(x+'='+k.get(x,'?') for x in t))
