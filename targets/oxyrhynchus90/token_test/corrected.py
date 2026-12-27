# The leave-out decoder on Litinas's letters (ZPE 227, 2023). He prints as uncertain: tau of met, the end of line 1, the two lambdas.
from dec import *
for nm,l in(('L1 to ησα, tau','?ημιονοτεμετεμουησα'),('L1 whole','?ημιονοτεμετεμουησαπαραλων'),('L2','??ιλλονενεκατησπαιδισκησ'),('L2 end','ενεκατησπαιδισκησ'),('L2 end as printed 1898','ετηεκατηεπαιδιετουσ')):
    f=decode(l,K=2)
    print(nm,f'{f[0][0]/len(l):.2f} per letter:',show(f[0],l))
